"""
Demo 04 - REST API Design with FastAPI
=======================================
Demonstrates proper API design: HTTP semantics, RFC 9457 errors,
cursor pagination, OpenAPI documentation, and versioning.

Key points:
- Correct HTTP methods and status codes
- RFC 9457 Problem Details for errors (obsoletes RFC 7807)
- Cursor-based pagination for large datasets
- Auto-generated OpenAPI 3.1 docs: Swagger UI at /docs, ReDoc at /redoc,
  raw spec at /openapi.json (compare with the hand-written openapi.yaml)
- Input validation with Pydantic

Run:
    pip install -r ../requirements.txt
    uvicorn app:app --reload
    # Then open http://127.0.0.1:8000/docs
"""

from __future__ import annotations

import base64
import json
import uuid
from datetime import datetime, timezone
from typing import Any, Literal

from fastapi import FastAPI, HTTPException, Query, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict, Field, field_validator

app = FastAPI(
    title="Jobs API",
    version="1.0.0",
    description="Demo API showing best practices for REST design",
)


# ---------------------------------------------------------------------------
# Domain models
# ---------------------------------------------------------------------------
class JobRequest(BaseModel):
    """Request to create a new job."""
    name: str = Field(..., min_length=1, max_length=200, description="Job name")
    priority: int = Field(default=1, ge=1, le=5, description="Priority 1-5")
    tags: list[str] = Field(default_factory=list, max_length=10)

    @field_validator("name")
    @classmethod
    def name_not_blank(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("name must not be blank")
        return v.strip()


class JobUpdate(BaseModel):
    """Partial update: send only the fields to change (null = leave unchanged)."""
    model_config = ConfigDict(extra="forbid")

    name: str | None = Field(default=None, min_length=1, max_length=200)
    priority: int | None = Field(default=None, ge=1, le=5)
    tags: list[str] | None = Field(default=None, max_length=10)
    status: Literal["queued", "running", "completed", "failed"] | None = None

    @field_validator("name")
    @classmethod
    def name_not_blank(cls, v: str | None) -> str | None:
        if v is not None and not v.strip():
            raise ValueError("name must not be blank")
        return v.strip() if v is not None else v


class JobResponse(BaseModel):
    """Response for a single job."""
    id: str
    name: str
    priority: int
    tags: list[str]
    status: str
    created_at: str


class PaginatedResponse(BaseModel):
    """Cursor-paginated list response."""
    data: list[JobResponse]
    next_cursor: str | None = None
    total: int


class HealthResponse(BaseModel):
    """Liveness check response."""
    status: str
    jobs_count: int


# ---------------------------------------------------------------------------
# RFC 9457 Problem Details
# ---------------------------------------------------------------------------
PROBLEM_MEDIA_TYPE = "application/problem+json"


class ProblemDetail(BaseModel):
    """RFC 9457 error response."""
    type: str = "about:blank"
    title: str
    status: int
    detail: str
    instance: str | None = None
    code: str | None = None
    errors: list[dict[str, str]] | None = None


def problem_response(
    status_code: int,
    title: str,
    detail: str,
    code: str | None = None,
    errors: list[dict[str, str]] | None = None,
    instance: str | None = None,
) -> JSONResponse:
    """Return an RFC 9457 Problem Details response."""
    body = ProblemDetail(
        type=f"https://api.example.com/problems/{code or 'error'}",
        title=title,
        status=status_code,
        detail=detail,
        code=code,
        errors=errors,
        instance=instance,
    )
    return JSONResponse(
        status_code=status_code,
        content=body.model_dump(exclude_none=True),
        media_type=PROBLEM_MEDIA_TYPE,
    )


def problem_doc(description: str) -> dict[str, Any]:
    """Declare a Problem Details response so it appears in the OpenAPI spec."""
    return {"model": ProblemDetail, "description": description}


@app.exception_handler(RequestValidationError)
def validation_problem(request: Request, exc: RequestValidationError) -> JSONResponse:
    """Turn FastAPI/Pydantic validation errors into RFC 9457 Problem Details."""
    return problem_response(
        422, "Validation Failed",
        "One or more fields are invalid.",
        code="validation_failed",
        errors=[
            {"field": ".".join(str(p) for p in err["loc"][1:]) or str(err["loc"][0]),
             "message": err["msg"]}
            for err in exc.errors()
        ],
        instance=request.url.path,
    )


# ---------------------------------------------------------------------------
# In-memory store (for demo purposes)
# ---------------------------------------------------------------------------
JOBS: dict[str, dict[str, Any]] = {}


def seed_data():
    """Pre-populate some jobs for pagination demo."""
    for i in range(1, 26):
        job_id = str(uuid.uuid4())
        JOBS[job_id] = {
            "id": job_id,
            "name": f"Job {i:03d}",
            "priority": (i % 5) + 1,
            "tags": [f"tag-{i % 3}"],
            "status": "queued",
            "created_at": datetime.now(timezone.utc).isoformat(),
        }


seed_data()


# ---------------------------------------------------------------------------
# Cursor helpers
# ---------------------------------------------------------------------------
def encode_cursor(job_id: str) -> str:
    return base64.urlsafe_b64encode(json.dumps({"id": job_id}).encode()).decode()


def decode_cursor(cursor: str) -> str:
    return json.loads(base64.urlsafe_b64decode(cursor))["id"]


# ---------------------------------------------------------------------------
# Endpoints
# ---------------------------------------------------------------------------
@app.get(
    "/v1/jobs", response_model=PaginatedResponse, tags=["Jobs"],
    responses={400: problem_doc("Invalid cursor"), 422: problem_doc("Validation failed")},
)
def list_jobs(
    limit: int = Query(default=10, ge=1, le=100, description="Page size"),
    cursor: str | None = Query(default=None, description="Pagination cursor"),
    status_filter: str | None = Query(default=None, alias="status", description="Filter by status"),
):
    """List jobs with cursor-based pagination.

    Demonstrates:
    - Cursor pagination (no offset drift)
    - Query parameter filtering
    - Consistent response envelope
    """
    all_jobs = list(JOBS.values())

    # Apply filter
    if status_filter:
        all_jobs = [j for j in all_jobs if j["status"] == status_filter]

    # Apply cursor
    if cursor:
        try:
            after_id = decode_cursor(cursor)
            ids = [j["id"] for j in all_jobs]
            start_idx = ids.index(after_id) + 1
            all_jobs = all_jobs[start_idx:]
        except (ValueError, KeyError):
            return problem_response(400, "Bad Request", "Invalid cursor", code="invalid_cursor")

    total = len(all_jobs)
    page = all_jobs[:limit]
    next_cursor = encode_cursor(page[-1]["id"]) if len(all_jobs) > limit else None

    return PaginatedResponse(
        data=[JobResponse(**j) for j in page],
        next_cursor=next_cursor,
        total=total,
    )


@app.post(
    "/v1/jobs", response_model=JobResponse, status_code=status.HTTP_201_CREATED, tags=["Jobs"],
    responses={422: problem_doc("Validation failed")},
)
def create_job(req: JobRequest):
    """Create a new job.

    Demonstrates:
    - POST for creation
    - 201 Created status code
    - Pydantic validation with RFC 9457 error responses
    """
    job_id = str(uuid.uuid4())
    job = {
        "id": job_id,
        "name": req.name,
        "priority": req.priority,
        "tags": req.tags,
        "status": "queued",
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    JOBS[job_id] = job
    return JobResponse(**job)


@app.get(
    "/v1/jobs/{job_id}", response_model=JobResponse, tags=["Jobs"],
    responses={404: problem_doc("Job not found"), 422: problem_doc("Validation failed")},
)
def get_job(job_id: str):
    """Retrieve a single job by ID.

    Demonstrates:
    - GET for retrieval
    - 404 with RFC 9457 when not found
    """
    job = JOBS.get(job_id)
    if not job:
        return problem_response(
            404, "Not Found",
            f"Job {job_id} does not exist.",
            code="job_not_found",
            instance=f"/v1/jobs/{job_id}",
        )
    return JobResponse(**job)


@app.patch(
    "/v1/jobs/{job_id}", response_model=JobResponse, tags=["Jobs"],
    responses={404: problem_doc("Job not found"), 422: problem_doc("Validation failed")},
)
def update_job(job_id: str, updates: JobUpdate):
    """Partially update a job.

    Demonstrates:
    - PATCH for partial updates
    - Field-level validation errors in RFC 9457 (unknown fields, bad values)
    """
    job = JOBS.get(job_id)
    if not job:
        return problem_response(
            404, "Not Found", f"Job {job_id} does not exist.",
            code="job_not_found",
        )

    # Unknown fields and invalid values were already rejected by JobUpdate
    # and returned as Problem Details by validation_problem().
    job.update(updates.model_dump(exclude_unset=True, exclude_none=True))
    return JobResponse(**job)


@app.delete(
    "/v1/jobs/{job_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Jobs"],
    responses={422: problem_doc("Validation failed")},
)
def delete_job(job_id: str):
    """Delete a job.

    Demonstrates:
    - DELETE with 204 No Content
    - Idempotent (deleting non-existent returns 204)
    """
    JOBS.pop(job_id, None)


# ---------------------------------------------------------------------------
# Health check
# ---------------------------------------------------------------------------
@app.get("/health", response_model=HealthResponse, tags=["System"])
def health():
    return HealthResponse(status="ok", jobs_count=len(JOBS))


# ---------------------------------------------------------------------------
# OpenAPI: FastAPI lists extra responses as application/json; relabel the
# Problem Details ones with the RFC 9457 media type that is actually served.
# ---------------------------------------------------------------------------
def openapi_with_problem_media_type() -> dict[str, Any]:
    if app.openapi_schema is None:
        schema = FastAPI.openapi(app)
        for operations in schema["paths"].values():
            for operation in operations.values():
                for code, response in operation["responses"].items():
                    content = response.get("content", {})
                    if code.startswith("4") and "application/json" in content:
                        response["content"] = {PROBLEM_MEDIA_TYPE: content["application/json"]}
    return app.openapi_schema


app.openapi = openapi_with_problem_media_type


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
