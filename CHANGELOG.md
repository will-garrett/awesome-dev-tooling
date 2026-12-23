# Changelog

Dates in this file match `added_date` and `updated_date` values in `data/catalog.json`.
The validator requires a `## YYYY-MM-DD` heading for every catalog date.

## 2026-12-23

### Added

- Ghostty, Atuin, and Yazi under CLIs, Shells & Terminal Tools.
- basedpyright under Editors, IDEs & Language Servers.
- Ninja and sccache under Build Systems & Task Runners.
- git-cliff under Git, VCS & Code Review.
- hyperfine and cargo-nextest under Testing & Benchmarking.
- ty under Linters, Formatters & Static Analysis.
- bpftrace and Tracy under Debugging, Profiling & Observability.
- K9s under Containers, Local Dev, Sandboxes & IaC.
- zizmor under CI/CD & Release Automation.
- pixi and OSV-Scanner under Package Managers & Supply-Chain Security.
- Hurl under Databases, APIs & Network Dev Tools.
- Typst under Docs & Diagramming.

## 2026-12-22

### Added

- Initial catalog scaffold: `data/catalog.json` as the source of truth, `data/catalog.schema.json`, standard-library generator and validator scripts, theme-aware stack-map SVGs, and a GitHub Actions workflow that validates on pull requests and pushes.
- Rebranded the repository identity from `development-tooling` to `awesome-dev-tooling`, including README chrome, schema metadata, scripts, tests, and badge URLs.
- Synthwave pixel-art hero banner at `assets/banner.jpg`, wired into the generated README.
- Expanded the catalog to a comprehensive initial crawl of live-verified developer tooling across twelve sections: CLIs/Shells/Terminal, Editors/IDEs/LSP, Build Systems & Task Runners, Git/VCS & Code Review, Testing & Benchmarking, Linters/Formatters/SAST, Debugging/Profiling/Observability, Containers/Local Dev/Sandboxes/IaC, CI/CD & Release Automation, Package Managers & Supply-Chain Security, Databases/APIs/Network Dev Tools, and Docs & Diagramming (preserving seed entries including Dagger).
- `CONTRIBUTING.md` with section, ecosystem, and category guidance for editing the catalog.
