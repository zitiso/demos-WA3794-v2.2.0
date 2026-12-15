# Security by Design - Demos

These demos start with a threat model and an intentionally insecure application,
then fix it step by step: input validation, authentication, secrets management
and automated security scanning.

| Demo | Topic | Level |
|------|-------|-------|
| demo01_threat_modeling | STRIDE threat model diagram | Foundational |
| demo01_insecure_app | Common vulnerabilities (SQL injection, hardcoded secrets, ...) | Naive |
| demo02_input_validation | Input validation, parameterized queries, output encoding | Intermediate |
| demo03_auth_jwt | JWT authentication with role-based access control | Intermediate |
| demo04_secrets_management | Loading secrets from the environment, with rotation | Advanced |
| demo05_secure_pipeline | Secret scanning, static analysis and dependency checks | Real-world |

> **Warning:** `demo01_insecure_app` and parts of `demo05_secure_pipeline` are
> vulnerable **on purpose**. The secrets in them are fake. Never copy these
> patterns into real code.

## Setup

You need Python 3.12 or newer. Install the requirements once from this folder:

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Only demo03 needs a package to run (PyJWT). The requirements also install three
real security scanners, **bandit**, **pip-audit** and **detect-secrets**, so you
can try them yourself (see demo05).

Run any demo from its own folder:

```bash
cd demo01_insecure_app
python main.py
```

## Demo 01 - Threat modeling

`demo01_threat_modeling/threat-model.puml` is a STRIDE threat model of an order
processing system: trust boundaries, the data flows that cross them, and the
threats at each point. Open it with a PlantUML viewer (VS Code's PlantUML
extension, or paste it into <https://www.plantuml.com/plantuml>).

**Try it:** pick one data flow that crosses a trust boundary and list one threat
for each STRIDE category: Spoofing, Tampering, Repudiation, Information
disclosure, Denial of service, Elevation of privilege.

## Demo 01 - Insecure app

**What to look for:** the output shows each attack working. Then find the cause
in the code:

- secrets hard-coded at the top of the file (`API_KEY`, `DATABASE_PASSWORD`,
  `JWT_SECRET`)
- passwords stored in plain text
- SQL built by string concatenation in `login_insecure()` and
  `search_users_insecure()`, which allows SQL injection
- error messages that leak internal details
- HTML output that is not encoded (XSS) and file paths that are not checked (path
  traversal)

**Try it:** the output prints each SQL query it runs. Look at the query built from
the username `' OR '1'='1' --` and explain why it logs in as admin without a
password. Then look at the search attack: how does `UNION SELECT` end up showing
everyone's passwords?

## Demo 02 - Input validation

**What to look for:** the same features as demo01, made safe:

- parameterized queries (`?` placeholders) instead of string building
- allowlist validation with regular expressions (`USERNAME_RE`, `EMAIL_RE`)
- `encode_html()` for output, `validate_filepath()` against path traversal
- generic error messages that reveal nothing about the internals

**Try it:** try the demo01 SQL injection input against `login_secure()`. Then add
a validator of your own, for example a phone number or a postal code.

## Demo 03 - JWT authentication and RBAC

**What to look for:**

- `TokenService` creates tokens with standard claims (`sub`, `iss`, `aud`, `exp`,
  `iat`, `jti`) and checks the signature, expiry, issuer and audience when it
  validates them.
- Access tokens are short-lived (15 minutes) and are renewed with a refresh
  token.
- `@require_role(...)` protects functions, using the role levels in
  `ROLE_HIERARCHY` (user < editor < admin).
- Revoked tokens are rejected by their `jti`.

**Try it:** the output shortens the tokens. Add a `print()` of a full token in
`main()`, then paste it into <https://jwt.io> to decode it. A JWT is only signed,
not encrypted, so anyone can read its claims: never put secrets in one. Then
change a role requirement on one of the protected functions and see which calls
are now allowed or denied.

## Demo 04 - Secrets management

```bash
cd demo04_secrets_management
python main.py
```

Run it once as it is. The environment section reports that the secrets are not
set. Then run it again with the secrets provided as environment variables:

```bash
SECRET_DB_PASSWORD=mypass123 API_KEY=sk-test JWT_SECRET=jwt-demo python main.py
```

(On Windows PowerShell, set them first with `$env:SECRET_DB_PASSWORD="mypass123"`
and so on, then run `python main.py`.)

**What to look for:** `SecretManager` loads secrets through a provider
(environment, file or in-memory), caches them for a limited time, writes an audit
entry for every access, and masks the values whenever they are printed. The
application fails fast with a clear message when a required secret is missing.

## Demo 05 - Secure pipeline

```bash
cd demo05_secure_pipeline
python main.py
```

`main.py` **simulates** a CI security pipeline so you can see the whole flow in a
few seconds: secret scanning, static analysis (SAST) and a dependency check
(SCA) of some sample code, a findings report, and a pass/fail decision. The
pipeline fails on purpose. At the end it prints the real commands a CI pipeline
would run.

**Try the real scanners** (installed by `requirements.txt`). Run these from the
chapter folder:

```bash
# Static analysis: finds the SQL injection and hard-coded passwords in demo01
bandit -r demo01_insecure_app

# ...and nothing in the fixed version
bandit -r demo02_input_validation

# Secret scanning: finds the three hard-coded secrets in demo01
detect-secrets scan --all-files demo01_insecure_app

# Dependency check: looks up every package in requirements.txt in a
# vulnerability database (needs internet access)
pip-audit -r requirements.txt
```

`demo05_secure_pipeline/bandit.toml` is an example bandit configuration. Bandit
only reads it when you pass it with `-c`, for example
`bandit -c demo05_secure_pipeline/bandit.toml -r demo01_insecure_app`.

**Try it:** fix one of the problems in `demo01_insecure_app/main.py` (for example
use a parameterized query) and run bandit again to see the finding disappear.
