# Demo 02 - C4 Model: Context, Container, Component

## What this demo shows

The C4 model for visualizing software architecture. It gives you four levels of
zoom, each telling a different story to a different audience:

1. **Context** (Level 1): who uses the system and why? For stakeholders and new
   team members.
2. **Container** (Level 2): what are the deployable units? For architects and
   DevOps.
3. **Component** (Level 3): what are the major building blocks inside one
   container? For developers.
4. **Deployment** (Level 4 in this demo): where does it run? For operations and
   infrastructure teams.

All the diagrams describe an **Online Marketplace**: a platform that connects
buyers and sellers, handling product search, ordering, payment and fulfillment.

## Files

| File | Format | C4 level | What it shows |
|------|--------|----------|---------------|
| `c4-level1-context.puml` | PlantUML | System Context | External users and systems interacting with the marketplace |
| `c4-level2-container.puml` | PlantUML | Container | Services, databases, queues and frontends |
| `c4-level3-component.puml` | PlantUML | Component | Internal structure of the Order Service |
| `c4-level4-deployment.puml` | PlantUML | Deployment | Kubernetes cluster, cloud infrastructure |
| `c4-level1-context.mmd` | Mermaid | System Context | Same context diagram in Mermaid |
| `c4-level2-container.mmd` | Mermaid | Container | Same container diagram in Mermaid |

## Color conventions

| Color | Meaning |
|-------|---------|
| Blue | User-facing applications (Web, Mobile) |
| Green | Backend services |
| Orange | Infrastructure adapters (DB repositories, API clients) |
| Yellow | Domain/business logic |
| Gray | External systems (not owned by the team) |

## How to view the diagrams

Open the files with a PlantUML or Mermaid preview in VS Code, or paste them into
<https://www.plantuml.com/plantuml> or <https://mermaid.live>. To render images
from the command line:

```bash
# PlantUML (needs Java and plantuml.jar from https://plantuml.com/download)
java -jar plantuml.jar c4-level1-context.puml

# Mermaid (needs Node.js 22+; the first run downloads a headless Chromium)
npx -p @mermaid-js/mermaid-cli@12.2.0 mmdc -i c4-level1-context.mmd -o context.png
```

On Ubuntu 23.10 or newer, if the Mermaid command stops with "No usable sandbox",
create a file `puppeteer.json` containing `{"args": ["--no-sandbox"]}` and add
`-p puppeteer.json` to the command.

## What to look for

- Walk through levels 1 to 4 in order and notice how each one zooms in on part of
  the previous one.
- Read the labels on the arrows. Good C4 arrows say both the **protocol** and the
  **purpose** (for example "HTTPS / REST" or "AMQP / Order Events").
- Find the trust boundaries. They show where security matters most.

## Try it yourself

1. Ask yourself which level you would show to a VP, to the operations team and to
   a new developer joining the team.
2. Add a new external system to the context diagram (for example a fraud
   detection service) and decide which containers in Level 2 would talk to it.
3. Sketch a Level 1 context diagram for a system you work on. It is the most
   useful diagram and the one most often skipped.

## Key takeaways

1. Start with Context, even for internal tools.
2. The Container diagram is the level teams refer to most.
3. Only draw Component diagrams for complex services (avoid over-documenting).
4. Label arrows with **protocol** and **purpose**.
5. Use trust boundaries to highlight security zones.
6. Keep diagrams in the repo and update them with code changes.
