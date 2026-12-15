# Demo 03 - Technical Writing: BLUF, ADRs, READMEs, Runbooks

## What this demo shows

The technical writing formats developers use day to day. Each file is a complete,
standalone example you can reuse as a template in your own projects. There is
nothing to run: open the files and read them (VS Code's Markdown preview,
`Ctrl+Shift+V`, makes them easier to read).

## Files

| File | What it demonstrates |
|------|---------------------|
| `bluf-communication.md` | BLUF (Bottom Line Up Front) writing, with a bad and a good version side by side |
| `adr-0001-use-postgresql.md` | ADR (Architecture Decision Record) for a database choice |
| `adr-0002-event-driven-architecture.md` | ADR for adopting event-driven patterns |
| `project-readme.md` | A well-structured project README |
| `runbook-high-error-rate.md` | On-call runbook with step-by-step investigation |
| `incident-report-2026-01-15.md` | Blameless incident report (postmortem) |
| `api-changelog.md` | Changelog following the conventional commits format |

## What to look for

- **BLUF:** compare the bottom-up and top-down versions. How long does it take to
  find the point in each?
- **ADRs:** the most valuable sections are "Alternatives Considered" and
  "Consequences". They record *why*, which is what gets lost over time.
- **README:** notice how it serves both the one-minute skimmer (Quick Start) and
  the deep reader (Architecture, Configuration).
- **Runbook:** every step is specific and copy-pasteable. Nobody should have to
  think hard during an incident.
- **Incident report:** look at the language. It describes what the *system*
  allowed to happen, not who to blame.

## Try it yourself

1. Pretend you are on call and follow `runbook-high-error-rate.md` step by step.
   Is anything unclear? What would you add?
2. Write an ADR for a decision from your own work (a framework, a database, a
   hosting choice), using `adr-0001-use-postgresql.md` as a template.
3. Take a recent long email or chat message you wrote and rewrite it BLUF style.

## Key takeaways

1. **BLUF**: lead with the conclusion, not the journey. Respect the reader's time.
2. **ADRs**: record WHY decisions were made. Future you will thank present you.
3. **READMEs**: serve both skimmers (Quick Start) and deep readers (Architecture,
   Config).
4. **Runbooks**: step by step, with copy-pasteable commands. No ambiguity during
   an incident.
5. **Keep docs next to code**: same repo, same pull request, same review process.
6. **Review docs like code**: style, accuracy, completeness and freshness.
