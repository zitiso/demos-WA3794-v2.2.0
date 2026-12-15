# Demo 04 - Docs-as-Code Pipeline

## What this demo shows

A docs-as-code workflow, where documentation gets the same treatment as source
code: it is linted, spell-checked and validated automatically, and a CI pipeline
blocks changes that break the rules. The folder is laid out like a real project.

## Files

| File | Format | What it demonstrates |
|------|--------|---------------------|
| `docs/getting-started.md` | Markdown | A clean getting-started guide |
| `docs/api-guide.md` | Markdown | Has lint problems **on purpose**, so the linters have something to find |
| `docs/troubleshooting.md` | Markdown | A well-structured troubleshooting guide |
| `openapi.yaml` | OpenAPI 3.0 | API specification to validate with Spectral |
| `.github/workflows/docs-ci.yml` | GitHub Actions | CI pipeline that runs all the checks below |
| `.markdownlint.yml` | YAML | markdownlint configuration (which rules are on or off) |
| `cspell.json` | JSON | Spell checker configuration with a custom tech dictionary |
| `.spectral.yaml` | YAML | Spectral ruleset (Spectral needs one to run) |
| `lint_docs.py` | Python | A small custom doc linter, to show how such tools work |

Files starting with a dot are hidden by default. Use `ls -a` to see them.

## Run it

All commands run from this folder:

```bash
cd demo04_docs_as_code
```

### 1. The custom linter (Python only)

```bash
python lint_docs.py docs/
```

Expected: it reports problems in `docs/api-guide.md` and exits with an error
code. That is the point: in CI, a non-zero exit code fails the build.

### 2. markdownlint, cspell and Spectral (need Node.js 22+)

`npx` downloads each tool the first time and runs the exact version used in the
CI pipeline, so you do not need to install anything globally.

```bash
# Markdown style and formatting
npx --yes markdownlint-cli@0.50.1 'docs/**/*.md'

# Spelling (uses the custom words in cspell.json)
npx --yes cspell@10.7.0 'docs/**/*.md'

# OpenAPI validation (uses .spectral.yaml)
npx --yes @stoplight/spectral-cli@6.17.1 lint openapi.yaml
```

Expected results:

- **markdownlint** fails `api-guide.md` (on purpose) and also reports three code
  blocks without a language in `troubleshooting.md` (rule MD040), which the
  custom linter does not check for.
- **cspell** flags a deliberate typo.
- **Spectral** reports style warnings but no errors.

## What to look for

- Compare what `lint_docs.py` finds with what markdownlint finds. A real tool
  covers far more rules than a quick script.
- Open `.github/workflows/docs-ci.yml` and match each step to a command above.
  The pipeline runs exactly what you just ran by hand.
- Look at the `words` list in `cspell.json`. Every team needs its own dictionary
  of product names and jargon.

## Try it yourself

1. Fix the problems in `docs/api-guide.md` one by one until every linter passes.
2. Add the missing languages to the code blocks in `docs/troubleshooting.md`
   (for example `` ```bash ``) and run markdownlint again.
3. Turn off a rule in `.markdownlint.yml` and see how the results change. Which
   rules would your team want?
4. Introduce a spelling mistake in `getting-started.md` and watch cspell catch it.
   Then add a legitimate technical word to `cspell.json`.

When you are done, `git checkout -- .` puts the files back the way they were.

## Key takeaways

1. **Docs live in the repo**: same pull request, same review, same CI.
2. **Lint docs like code**: markdownlint for formatting, cspell for spelling.
3. **Validate API specs**: Spectral catches style problems and mistakes in the
   spec.
4. **Check links**: tools like lychee or markdown-link-check catch broken links.
5. **Automate in CI**: every pull request that touches docs gets validated.
6. **Custom dictionaries**: add your tech terms so the spell checker does not
   flag them.
