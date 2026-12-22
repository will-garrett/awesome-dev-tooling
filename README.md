<a id="top"></a>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg">
  <img alt="development-tooling" src="assets/banner-light.svg" width="100%">
</picture>

[![Awesome](https://awesome.re/badge-flat2.svg)](https://awesome.re)
[![Entries](https://img.shields.io/badge/25%20entries-2563EB?style=flat-square)](#explore)
[![Sections](https://img.shields.io/badge/11%20sections-0F766E?style=flat-square)](#explore)
[![Validate](https://img.shields.io/github/actions/workflow/status/will-garrett/development-tooling/validate.yml?branch=master&style=flat-square)](https://github.com/will-garrett/development-tooling/actions/workflows/validate.yml)
[![Updated](https://img.shields.io/badge/updated-2026--12--22-334155?style=flat-square)](#breakdown)

A curated directory of developer tooling, organized by what each project is for. Each link goes to the project itself.

[Explore](#explore) · [Stack map](#architecture) · [Breakdown](#breakdown) · [Contributing](CONTRIBUTING.md)

</div>

<a id="explore"></a>

## 🧭 Explore by Category

| Category | Entries | Focus |
| --- | ---: | --- |
| 🚀 [CI/CD](#cicd) | 3 | Pipelines, programmable delivery engines, and local runners that build, test, and ship software. |
| 🧱 [Build Systems & Task Runners](#build-systems) | 3 | Compilers, monorepo orchestrators, and command runners that turn source into artifacts. |
| 📦 [Containers & IaC](#containers-and-iac) | 3 | Container engines and infrastructure-as-code tools for declaring and running environments. |
| 🖥️ [Local Dev Environments](#local-dev-environments) | 2 | Runtime managers and shell helpers that keep project toolchains and env vars consistent. |
| ⌨️ [CLI & Terminal Tools](#cli-and-terminal) | 3 | Everyday command-line utilities for search, navigation, and a productive shell. |
| 🧪 [Testing & Benchmarking](#testing) | 2 | End-to-end, load, and automated test frameworks that prove behavior under load and change. |
| ✨ [Linters & Formatters](#linters-and-formatters) | 2 | Static analysis and formatting toolchains that keep codebases consistent and reviewable. |
| 📚 [Package & Dependency Managers](#package-managers) | 2 | Installers and lockfile tools that resolve, cache, and publish project dependencies. |
| 🔀 [Git & Code Review](#git-and-code-review) | 2 | Terminal UIs, forge CLIs, and review bots that streamline version control and pull requests. |
| 📡 [Profiling, Debugging & Observability](#profiling-debugging) | 1 | Collectors and platforms for traces, metrics, logs, and continuous profiling in production. |
| 🗄️ [Database & Migration Tooling](#database-tooling) | 2 | Schema-as-code and migration runners that evolve databases safely across environments. |

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="architecture"></a>

## 🗺️ Dev Tooling Stack Map

The directory follows the stack from authoring and local setup through build quality, shipping, and operations.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stack-map-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/stack-map-light.svg">
  <img alt="Dev Tooling Stack Map: Author &amp; Setup to Build &amp; Quality to Ship &amp; Collaborate to Operate &amp; Data" src="assets/stack-map-light.svg" width="100%">
</picture>

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="breakdown"></a>

## 📊 Catalog Breakdown

<details open>
<summary>Entries by language &amp; stack</summary>

| Ecosystem | Share | Count |
| --- | --- | ---: |
| Polyglot | `██░░░░░░░░░░` 20% | 5 |
| JavaScript | `██░░░░░░░░░░` 16% | 4 |
| Python | `█░░░░░░░░░░░` 8% | 2 |
| Go | `████░░░░░░░░` 36% | 9 |
| Rust | `██░░░░░░░░░░` 16% | 4 |
| Cloud Native | `█░░░░░░░░░░░` 4% | 1 |

</details>

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="cicd"></a>

## 🚀 CI/CD

*3 entries · Pipelines, programmable delivery engines, and local runners that build, test, and ship software.*

- **[Dagger](https://github.com/dagger/dagger)** - Programmable delivery engine with multi-language SDKs that builds, tests, and ships code identically on a laptop, in CI, or in the cloud. (`cicd`, `pipelines`, `containers`, `sdk`)
- **[Act](https://github.com/nektos/act)** - Runs GitHub Actions workflows in local Docker containers so you can debug jobs and composite actions before pushing to the forge. (`github-actions`, `local`, `docker`, `cicd`)
- **[Woodpecker CI](https://github.com/woodpecker-ci/woodpecker)** - Self-hostable CI/CD engine that runs pipeline steps in containers and plugs into GitHub, GitLab, Gitea, and Forgejo with a small agent model. (`cicd`, `self-hosted`, `pipelines`, `containers`)

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="build-systems"></a>

## 🧱 Build Systems & Task Runners

*3 entries · Compilers, monorepo orchestrators, and command runners that turn source into artifacts.*

- **[Bazel](https://github.com/bazelbuild/bazel)** - Hermetic, multi-language build system with fine-grained caching and remote execution for large monorepos and reproducible CI builds. (`build`, `monorepo`, `caching`, `hermetic`)
- **[just](https://github.com/casey/just)** - Command runner that stores project recipes in a justfile, with clearer syntax than Make and strong defaults for everyday developer tasks. (`task-runner`, `justfile`, `cli`, `recipes`)
- **[Nx](https://github.com/nrwl/nx)** - Monorepo toolkit that graphs project dependencies, caches task outputs, and distributes affected builds and tests across CI workers. (`monorepo`, `build`, `caching`, `typescript`)

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="containers-and-iac"></a>

## 📦 Containers & IaC

*3 entries · Container engines and infrastructure-as-code tools for declaring and running environments.*

- **[Terraform](https://github.com/hashicorp/terraform)** - Declarative infrastructure-as-code CLI that plans and applies provider-backed resources with a reviewable state model across clouds. (`iac`, `infrastructure`, `providers`, `state`)
- **[Pulumi](https://github.com/pulumi/pulumi)** - Infrastructure-as-code platform that defines cloud resources in real languages such as TypeScript, Python, Go, and C# instead of a DSL. (`iac`, `cloud`, `sdk`, `typescript`)
- **[Podman](https://github.com/containers/podman)** - Daemonless OCI container and pod manager with Docker-compatible commands, rootless mode, and Kubernetes YAML generation. (`containers`, `oci`, `rootless`, `pods`)

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="local-dev-environments"></a>

## 🖥️ Local Dev Environments

*2 entries · Runtime managers and shell helpers that keep project toolchains and env vars consistent.*

- **[mise](https://github.com/jdx/mise)** - Polyglot runtime and tool version manager that also loads project env files and runs tasks, replacing scattered asdf plugins and shell hooks. (`versions`, `runtime`, `env`, `tasks`)
- **[direnv](https://github.com/direnv/direnv)** - Shell extension that loads and unloads environment variables from authorized .envrc files as you enter and leave project directories. (`env`, `shell`, `dotenv`, `per-project`)

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="cli-and-terminal"></a>

## ⌨️ CLI & Terminal Tools

*3 entries · Everyday command-line utilities for search, navigation, and a productive shell.*

- **[ripgrep](https://github.com/BurntSushi/ripgrep)** - Recursive regex search that respects .gitignore by default, skips binaries, and stays fast enough to replace everyday grep and ag usage. (`search`, `regex`, `gitignore`, `cli`)
- **[fzf](https://github.com/junegunn/fzf)** - General-purpose fuzzy finder for the terminal that filters stdin interactively and integrates with shells, editors, and git workflows. (`fuzzy-find`, `shell`, `navigation`, `cli`)
- **[Starship](https://github.com/starship/starship)** - Cross-shell prompt that shows git status, language runtimes, and other context modules with low latency on every prompt redraw. (`prompt`, `shell`, `git`, `cross-shell`)

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="testing"></a>

## 🧪 Testing & Benchmarking

*2 entries · End-to-end, load, and automated test frameworks that prove behavior under load and change.*

- **[Playwright](https://github.com/microsoft/playwright)** - Browser automation and end-to-end test framework that drives Chromium, Firefox, and WebKit through one API with tracing and codegen. (`e2e`, `browser`, `automation`, `testing`)
- **[k6](https://github.com/grafana/k6)** - Load and performance testing tool that authors scenarios in JavaScript, runs them locally or at scale, and exports metrics for Grafana. (`load-testing`, `performance`, `javascript`, `metrics`)

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="linters-and-formatters"></a>

## ✨ Linters & Formatters

*2 entries · Static analysis and formatting toolchains that keep codebases consistent and reviewable.*

- **[Ruff](https://github.com/astral-sh/ruff)** - Rust-powered Python linter and formatter that replaces large Flake8/isort/Black stacks with one fast binary and shared configuration. (`python`, `lint`, `format`, `rust`)
- **[Biome](https://github.com/biomejs/biome)** - Web toolchain that formats and lints JavaScript, TypeScript, JSON, and CSS from one Rust CLI with first-class editor LSP support. (`javascript`, `typescript`, `lint`, `format`)

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="package-managers"></a>

## 📚 Package & Dependency Managers

*2 entries · Installers and lockfile tools that resolve, cache, and publish project dependencies.*

- **[uv](https://github.com/astral-sh/uv)** - High-speed Python package and project manager that resolves lockfiles, installs tools, and manages virtual environments from one binary. (`python`, `packaging`, `lockfile`, `venv`)
- **[pnpm](https://github.com/pnpm/pnpm)** - Node.js package manager that stores packages once in a content-addressable store and hard-links them into projects for fast installs. (`nodejs`, `packaging`, `monorepo`, `store`)

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="git-and-code-review"></a>

## 🔀 Git & Code Review

*2 entries · Terminal UIs, forge CLIs, and review bots that streamline version control and pull requests.*

- **[lazygit](https://github.com/jesseduffield/lazygit)** - Terminal UI for Git that stages hunks, rebases interactively, and manages branches without leaving a keyboard-driven interface. (`git`, `tui`, `rebase`, `staging`)
- **[GitHub CLI](https://github.com/cli/cli)** - Official gh command that creates pull requests, reviews diffs, manages issues, and drives GitHub workflows from the same shell as git. (`github`, `pull-requests`, `issues`, `cli`)

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="profiling-debugging"></a>

## 📡 Profiling, Debugging & Observability

*1 entry · Collectors and platforms for traces, metrics, logs, and continuous profiling in production.*

- **[OpenTelemetry Collector](https://github.com/open-telemetry/opentelemetry-collector)** - Vendor-neutral agent that receives, processes, and exports traces, metrics, and logs through a pluggable receiver-processor-exporter pipeline. (`otel`, `telemetry`, `tracing`, `metrics`)

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="database-tooling"></a>

## 🗄️ Database & Migration Tooling

*2 entries · Schema-as-code and migration runners that evolve databases safely across environments.*

- **[Atlas](https://github.com/ariga/atlas)** - Database schema-as-code tool that plans declarative or versioned migrations from HCL, SQL, or ORM schemas and applies them safely. (`migrations`, `schema`, `sql`, `devops`)
- **[golang-migrate](https://github.com/golang-migrate/migrate)** - Database migration runner available as a CLI and Go library, with drivers for common SQL and NoSQL stores and ordered up/down scripts. (`migrations`, `sql`, `cli`, `golang`)

<p align="right"><a href="#top">↑ Back to top</a></p>
