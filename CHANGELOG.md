# Changelog

Dates in this file match `added_date` and `updated_date` values in `data/catalog.json`.
The validator requires a `## YYYY-MM-DD` heading for every catalog date.

## 2026-12-22

### Added

- Initial catalog scaffold: `data/catalog.json` as the source of truth, `data/catalog.schema.json`, standard-library generator and validator scripts, theme-aware banner and stack-map SVGs, and a GitHub Actions workflow that validates on pull requests and pushes.
- Seed batch of 25 live-verified developer tooling entries across eleven sections: CI/CD (Dagger, Act, Woodpecker CI), Build Systems & Task Runners (Bazel, just, Nx), Containers & IaC (Terraform, Pulumi, Podman), Local Dev Environments (mise, direnv), CLI & Terminal Tools (ripgrep, fzf, Starship), Testing & Benchmarking (Playwright, k6), Linters & Formatters (Ruff, Biome), Package & Dependency Managers (uv, pnpm), Git & Code Review (lazygit, GitHub CLI), Profiling, Debugging & Observability (OpenTelemetry Collector), and Database & Migration Tooling (Atlas, golang-migrate).
- `CONTRIBUTING.md` with section, ecosystem, and category guidance for editing the catalog.
