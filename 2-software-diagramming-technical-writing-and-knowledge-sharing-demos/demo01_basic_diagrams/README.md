# Demo 01 - Basic Diagrams: PlantUML and Mermaid

## What this demo shows

Diagrams as code, using the two most popular tools: PlantUML and Mermaid. Each
diagram is a plain-text source file, so it can be version-controlled, diffed and
reviewed in a pull request just like code.

## Files

| File | Format | Diagram type | What it shows |
|------|--------|--------------|---------------|
| `c4-c1-context.puml` | PlantUML | C4 Level 1 | System context: actors and external systems |
| `c4-c1-context.mmd` | Mermaid | C4 Level 1 | System context (Mermaid equivalent) |
| `c4-c2-container.puml` | PlantUML | C4 Level 2 | Containers: major runtime building blocks |
| `c4-c2-container.mmd` | Mermaid | C4 Level 2 | Containers (Mermaid equivalent) |
| `c4-c3-component.puml` | PlantUML | C4 Level 3 | Components: internal structure of one container |
| `c4-c3-component.mmd` | Mermaid | C4 Level 3 | Components (Mermaid equivalent) |
| `c4-c4-code.puml` | PlantUML | C4 Level 4 | Code: classes and interfaces inside one component |
| `c4-c4-code.mmd` | Mermaid | C4 Level 4 | Code: class diagram (Mermaid equivalent) |
| `sequence-order-flow.puml` | PlantUML | Sequence diagram | Order processing with alt/else branching |
| `class-order-domain.puml` | PlantUML | Class diagram | SOLID design with interfaces and relationships |
| `state-order-lifecycle.puml` | PlantUML | State machine | Order status transitions |
| `activity-code-review.puml` | PlantUML | Activity diagram | Code review workflow with decision points |
| `flowchart-cicd-pipeline.mmd` | Mermaid | Flowchart | CI/CD pipeline with pass/fail branches |
| `er-order-system.mmd` | Mermaid | ER diagram | Database entity relationships |
| `sequence-auth-flow.mmd` | Mermaid | Sequence diagram | Authentication flow with token validation |
| `gantt-sprint-plan.mmd` | Mermaid | Gantt chart | Sprint planning timeline |

## How to view the diagrams

**Easiest:** open a file in VS Code with a preview extension installed:

- PlantUML (`.puml`): the **PlantUML** extension (`jebbs.plantuml`, needs Java).
  Press `Alt+D` to preview.
- Mermaid (`.mmd`): any Mermaid preview extension.

**No install:** copy a file's contents into <https://www.plantuml.com/plantuml>
or <https://mermaid.live>.

**Render to an image from the command line:**

```bash
# PlantUML (needs Java and plantuml.jar from https://plantuml.com/download)
java -jar plantuml.jar sequence-order-flow.puml     # creates sequence-order-flow.png

# Mermaid (needs Node.js 22+; the first run downloads a headless Chromium)
npx -p @mermaid-js/mermaid-cli@12.2.0 mmdc -i flowchart-cicd-pipeline.mmd -o pipeline.png
```

On Ubuntu 23.10 or newer, if the Mermaid command stops with "No usable sandbox",
create a file `puppeteer.json` containing `{"args": ["--no-sandbox"]}` and add
`-p puppeteer.json` to the command.

## What to look for

- Compare a `.puml` file with its `.mmd` twin (for example `c4-c1-context`). Same
  diagram, different syntax. Which one is easier to read as text?
- Look at the header lines at the top of each file. Shared styling keeps a team's
  diagrams consistent.
- Notice how short the source is compared with the picture it produces.

## Try it yourself

1. Add a new state (for example `Refunded`) to `state-order-lifecycle.puml` and
   preview it. Then run `git diff` to see how small and readable the change is.
2. Add a new step to `flowchart-cicd-pipeline.mmd`, such as a security scan
   between build and test.
3. Draw a sequence diagram of something you know well (logging in to an app,
   placing an order) in either tool.

## Key takeaways

1. **Diagrams as code**: store them next to the source, version them in Git,
   review them in pull requests.
2. **PlantUML** is best for formal UML (class, sequence, state, activity).
3. **Mermaid** is lighter and renders natively in GitHub, GitLab, Notion and many
   docs tools.
4. **Keep diagrams focused**: one concept per diagram.
5. **Use consistent styling**: shared headers and themes across the team.
6. **Update diagrams in the same pull request** as the code changes they describe.
