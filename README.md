<a id="top"></a>

<div align="center">

<img alt="Awesome Dev Tooling" src="assets/banner.jpg" width="100%">

[![Awesome](https://awesome.re/badge-flat2.svg)](https://awesome.re)
[![Entries](https://img.shields.io/badge/180%20entries-2563EB?style=flat-square)](#explore)
[![Sections](https://img.shields.io/badge/12%20sections-0F766E?style=flat-square)](#explore)
[![Validate](https://img.shields.io/github/actions/workflow/status/will-garrett/awesome-dev-tooling/validate.yml?branch=master&style=flat-square)](https://github.com/will-garrett/awesome-dev-tooling/actions/workflows/validate.yml)
[![Updated](https://img.shields.io/badge/updated-2026--12--29-334155?style=flat-square)](#breakdown)

A curated list of high-signal developer tooling across the modern software stack. Each link goes to the project itself.

[Explore](#explore) · [Stack map](#architecture) · [Breakdown](#breakdown) · [Contributing](CONTRIBUTING.md)

</div>

<a id="explore"></a>

## 🧭 Explore by Category

| Category | Entries | Focus |
| --- | ---: | --- |
| ⌨️ [CLIs, Shells & Terminal Tools](#cli-and-terminal) | 21 | Shells, terminal emulators, multiplexers, and everyday CLIs for search, files, diffs, and navigation. |
| 🧩 [Editors, IDEs & Language Servers](#editors-ides) | 11 | Editors, IDEs, language servers, and tree-sitter tooling for productive coding environments. |
| 🧱 [Build Systems & Task Runners](#build-systems) | 13 | Monorepo build systems, polyglot cache engines, and task runners that turn source into artifacts. |
| 🔀 [Git, VCS & Code Review](#git-and-code-review) | 12 | Modern VCS clients, Git TUIs/GUIs, stacked diffs, merge viewers, and hook managers. |
| 🧪 [Testing & Benchmarking](#testing) | 15 | Unit, integration, and E2E runners plus fuzzing, load testing, and benchmarking suites. |
| ✨ [Linters, Formatters & Static Analysis](#linters-and-formatters) | 15 | Fast linters, formatters, type checkers, and SAST engines that keep code reviewable. |
| 📡 [Debugging, Profiling & Observability](#profiling-debugging) | 15 | Debuggers, eBPF/flamegraph profilers, OpenTelemetry, and local log/trace/metric viewers. |
| 📦 [Containers, Local Dev, Sandboxes & IaC](#containers-and-iac) | 20 | Container runtimes and builders, K8s dev loops, Nix/devcontainers, sandboxes, and IaC tools. |
| 🚀 [CI/CD & Release Automation](#cicd) | 13 | Programmable CI, local runners, release/changelog automation, and GitOps deployment tools. |
| 📚 [Package Managers & Supply-Chain Security](#package-managers) | 16 | Language and system package managers plus SBOM, signing, provenance, and vulnerability scanners. |
| 🗄️ [Databases, APIs & Network Dev Tools](#databases-apis-network) | 16 | Migrations, schema tooling, DB CLIs/TUIs, HTTP/gRPC/GraphQL clients, mocks, and tunnels. |
| 📝 [Docs & Diagramming](#docs-diagramming) | 13 | Static doc sites, OpenAPI generators, diagram-as-code, and interactive developer runbooks. |

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="architecture"></a>

## 🗺️ Dev Tooling Stack Map

The list follows the stack from authoring and editing through build quality, shipping, and observability.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stack-map-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/stack-map-light.svg">
  <img alt="Dev Tooling Stack Map: Author &amp; Edit to Build &amp; Quality to Ship &amp; Run to Observe &amp; Document" src="assets/stack-map-light.svg" width="100%">
</picture>

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="breakdown"></a>

## 📊 Catalog Breakdown

<details open>
<summary>Entries by language &amp; stack</summary>

| Ecosystem | Share | Count |
| --- | --- | ---: |
| Polyglot | `███░░░░░░░░░` 23% | 42 |
| JavaScript | `██░░░░░░░░░░` 16% | 28 |
| Python | `█░░░░░░░░░░░` 9% | 16 |
| Go | `███░░░░░░░░░` 28% | 51 |
| Rust | `███░░░░░░░░░` 22% | 39 |
| Cloud Native | `█░░░░░░░░░░░` 2% | 4 |

</details>

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="cli-and-terminal"></a>

## ⌨️ CLIs, Shells & Terminal Tools

*21 entries · Shells, terminal emulators, multiplexers, and everyday CLIs for search, files, diffs, and navigation.*

- **[ripgrep](https://github.com/BurntSushi/ripgrep)** - Recursive regex search that respects .gitignore by default, skips binaries, and stays fast enough to replace everyday grep and ag usage. (`search`, `regex`, `gitignore`, `cli`)
- **[fzf](https://github.com/junegunn/fzf)** - General-purpose fuzzy finder for the terminal that filters stdin interactively and integrates with shells, editors, and git workflows. (`fuzzy-find`, `shell`, `navigation`, `cli`)
- **[Starship](https://github.com/starship/starship)** - Cross-shell prompt that shows git status, language runtimes, and other context modules with low latency on every prompt redraw. (`prompt`, `shell`, `git`, `cross-shell`)
- **[Nushell](https://github.com/nushell/nushell)** - Structured shell that pipes tables and records instead of opaque text, with built-in commands for filtering and transforming data. (`shell`, `structured-data`, `pipelines`, `cli`)
- **[fish](https://github.com/fish-shell/fish-shell)** - User-friendly interactive shell with autosuggestions, syntax highlighting, and sane scripting defaults without heavy configuration. (`shell`, `autosuggest`, `interactive`, `cli`)
- **[Zellij](https://github.com/zellij-org/zellij)** - Terminal workspace multiplexer with layouts, floating panes, and a plugin system for session-oriented development workflows. (`multiplexer`, `terminal`, `panes`, `sessions`)
- **[tmux](https://github.com/tmux/tmux)** - Terminal multiplexer that keeps sessions alive across disconnects and splits windows into panes for parallel CLI work. (`multiplexer`, `sessions`, `terminal`, `panes`)
- **[Alacritty](https://github.com/alacritty/alacritty)** - GPU-accelerated terminal emulator focused on speed and simplicity, with cross-platform configuration via a TOML file. (`terminal`, `gpu`, `emulator`, `cross-platform`)
- **[WezTerm](https://github.com/wezterm/wezterm)** - GPU-accelerated terminal emulator and multiplexer with Lua configuration, panes, tabs, and SSH integration in one binary. (`terminal`, `multiplexer`, `lua`, `gpu`)
- **[bat](https://github.com/sharkdp/bat)** - cat replacement that adds syntax highlighting, Git integration, and paging so file previews stay readable in the terminal. (`viewer`, `syntax`, `git`, `cli`)
- **[fd](https://github.com/sharkdp/fd)** - User-friendly find alternative with sensible defaults, colorized output, and fast recursive filename search. (`find`, `search`, `files`, `cli`)
- **[eza](https://github.com/eza-community/eza)** - Modern ls replacement with Git status, icons, tree views, and hyperlink support for clearer directory listings. (`ls`, `files`, `git`, `cli`)
- **[jq](https://github.com/jqlang/jq)** - Lightweight JSON processor for slicing, filtering, and transforming structured data in shell pipelines. (`json`, `filter`, `pipelines`, `cli`)
- **[delta](https://github.com/dandavison/delta)** - Syntax-highlighting pager for git and diff output with side-by-side views, word diffs, and themes tuned for code review. (`diff`, `git`, `pager`, `syntax`)
- **[zoxide](https://github.com/ajeetdsouza/zoxide)** - Smarter cd that learns frequently used directories and jumps to them with fuzzy matching across shells. (`navigation`, `cd`, `fuzzy`, `shell`)
- **[Ghostty](https://github.com/ghostty-org/ghostty)** - Native GPU-accelerated terminal emulator written in Zig that pairs platform-native UI with standards-compliant rendering and an embeddable libghostty core. (`terminal`, `zig`, `gpu`, `emulator`)
- **[Atuin](https://github.com/atuinsh/atuin)** - SQLite-backed shell history manager that replaces Ctrl-R with full-screen search filtered by directory, host, exit status, and duration, with optional encrypted sync. (`shell`, `history`, `sqlite`, `sync`, `cli`)
- **[Yazi](https://github.com/sxyazi/yazi)** - Asynchronous terminal file manager built in Rust with non-blocking I/O, prioritized background task scheduling, and multi-protocol inline image previews. (`file-manager`, `tui`, `async`, `cli`)
- **[lnav](https://github.com/tstack/lnav)** - Terminal log viewer that merges, timestamps-sorts, and highlights many log files at once, with SQL queries over parsed log fields. (`logs`, `viewer`, `sql`, `terminal`)
- **[dust](https://github.com/bootandy/dust)** - Disk-usage explorer that prints a proportional bar tree of the biggest directories, a faster-to-read replacement for du. (`disk-usage`, `files`, `cli`, `du`)
- **[btop](https://github.com/aristocratos/btop)** - Full-screen resource monitor for CPU, memory, disks, network, GPUs, and processes with mouse support and themes. (`monitoring`, `processes`, `tui`, `system`)

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="editors-ides"></a>

## 🧩 Editors, IDEs & Language Servers

*11 entries · Editors, IDEs, language servers, and tree-sitter tooling for productive coding environments.*

- **[Neovim](https://github.com/neovim/neovim)** - Extensible Vim-based editor with a modern Lua plugin API, built-in LSP client, and first-class terminal integration. (`editor`, `lsp`, `lua`, `terminal`)
- **[Zed](https://github.com/zed-industries/zed)** - High-performance collaborative code editor with GPU rendering, built-in collaboration, and a language-aware editing core. (`editor`, `gpu`, `collaboration`, `ide`)
- **[Helix](https://github.com/helix-editor/helix)** - Modal terminal editor with multiple selections, tree-sitter highlighting, and built-in LSP support without plugins. (`editor`, `modal`, `tree-sitter`, `lsp`)
- **[Visual Studio Code](https://github.com/microsoft/vscode)** - Extensible desktop code editor with an integrated terminal, debugger, and marketplace-driven language tooling. (`editor`, `ide`, `extensions`, `debugger`)
- **[rust-analyzer](https://github.com/rust-lang/rust-analyzer)** - Official Rust language server that powers IDE features such as completions, renames, and on-the-fly diagnostics. (`lsp`, `rust`, `ide`, `completions`)
- **[Tree-sitter](https://github.com/tree-sitter/tree-sitter)** - Incremental parsing library used by editors for precise syntax highlighting, structural editing, and code queries. (`parser`, `syntax`, `editors`, `incremental`)
- **[Pyright](https://github.com/microsoft/pyright)** - Fast static type checker for Python that also acts as a language server for completions and diagnostics in editors. (`lsp`, `python`, `types`, `checker`)
- **[clangd](https://github.com/clangd/clangd)** - Clang-based C/C++ language server providing completions, cross-references, and refactorings through the LSP protocol. (`lsp`, `cpp`, `clang`, `ide`)
- **[Lua Language Server](https://github.com/LuaLS/lua-language-server)** - Feature-rich Lua language server with type annotations, diagnostics, and editor integrations for Lua codebases. (`lsp`, `lua`, `types`, `diagnostics`)
- **[Lapce](https://github.com/lapce/lapce)** - Rust-powered code editor with a modal editing mode, remote development support, and a plugin system built on Wasm. (`editor`, `wasm`, `plugins`, `modal`)
- **[basedpyright](https://github.com/DetachHead/basedpyright)** - Community-maintained fork of Pyright adding stricter default type-checking rules, inlay hints, and open-source Pylance-style language server features. (`python`, `lsp`, `type-checker`, `ide`)

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="build-systems"></a>

## 🧱 Build Systems & Task Runners

*13 entries · Monorepo build systems, polyglot cache engines, and task runners that turn source into artifacts.*

- **[Bazel](https://github.com/bazelbuild/bazel)** - Hermetic, multi-language build system with fine-grained caching and remote execution for large monorepos and reproducible CI builds. (`build`, `monorepo`, `caching`, `hermetic`)
- **[just](https://github.com/casey/just)** - Command runner that stores project recipes in a justfile, with clearer syntax than Make and strong defaults for everyday developer tasks. (`task-runner`, `justfile`, `cli`, `recipes`)
- **[Nx](https://github.com/nrwl/nx)** - Monorepo toolkit that graphs project dependencies, caches task outputs, and distributes affected builds and tests across CI workers. (`monorepo`, `build`, `caching`, `typescript`)
- **[Turborepo](https://github.com/vercel/turborepo)** - High-performance build system for JavaScript and TypeScript monorepos with remote caching and task pipelines. (`monorepo`, `caching`, `javascript`, `pipelines`)
- **[Pants](https://github.com/pantsbuild/pants)** - Fast, scalable build system for monorepos that auto-infers dependencies and supports Python, Go, Java, and more. (`monorepo`, `build`, `python`, `caching`)
- **[Buck2](https://github.com/meta/buck2)** - Next-generation hermetic build system from Meta with a Starlark dialect, remote execution, and strong incrementality. (`build`, `hermetic`, `starlark`, `monorepo`)
- **[Earthly](https://github.com/earthly/earthly)** - Container-native build tooling that repeats CI builds locally with Dockerfile-like Earthfiles and shared caching. (`build`, `containers`, `ci`, `caching`)
- **[Task](https://github.com/go-task/task)** - Task runner and Makefile alternative that defines project commands in YAML with dependencies and variables. (`task-runner`, `yaml`, `cli`, `make`)
- **[Mage](https://github.com/magefile/mage)** - Make/rake-like build tool using Go instead of a DSL, so build targets are ordinary compiled Go functions. (`task-runner`, `golang`, `build`, `magefile`)
- **[mold](https://github.com/rui314/mold)** - Drop-in replacement for existing Unix linkers that links large C/C++ and Rust binaries in a fraction of the time. (`linker`, `cpp`, `rust`, `performance`)
- **[Ninja](https://github.com/ninja-build/ninja)** - Minimalist, low-overhead build executor designed as a fast target backend for generators like CMake and Meson to keep incremental rebuilds sub-second. (`build`, `incremental`, `cpp`, `backend`)
- **[sccache](https://github.com/mozilla/sccache)** - Compiler wrapper that caches Rust, C, and C++ build artifacts locally or across shared cloud object storage backends to accelerate CI and team builds. (`cache`, `compiler`, `rust`, `cpp`, `ci`)
- **[ccache](https://github.com/ccache/ccache)** - Compiler cache for C, C++, and Objective-C that reuses previous object files to cut rebuild times locally and in CI. (`cache`, `compiler`, `cpp`, `ci`)

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="git-and-code-review"></a>

## 🔀 Git, VCS & Code Review

*12 entries · Modern VCS clients, Git TUIs/GUIs, stacked diffs, merge viewers, and hook managers.*

- **[lazygit](https://github.com/jesseduffield/lazygit)** - Terminal UI for Git that stages hunks, rebases interactively, and manages branches without leaving a keyboard-driven interface. (`git`, `tui`, `rebase`, `staging`)
- **[GitHub CLI](https://github.com/cli/cli)** - Official gh command that creates pull requests, reviews diffs, manages issues, and drives GitHub workflows from the same shell as git. (`github`, `pull-requests`, `issues`, `cli`)
- **[Jujutsu](https://github.com/jj-vcs/jj)** - Git-compatible version control system with a first-class undo model, automatic staging, and conflict-friendly workflows. (`vcs`, `git-compatible`, `undo`, `cli`)
- **[GitUI](https://github.com/gitui-org/gitui)** - Blazing-fast terminal UI for Git written in Rust, focused on keyboard-driven staging, commits, and branch browsing. (`git`, `tui`, `rust`, `staging`)
- **[pre-commit](https://github.com/pre-commit/pre-commit)** - Framework for managing multi-language Git hooks that run formatters, linters, and checks before every commit. (`git-hooks`, `lint`, `python`, `automation`)
- **[Lefthook](https://github.com/evilmartians/lefthook)** - Fast Git hooks manager with YAML configuration, parallel runners, and first-class support for monorepo workflows. (`git-hooks`, `yaml`, `monorepo`, `cli`)
- **[Difftastic](https://github.com/Wilfred/difftastic)** - Structural diff tool that compares syntax trees so renames and reformats stay readable compared to line-based diffs. (`diff`, `syntax`, `git`, `review`)
- **[Git Town](https://github.com/git-town/git-town)** - Git workflow automation that keeps feature branches synced, ships stacked changes, and cleans up merged branches. (`git`, `workflow`, `branches`, `cli`)
- **[reviewdog](https://github.com/reviewdog/reviewdog)** - Automated code review runner that posts linter and static-analysis findings as forge comments on pull requests. (`code-review`, `lint`, `ci`, `comments`)
- **[gh-dash](https://github.com/dlvhdr/gh-dash)** - Terminal dashboard for GitHub pull requests and issues with configurable sections, filters, and keyboard actions. (`github`, `tui`, `pull-requests`, `dashboard`)
- **[git-cliff](https://github.com/orhun/git-cliff)** - Configurable changelog generator that parses Git commit history using Conventional Commits and custom Tera templates to produce release notes. (`git`, `changelog`, `releases`, `cli`)
- **[Sapling](https://github.com/meta/sapling)** - Meta's source-control client with stacked commits, smartlog, and undo, usable on top of existing Git repositories. (`vcs`, `git`, `stacked-commits`, `undo`)

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="testing"></a>

## 🧪 Testing & Benchmarking

*15 entries · Unit, integration, and E2E runners plus fuzzing, load testing, and benchmarking suites.*

- **[Playwright](https://github.com/microsoft/playwright)** - Browser automation and end-to-end test framework that drives Chromium, Firefox, and WebKit through one API with tracing and codegen. (`e2e`, `browser`, `automation`, `testing`)
- **[k6](https://github.com/grafana/k6)** - Load and performance testing tool that authors scenarios in JavaScript, runs them locally or at scale, and exports metrics for Grafana. (`load-testing`, `performance`, `javascript`, `metrics`)
- **[Vitest](https://github.com/vitest-dev/vitest)** - Vite-native unit test framework with Jest-compatible APIs, instant watch mode, and first-class TypeScript support. (`unit`, `vite`, `typescript`, `testing`)
- **[Jest](https://github.com/jestjs/jest)** - Zero-config JavaScript testing framework with snapshots, mocking, and a built-in assertion library for Node and browsers. (`unit`, `javascript`, `snapshots`, `testing`)
- **[pytest](https://github.com/pytest-dev/pytest)** - Pythonic test runner with fixtures, parametrization, and a large plugin ecosystem for unit through integration suites. (`python`, `fixtures`, `unit`, `testing`)
- **[Cypress](https://github.com/cypress-io/cypress)** - Browser-based end-to-end testing tool with time-travel debugging, automatic waiting, and a focused developer experience. (`e2e`, `browser`, `javascript`, `testing`)
- **[AFL++](https://github.com/AFLplusplus/AFLplusplus)** - Community-driven fuzzing suite that mutates inputs aggressively to find crashes and memory-safety bugs in native code. (`fuzzing`, `security`, `native`, `testing`)
- **[Locust](https://github.com/locustio/locust)** - Distributed load-testing framework that defines user behavior in Python and scales worker processes across machines. (`load-testing`, `python`, `distributed`, `performance`)
- **[Criterion.rs](https://github.com/criterion-rs/criterion.rs)** - Statistics-driven Rust benchmarking library that detects performance regressions with reliable measurement harnesses. (`benchmark`, `rust`, `performance`, `library`)
- **[Testcontainers](https://github.com/testcontainers/testcontainers-java)** - Library that spins up real Docker dependencies for integration tests and tears them down when the suite finishes. (`integration`, `docker`, `testing`, `java`)
- **[Hypothesis](https://github.com/HypothesisWorks/hypothesis)** - Property-based testing library for Python that generates shrinking examples to expose edge-case bugs automatically. (`property-based`, `python`, `fuzzing`, `testing`)
- **[hyperfine](https://github.com/sharkdp/hyperfine)** - Command-line benchmarking harness with statistical outlier detection, warmup runs, parameterized sweeps, and structured Markdown/JSON export. (`benchmarking`, `performance`, `cli`, `statistics`)
- **[cargo-nextest](https://github.com/nextest-rs/nextest)** - Process-per-test Cargo test runner with parallel execution, flaky-test retries, JUnit output, and partitioned CI runs for faster Rust test suites. (`rust`, `testing`, `cargo`, `ci`)
- **[Vegeta](https://github.com/tsenart/vegeta)** - Constant-rate HTTP load generator usable as a CLI or Go library, with latency histograms and plot output. (`load-testing`, `http`, `performance`, `golang`)
- **[StrykerJS](https://github.com/stryker-mutator/stryker-js)** - Mutation-testing framework for JavaScript and TypeScript that measures how well a test suite catches injected bugs. (`mutation-testing`, `javascript`, `typescript`, `testing`)

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="linters-and-formatters"></a>

## ✨ Linters, Formatters & Static Analysis

*15 entries · Fast linters, formatters, type checkers, and SAST engines that keep code reviewable.*

- **[Ruff](https://github.com/astral-sh/ruff)** - Rust-powered Python linter and formatter that replaces large Flake8/isort/Black stacks with one fast binary and shared configuration. (`python`, `lint`, `format`, `rust`)
- **[Biome](https://github.com/biomejs/biome)** - Web toolchain that formats and lints JavaScript, TypeScript, JSON, and CSS from one Rust CLI with first-class editor LSP support. (`javascript`, `typescript`, `lint`, `format`)
- **[ESLint](https://github.com/eslint/eslint)** - Pluggable JavaScript and TypeScript linter with a huge rule and plugin ecosystem for enforcing project style and correctness. (`javascript`, `lint`, `typescript`, `plugins`)
- **[Prettier](https://github.com/prettier/prettier)** - Opinionated code formatter that rewrites supported languages to a consistent style so reviews focus on behavior, not whitespace. (`format`, `javascript`, `style`, `cli`)
- **[golangci-lint](https://github.com/golangci/golangci-lint)** - Meta-linter for Go that runs dozens of analyzers in parallel behind one configuration and CI-friendly report format. (`golang`, `lint`, `static-analysis`, `ci`)
- **[Oxc](https://github.com/oxc-project/oxc)** - Collection of high-performance JavaScript tools including a parser, linter, and formatter written in Rust. (`javascript`, `lint`, `parser`, `rust`)
- **[mypy](https://github.com/python/mypy)** - Optional static type checker for Python that catches type errors before runtime using gradual typing annotations. (`python`, `types`, `static-analysis`, `cli`)
- **[ShellCheck](https://github.com/koalaman/shellcheck)** - Static analysis tool for shell scripts that flags common bash and sh pitfalls with actionable suggestions. (`shell`, `lint`, `bash`, `static-analysis`)
- **[Hadolint](https://github.com/hadolint/hadolint)** - Dockerfile linter that checks best practices and shell issues inside RUN instructions before images are built. (`docker`, `lint`, `containers`, `cli`)
- **[TFLint](https://github.com/terraform-linters/tflint)** - Terraform linter focused on possible errors, deprecated syntax, and provider-specific best practices. (`terraform`, `lint`, `iac`, `cli`)
- **[Semgrep](https://github.com/semgrep/semgrep)** - Lightweight static analysis engine that finds bugs and security issues with pattern rules that look like source code. (`sast`, `security`, `static-analysis`, `polyglot`)
- **[ty](https://github.com/astral-sh/ty)** - Rust-based Python type checker and language server from Astral engineered for incremental diagnostics on large codebases. (`python`, `type-checker`, `lsp`, `static-analysis`)
- **[actionlint](https://github.com/rhysd/actionlint)** - Static checker for GitHub Actions workflows that catches expression, type, and embedded shell-script errors before pushing. (`github-actions`, `lint`, `ci`, `static-analysis`)
- **[typos](https://github.com/crate-ci/typos)** - Low-false-positive spell checker for source code and docs, fast enough to gate every commit in CI. (`spellcheck`, `lint`, `docs`, `ci`)
- **[SQLFluff](https://github.com/sqlfluff/sqlfluff)** - Dialect-aware SQL linter and formatter that understands Jinja/dbt templating. (`sql`, `lint`, `format`, `dbt`)

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="profiling-debugging"></a>

## 📡 Debugging, Profiling & Observability

*15 entries · Debuggers, eBPF/flamegraph profilers, OpenTelemetry, and local log/trace/metric viewers.*

- **[OpenTelemetry Collector](https://github.com/open-telemetry/opentelemetry-collector)** - Vendor-neutral agent that receives, processes, and exports traces, metrics, and logs through a pluggable receiver-processor-exporter pipeline. (`otel`, `telemetry`, `tracing`, `metrics`)
- **[Pyroscope](https://github.com/grafana/pyroscope)** - Continuous profiling platform that stores CPU and memory profiles over time so you can compare hotspots across deployments. (`profiling`, `continuous`, `cpu`, `observability`)
- **[async-profiler](https://github.com/async-profiler/async-profiler)** - Low-overhead sampling profiler for Java and native code that produces flame graphs without stopping the JVM. (`profiling`, `java`, `flamegraph`, `sampling`)
- **[BCC](https://github.com/iovisor/bcc)** - Toolkit and library collection for writing eBPF programs that trace and profile Linux systems with high performance. (`ebpf`, `tracing`, `linux`, `profiling`)
- **[Tetragon](https://github.com/cilium/tetragon)** - eBPF-based security observability and runtime enforcement tool that traces process, network, and file activity in Kubernetes. (`ebpf`, `security`, `kubernetes`, `observability`)
- **[Jaeger](https://github.com/jaegertracing/jaeger)** - Distributed tracing platform for monitoring microservices request flows with sampling, storage backends, and a UI. (`tracing`, `microservices`, `otel`, `observability`)
- **[Loki](https://github.com/grafana/loki)** - Horizontally scalable log aggregation system inspired by Prometheus that indexes labels rather than full-text log content. (`logs`, `aggregation`, `grafana`, `observability`)
- **[Vector](https://github.com/vectordotdev/vector)** - High-performance observability data pipeline that collects, transforms, and routes logs, metrics, and traces. (`pipeline`, `logs`, `metrics`, `observability`)
- **[Delve](https://github.com/go-delve/delve)** - Debugger for the Go programming language with breakpoints, goroutine inspection, and editor/DAP integrations. (`debugger`, `golang`, `dap`, `cli`)
- **[Prometheus](https://github.com/prometheus/prometheus)** - Pull-based metrics monitoring system with a powerful query language, alerting rules, and a wide exporter ecosystem. (`metrics`, `monitoring`, `alerting`, `observability`)
- **[bpftrace](https://github.com/bpftrace/bpftrace)** - High-level eBPF tracing language and CLI backed by LLVM and libbpf for low-overhead kernel and user-space probes on live Linux systems. (`ebpf`, `tracing`, `linux`, `profiling`)
- **[Tracy](https://github.com/wolfpld/tracy)** - Real-time hybrid instrumentation and sampling profiler with nanosecond resolution, remote telemetry capture, and GPU/memory timeline inspection. (`profiler`, `performance`, `telemetry`, `cpp`)
- **[py-spy](https://github.com/benfred/py-spy)** - Sampling profiler that attaches to running Python processes without code changes and emits flame graphs or live top views. (`profiling`, `python`, `flamegraph`, `sampling`)
- **[samply](https://github.com/mstange/samply)** - Cross-platform command-line sampling profiler that opens recordings in the Firefox Profiler UI. (`profiling`, `sampling`, `firefox`, `cli`)
- **[rr](https://github.com/rr-debugger/rr)** - Record-and-replay debugger for Linux that lets gdb step backward through a deterministic recording of a failing run. (`debugger`, `record-replay`, `linux`, `gdb`)

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="containers-and-iac"></a>

## 📦 Containers, Local Dev, Sandboxes & IaC

*20 entries · Container runtimes and builders, K8s dev loops, Nix/devcontainers, sandboxes, and IaC tools.*

- **[Terraform](https://github.com/hashicorp/terraform)** - Declarative infrastructure-as-code CLI that plans and applies provider-backed resources with a reviewable state model across clouds. (`iac`, `infrastructure`, `providers`, `state`)
- **[Pulumi](https://github.com/pulumi/pulumi)** - Infrastructure-as-code platform that defines cloud resources in real languages such as TypeScript, Python, Go, and C# instead of a DSL. (`iac`, `cloud`, `sdk`, `typescript`)
- **[Podman](https://github.com/podman-container-tools/podman)** - Daemonless OCI container and pod manager with Docker-compatible commands, rootless mode, and Kubernetes YAML generation. (`containers`, `oci`, `rootless`, `pods`)
- **[mise](https://github.com/jdx/mise)** - Polyglot runtime and tool version manager that also loads project env files and runs tasks, replacing scattered asdf plugins and shell hooks. (`versions`, `runtime`, `env`, `tasks`)
- **[direnv](https://github.com/direnv/direnv)** - Shell extension that loads and unloads environment variables from authorized .envrc files as you enter and leave project directories. (`env`, `shell`, `dotenv`, `per-project`)
- **[Buildah](https://github.com/podman-container-tools/buildah)** - Tool that builds OCI container images without requiring a full container runtime daemon, useful for rootless and CI builds. (`containers`, `oci`, `images`, `build`)
- **[crane](https://github.com/google/go-containerregistry)** - Collection of Go libraries and the crane CLI for inspecting, copying, and mutating container images and registries. (`containers`, `registry`, `images`, `cli`)
- **[Tilt](https://github.com/tilt-dev/tilt)** - Local Kubernetes development environment that watches file changes, rebuilds images, and updates services in a tight loop. (`kubernetes`, `local-dev`, `hot-reload`, `cli`)
- **[Nix](https://github.com/NixOS/nix)** - Purely functional package manager that builds reproducible environments from declarative expressions across machines. (`reproducible`, `packages`, `environments`, `declarative`)
- **[Devbox](https://github.com/jetify-com/devbox)** - Nix-powered developer environment manager that creates isolated project shells from a simple JSON configuration. (`nix`, `local-dev`, `environments`, `cli`)
- **[devenv](https://github.com/cachix/devenv)** - Fast, declarative developer environments built on Nix with services, languages, and processes defined in one file. (`nix`, `local-dev`, `services`, `declarative`)
- **[Dev Containers CLI](https://github.com/devcontainers/cli)** - Reference CLI for opening and managing development containers defined by the Dev Container Specification. (`devcontainers`, `docker`, `local-dev`, `cli`)
- **[Firecracker](https://github.com/firecracker-microvm/firecracker)** - Secure microVM monitor designed for multi-tenant serverless and container workloads with fast startup and strong isolation. (`microvm`, `sandbox`, `virtualization`, `security`)
- **[kind](https://github.com/kubernetes-sigs/kind)** - Runs local Kubernetes clusters inside Docker containers for testing and developing cloud-native workloads on a laptop. (`kubernetes`, `local`, `docker`, `clusters`)
- **[OpenTofu](https://github.com/opentofu/opentofu)** - Community-driven open-source fork of Terraform that keeps the familiar HCL workflow under an open governance model. (`iac`, `terraform`, `opentofu`, `infrastructure`)
- **[Helm](https://github.com/helm/helm)** - Package manager for Kubernetes that templates, versions, and releases application charts across clusters. (`kubernetes`, `charts`, `packaging`, `cli`)
- **[K9s](https://github.com/derailed/k9s)** - Interactive terminal UI for navigating, inspecting, and managing live Kubernetes clusters with continuous resource watching and keyboard-driven workflows. (`kubernetes`, `tui`, `cluster`, `cli`)
- **[Lima](https://github.com/lima-vm/lima)** - Launches lightweight Linux VMs on macOS and Linux with file sharing and port forwarding, commonly used to run containerd or Docker. (`vm`, `containers`, `local-dev`, `macos`)
- **[dive](https://github.com/wagoodman/dive)** - Image-layer inspector that shows what each container layer adds and estimates wasted space. (`containers`, `images`, `layers`, `inspection`)
- **[Skaffold](https://github.com/GoogleContainerTools/skaffold)** - Inner-loop tool that rebuilds, redeploys, and syncs files to Kubernetes as you edit code. (`kubernetes`, `local-dev`, `hot-reload`, `containers`)

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="cicd"></a>

## 🚀 CI/CD & Release Automation

*13 entries · Programmable CI, local runners, release/changelog automation, and GitOps deployment tools.*

- **[Dagger](https://github.com/dagger/dagger)** - Programmable delivery engine with multi-language SDKs that builds, tests, and ships code identically on a laptop, in CI, or in the cloud. (`cicd`, `pipelines`, `containers`, `sdk`)
- **[Act](https://github.com/nektos/act)** - Runs GitHub Actions workflows in local Docker containers so you can debug jobs and composite actions before pushing to the forge. (`github-actions`, `local`, `docker`, `cicd`)
- **[Woodpecker CI](https://github.com/woodpecker-ci/woodpecker)** - Self-hostable CI/CD engine that runs pipeline steps in containers and plugs into GitHub, GitLab, Gitea, and Forgejo with a small agent model. (`cicd`, `self-hosted`, `pipelines`, `containers`)
- **[GoReleaser](https://github.com/goreleaser/goreleaser)** - Release automation tool that builds, packages, and publishes Go (and other) binaries to GitHub, Docker registries, and package managers. (`release`, `golang`, `packaging`, `automation`)
- **[semantic-release](https://github.com/semantic-release/semantic-release)** - Fully automated version management and package publishing driven by conventional commit messages. (`release`, `semver`, `changelog`, `automation`)
- **[Changesets](https://github.com/changesets/changesets)** - Versioning and changelog toolkit for multi-package JavaScript repositories that collects intentional change notes before release. (`monorepo`, `changelog`, `versioning`, `javascript`)
- **[Flux](https://github.com/fluxcd/flux2)** - GitOps toolkit that continuously reconciles Kubernetes clusters from Git repositories and OCI artifacts. (`gitops`, `kubernetes`, `cd`, `reconcile`)
- **[Argo CD](https://github.com/argoproj/argo-cd)** - Declarative continuous delivery tool for Kubernetes that syncs applications from Git and visualizes drift in a UI. (`gitops`, `kubernetes`, `cd`, `ui`)
- **[ko](https://github.com/ko-build/ko)** - Build and deploy Go applications to Kubernetes as container images without writing Dockerfiles. (`golang`, `containers`, `kubernetes`, `build`)
- **[ORAS](https://github.com/oras-project/oras)** - CLI and libraries for pushing and pulling OCI artifacts such as Helm charts, SBOMs, and signatures to registries. (`oci`, `registry`, `artifacts`, `supply-chain`)
- **[zizmor](https://github.com/zizmorcore/zizmor)** - Static security analyzer for GitHub Actions, Dependabot, and pre-commit configs that detects template injection, excessive permissions, and credential leaks. (`github-actions`, `security`, `static-analysis`, `cicd`)
- **[Renovate](https://github.com/renovatebot/renovate)** - Self-hostable dependency update bot that opens grouped, scheduled upgrade PRs across many package managers and platforms. (`dependencies`, `updates`, `bot`, `cicd`)
- **[release-please](https://github.com/googleapis/release-please)** - Maintains a release PR from Conventional Commits that bumps versions, writes changelogs, and tags releases on merge. (`release`, `changelog`, `conventional-commits`, `automation`)

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="package-managers"></a>

## 📚 Package Managers & Supply-Chain Security

*16 entries · Language and system package managers plus SBOM, signing, provenance, and vulnerability scanners.*

- **[uv](https://github.com/astral-sh/uv)** - High-speed Python package and project manager that resolves lockfiles, installs tools, and manages virtual environments from one binary. (`python`, `packaging`, `lockfile`, `venv`)
- **[pnpm](https://github.com/pnpm/pnpm)** - Node.js package manager that stores packages once in a content-addressable store and hard-links them into projects for fast installs. (`nodejs`, `packaging`, `monorepo`, `store`)
- **[Bun](https://github.com/oven-sh/bun)** - All-in-one JavaScript runtime and toolkit with a fast package manager, bundler, test runner, and Node-compatible APIs. (`javascript`, `runtime`, `packaging`, `bundler`)
- **[Homebrew](https://github.com/Homebrew/brew)** - Package manager for macOS and Linux that installs developer tools and libraries through a formula-and-cask ecosystem. (`packages`, `macos`, `linux`, `cli`)
- **[Poetry](https://github.com/python-poetry/poetry)** - Python dependency management and packaging tool that uses pyproject.toml for builds, lockfiles, and publishing. (`python`, `packaging`, `lockfile`, `pyproject`)
- **[asdf](https://github.com/asdf-vm/asdf)** - Extensible version manager that installs multiple language runtimes through a shared plugin interface and .tool-versions files. (`versions`, `runtime`, `plugins`, `cli`)
- **[fnm](https://github.com/Schniz/fnm)** - Fast Node.js version manager written in Rust with cross-shell support and automatic version switching via .node-version. (`nodejs`, `versions`, `rust`, `cli`)
- **[Trivy](https://github.com/aquasecurity/trivy)** - All-in-one security scanner for containers, filesystems, and Git repos covering vulnerabilities, misconfigurations, and secrets. (`security`, `vulnerabilities`, `containers`, `sbom`)
- **[Syft](https://github.com/anchore/syft)** - CLI tool that generates Software Bill of Materials from container images and filesystems in SPDX and CycloneDX formats. (`sbom`, `supply-chain`, `containers`, `cli`)
- **[Grype](https://github.com/anchore/grype)** - Vulnerability scanner for container images and filesystems that consumes SBOMs and reports matching CVEs. (`vulnerabilities`, `sbom`, `containers`, `security`)
- **[Cosign](https://github.com/sigstore/cosign)** - Sigstore tool for signing, verifying, and storing container image and artifact signatures with keyless OIDC flows. (`signing`, `supply-chain`, `oci`, `sigstore`)
- **[Gitleaks](https://github.com/gitleaks/gitleaks)** - Fast secret scanner for Git repositories, directories, and stdin that detects API keys and credentials before they ship. (`secrets`, `security`, `git`, `scanner`)
- **[pixi](https://github.com/prefix-dev/pixi)** - Cross-platform multi-language package manager and task runner built on the conda and PyPI ecosystems with reproducible lockfiles and Cargo-like ergonomics. (`package-manager`, `conda`, `lockfile`, `python`)
- **[OSV-Scanner](https://github.com/google/osv-scanner)** - Open-source vulnerability scanner from Google that matches project lockfiles and SBOMs against the OSV database via OSV-Scalibr. (`security`, `vulnerability`, `supply-chain`, `sbom`)
- **[OpenSSF Scorecard](https://github.com/ossf/scorecard)** - Scores a repository's security practices (branch protection, pinned deps, signed releases, etc.) to assess supply-chain risk. (`security`, `supply-chain`, `scoring`, `repository`)
- **[cargo-deny](https://github.com/EmbarkStudios/cargo-deny)** - Cargo plugin that checks Rust dependency graphs for advisories, disallowed licenses, banned crates, and untrusted sources. (`rust`, `cargo`, `licenses`, `security`, `advisories`)

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="databases-apis-network"></a>

## 🗄️ Databases, APIs & Network Dev Tools

*16 entries · Migrations, schema tooling, DB CLIs/TUIs, HTTP/gRPC/GraphQL clients, mocks, and tunnels.*

- **[Atlas](https://github.com/ariga/atlas)** - Database schema-as-code tool that plans declarative or versioned migrations from HCL, SQL, or ORM schemas and applies them safely. (`migrations`, `schema`, `sql`, `devops`)
- **[golang-migrate](https://github.com/golang-migrate/migrate)** - Database migration runner available as a CLI and Go library, with drivers for common SQL and NoSQL stores and ordered up/down scripts. (`migrations`, `sql`, `cli`, `golang`)
- **[curl](https://github.com/curl/curl)** - Ubiquitous command-line tool for transferring data with URLs, supporting HTTP, HTTPS, and dozens of other protocols. (`http`, `cli`, `networking`, `transfer`)
- **[grpcurl](https://github.com/fullstorydev/grpcurl)** - curl-like command-line client for gRPC servers that can list services, describe methods, and invoke RPCs with JSON payloads. (`grpc`, `http`, `cli`, `api`)
- **[Buf](https://github.com/bufbuild/buf)** - Protobuf toolchain that lints, formats, breaking-change checks, and generates code for API schemas in monorepos. (`protobuf`, `api`, `lint`, `codegen`)
- **[Bruno](https://github.com/usebruno/bruno)** - Git-friendly API client that stores collections as plain text on disk so teams can review and version HTTP requests. (`api`, `http`, `collections`, `git`)
- **[Hoppscotch](https://github.com/hoppscotch/hoppscotch)** - Open-source API development ecosystem for crafting REST, GraphQL, and WebSocket requests in the browser or desktop. (`api`, `http`, `graphql`, `client`)
- **[mitmproxy](https://github.com/mitmproxy/mitmproxy)** - Interactive TLS-capable intercepting proxy with a console UI, web interface, and Python scripting for HTTP debugging. (`proxy`, `http`, `tls`, `debugging`)
- **[cloudflared](https://github.com/cloudflare/cloudflared)** - Cloudflare Tunnel client that exposes local services securely without opening inbound firewall ports. (`tunnel`, `networking`, `cloudflare`, `cli`)
- **[pgcli](https://github.com/dbcli/pgcli)** - PostgreSQL command-line client with autocompletion, syntax highlighting, and smarter multi-line editing than psql alone. (`postgresql`, `cli`, `sql`, `tui`)
- **[sqlc](https://github.com/sqlc-dev/sqlc)** - Compiles SQL queries into type-safe Go (and other) code so application data access stays close to the database. (`sql`, `codegen`, `golang`, `type-safe`)
- **[goose](https://github.com/pressly/goose)** - Database migration tool that supports SQL and Go migration files with a simple CLI for up, down, and status commands. (`migrations`, `sql`, `golang`, `cli`)
- **[WireMock](https://github.com/wiremock/wiremock)** - API mock server that stubs HTTP endpoints for tests and local development with flexible request matching and record/playback. (`mock`, `http`, `testing`, `api`)
- **[Hurl](https://github.com/Orange-OpenSource/hurl)** - Plain-text HTTP runner and API integration testing CLI powered by libcurl that chains requests, captures response values, and asserts on headers and bodies. (`http`, `api-testing`, `curl`, `cli`)
- **[usql](https://github.com/xo/usql)** - Single psql-style CLI that connects to PostgreSQL, MySQL, SQLite, SQL Server, and dozens of other databases. (`sql`, `database`, `cli`, `multi-db`)
- **[dbmate](https://github.com/amacneil/dbmate)** - Framework-agnostic, plain-SQL schema migration tool distributed as a single binary. (`migrations`, `sql`, `schema`, `cli`)

<p align="right"><a href="#top">↑ Back to top</a></p>

<a id="docs-diagramming"></a>

## 📝 Docs & Diagramming

*13 entries · Static doc sites, OpenAPI generators, diagram-as-code, and interactive developer runbooks.*

- **[Docusaurus](https://github.com/meta/docusaurus)** - Static site generator optimized for documentation sites, with versioning, search, and React-based theming out of the box. (`docs`, `static-site`, `react`, `versioning`)
- **[Material for MkDocs](https://github.com/squidfunk/mkdocs-material)** - Popular MkDocs theme that turns Markdown into polished documentation sites with navigation, search, and dark mode. (`docs`, `mkdocs`, `markdown`, `theme`)
- **[VitePress](https://github.com/vuejs/vitepress)** - Vite- and Vue-powered static site generator tailored for fast documentation sites with Markdown-centric authoring. (`docs`, `vite`, `vue`, `markdown`)
- **[mdBook](https://github.com/rust-lang/mdBook)** - Command-line tool that creates online books from Markdown, widely used for Rust project and language documentation. (`docs`, `markdown`, `rust`, `books`)
- **[Mermaid](https://github.com/mermaid-js/mermaid)** - Diagramming and charting tool that renders flowcharts, sequence diagrams, and more from Markdown-friendly text definitions. (`diagrams`, `markdown`, `flowchart`, `docs`)
- **[D2](https://github.com/d2lang/d2)** - Modern diagram-as-code language and CLI that compiles declarative text into clean software architecture diagrams. (`diagrams`, `as-code`, `architecture`, `cli`)
- **[PlantUML](https://github.com/plantuml/plantuml)** - Text-based UML and diagram generator that embeds sequence, class, and activity diagrams into documentation pipelines. (`uml`, `diagrams`, `as-code`, `docs`)
- **[Swagger UI](https://github.com/swagger-api/swagger-ui)** - Interactive OpenAPI documentation browser that lets developers explore and try API operations from a generated UI. (`openapi`, `api-docs`, `swagger`, `ui`)
- **[Excalidraw](https://github.com/excalidraw/excalidraw)** - Virtual whiteboard for sketching diagrams with a hand-drawn feel, useful for architecture sessions and design notes. (`diagrams`, `whiteboard`, `sketch`, `collaboration`)
- **[Starlight](https://github.com/withastro/starlight)** - Documentation theme and toolkit for Astro that ships accessible navigation, i18n, and search for project docs sites. (`docs`, `astro`, `theme`, `i18n`)
- **[Typst](https://github.com/typst/typst)** - Fast markup-based typesetting compiler with an integrated scripting language, math layout, and incremental compilation as a modern alternative to LaTeX. (`typesetting`, `docs`, `pdf`, `markup`)
- **[Vale](https://github.com/vale-cli/vale)** - Markup-aware prose linter that enforces custom editorial style guides in Markdown, AsciiDoc, and reStructuredText. (`prose`, `lint`, `docs`, `style`)
- **[Redoc](https://github.com/Redocly/redoc)** - Renders OpenAPI definitions into a three-panel, searchable API reference site. (`openapi`, `api-docs`, `documentation`, `ui`)

<p align="right"><a href="#top">↑ Back to top</a></p>
