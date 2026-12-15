# Software Diagramming, Technical Writing, and Knowledge Sharing - Demos

These demos go from basic diagrams to a full docs-as-code pipeline. Everything is
stored in the plain-text formats teams use in real projects (`.puml`, `.mmd`,
`.md`, `.yaml`, `.yml`), so you can open, edit, diff and version them like code.

| Demo | Topic | File formats | Level |
|------|-------|--------------|-------|
| demo01_basic_diagrams | PlantUML and Mermaid basics | `.puml`, `.mmd` | Foundational |
| demo02_c4_model | C4 model (Context, Container, Component, Deployment) | `.puml`, `.mmd` | Intermediate |
| demo03_technical_writing | BLUF, ADRs, README, runbook, incident report | `.md` | Intermediate |
| demo04_docs_as_code | Linting and checking docs like code, with CI | `.md`, `.yaml`, `.yml`, `.json`, `.py` | Advanced |
| demo05_living_documentation | Documentation generated from source code | `.py`, `.md`, `.mmd` | Real-world |

Each demo folder has its own `README.md` with step-by-step instructions and
things to try.

## What you need

- **Python 3.12+** for demo04 (doc linter) and demo05 (doc generator). These use
  only the standard library, so there is nothing to `pip install`.
- **To preview diagrams** (demo01, demo02), pick one:
  - VS Code with the **PlantUML** extension (`jebbs.plantuml`, needs Java) and a
    Mermaid preview extension, or
  - paste the file contents into an online viewer such as
    <https://www.plantuml.com/plantuml> or <https://mermaid.live>, or
  - push the files to GitHub or GitLab, which render Mermaid in Markdown.
- **Optional command-line tools:**
  - Java 17+ and `plantuml.jar` to render PlantUML to images.
  - Node.js 22+ to run `mermaid-cli`, `markdownlint-cli`, `cspell` and
    `spectral` with `npx` (no global install needed). The demo READMEs give the
    exact commands.

## Quick start

```bash
# Diagrams and writing samples: just open the files
code demo01_basic_diagrams/sequence-order-flow.puml
code demo03_technical_writing/adr-0001-use-postgresql.md

# Run the custom doc linter (it reports problems on purpose)
cd demo04_docs_as_code
python lint_docs.py docs/

# Generate documentation from code
cd ../demo05_living_documentation
python generate_docs.py
```
