# Demo 05 - Living Documentation: Generated from Code

## What this demo shows

Documentation generated straight from source code, so the docs and the code can
never drift apart. A Python script reads type hints, docstrings and the code's
structure and produces an API reference, a state diagram and a changelog.

## Files

| File | Format | What it demonstrates |
|------|--------|---------------------|
| `order_domain.py` | Python | Source code with rich docstrings and type hints (the "source of truth") |
| `generate_docs.py` | Python | Script that extracts documentation from the Python source |
| `output/api-reference.md` | Markdown | API reference generated from docstrings |
| `output/order-states.mmd` | Mermaid | State diagram generated from transition annotations |
| `output/changelog.md` | Markdown | Changelog generated from conventional commits |
| `adr-template.md` | Markdown | Blank ADR template to copy |
| `conventional-commits.md` | Markdown | Reference guide to the conventional commits format |

## Run it

Needs Python 3.12+ (standard library only).

```bash
cd demo05_living_documentation
python generate_docs.py
```

The script writes its results into `output/`. Open the generated files:

```bash
cat output/api-reference.md
cat output/order-states.mmd
cat output/changelog.md
```

To see the state diagram as a picture, paste `output/order-states.mmd` into
<https://mermaid.live> or open it with a Mermaid preview in VS Code.

## What to look for

- Open `order_domain.py` next to `output/api-reference.md`. Every part of the
  reference comes from something in the code.
- Find the `Transitions:` lines in the method docstrings of `order_domain.py`
  (for example `Transitions: DRAFT -> SUBMITTED`), then compare them with the
  generated diagram.

## Try it yourself

1. Change the docstring of a method in `order_domain.py` (for example
   `Order.submit`), run `python generate_docs.py` again, and run
   `git diff output/` to see the documentation update itself.
2. Add a new method with a docstring and type hints, and regenerate.
3. Add a new `Transitions:` line to a method docstring (for example
   `Transitions: SHIPPED -> RETURNED`), regenerate, and check that it appears in
   `output/order-states.mmd`.

When you are done, `git checkout -- .` puts the files back the way they were.

## Key takeaways

1. **Docs from source**: docstrings serve double duty, as IDE help and as
   generated docs.
2. **State diagrams from code**: transition annotations produce accurate
   diagrams.
3. **Changelogs from commits**: conventional commits make automated changelogs
   possible.
4. **CI generates on merge**: every merge can produce fresh documentation.
5. **Less manual maintenance**: spend writing effort on guides, not API
   references.
6. **Not everything should be generated**: tutorials, ADRs and runbooks need a
   human author.
