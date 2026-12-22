# Contributing

`data/catalog.json` is the source of truth. [`README.md`](README.md) and the stack-map SVGs in [`assets/`](assets/) are generated from it. Edit the catalog, then regenerate the directory. Do not edit `README.md` or the stack-map SVGs by hand.

## Add or update an entry

1. Add or edit an object in the `entries` array of [`data/catalog.json`](data/catalog.json). The shape is [`data/catalog.schema.json`](data/catalog.schema.json).
2. Set `section` to the functional area the project belongs in:
   - `cicd` — CI/CD
   - `build-systems` — Build Systems & Task Runners
   - `containers-and-iac` — Containers & IaC
   - `local-dev-environments` — Local Dev Environments
   - `cli-and-terminal` — CLI & Terminal Tools
   - `testing` — Testing & Benchmarking
   - `linters-and-formatters` — Linters & Formatters
   - `package-managers` — Package & Dependency Managers
   - `git-and-code-review` — Git & Code Review
   - `profiling-debugging` — Profiling, Debugging & Observability
   - `database-tooling` — Database & Migration Tooling
3. Set `ecosystem` to `polyglot`, `javascript`, `python`, `go`, `rust`, or `cloud-native`.
4. Set `category` to `cli`, `framework`, `engine`, `platform`, `tool`, `library`, `plugin`, or `runtime`.
5. Point `url` at the project's own repository when a public repo exists. Use `repo_url` only when it is a different link from `url`.
6. Do not add meta `awesome-*` lists. Validation rejects a `url` or `repo_url` whose path has a segment starting with `awesome-` (for example `https://github.com/owner/awesome-ci`).
7. Keep `added_date` and `updated_date` as `YYYY-MM-DD`. `updated_date` cannot be earlier than `added_date`.
8. Add a `## YYYY-MM-DD` heading to [`CHANGELOG.md`](CHANGELOG.md) for every new `added_date` or `updated_date`.

Entries render in catalog order within each section. Put a project where you want it to appear.

## Scope

This directory covers developer tooling: CI/CD, build systems, containers and IaC, local environments, CLI utilities, testing, linters, package managers, git and review tools, observability, and database migrations. Pure AI apps, models, and coding agents belong in [`awesome-ai`](https://github.com/will-garrett/awesome-ai) instead.

## Regenerate and check

From the repository root:

```bash
python scripts/generate.py
python scripts/validate.py
python -m unittest discover -s tests -v
```

`python scripts/generate.py --check` exits with an error when `README.md` or the stack-map SVGs do not match the catalog. `python scripts/validate.py` checks the JSON Schema, duplicate ids and URLs, date order, changelog coverage, the ban on `awesome-*` list URLs, and that the generated directory and stack maps match the catalog. Both scripts use the Python standard library only.

Pages under `docs/` are not part of the directory. Validation fails if any `docs/*.md` file is present, so removed pages cannot drift back in.
