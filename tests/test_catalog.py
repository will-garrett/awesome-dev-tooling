"""Unit tests for catalog schema checks and Markdown sync."""

from __future__ import annotations

import copy
import json
import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import catalog  # noqa: E402


def sample_entry(**overrides: object) -> dict:
    entry = {
        "id": "example-project",
        "name": "Example Project",
        "section": "cicd",
        "ecosystem": "polyglot",
        "category": "tool",
        "url": "https://github.com/example/project",
        "description": "A sufficiently long description of an example catalog entry for tests.",
        "tags": ["example", "tests"],
        "added_date": "2026-12-22",
        "updated_date": "2026-12-22",
        "status": "active",
    }
    entry.update(overrides)
    return entry


def sample_catalog(*entries: dict) -> dict:
    return {"version": 2, "entries": list(entries) or [sample_entry()]}


class SchemaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        schema = catalog.load_json(catalog.SCHEMA_PATH)
        if not isinstance(schema, dict):
            raise AssertionError("schema must be an object")
        cls.schema = schema

    def errors_for(self, data: dict) -> list[str]:
        return catalog.schema_errors(data, self.schema)

    def test_sample_entry_passes(self) -> None:
        self.assertEqual(self.errors_for(sample_catalog()), [])

    def test_accepts_v2_section_ecosystem_and_category(self) -> None:
        entry = sample_entry(
            section="build-systems",
            ecosystem="rust",
            category="cli",
        )
        self.assertEqual(self.errors_for(sample_catalog(entry)), [])

    def test_accepts_databases_apis_network_section(self) -> None:
        entry = sample_entry(
            section="databases-apis-network",
            ecosystem="go",
            category="library",
        )
        self.assertEqual(self.errors_for(sample_catalog(entry)), [])

    def test_accepts_every_catalog_section(self) -> None:
        self.assertEqual(len(catalog.SECTIONS), 12)
        for section, _title, _blurb, _icon in catalog.SECTIONS:
            entry = sample_entry(
                id=section if len(section) >= 3 else f"{section}-id",
                section=section,
                ecosystem="polyglot",
                category="tool",
                url=f"https://example.com/{section}",
            )
            self.assertEqual(self.errors_for(sample_catalog(entry)), [], section)

    def test_accepts_every_ecosystem_and_category(self) -> None:
        ecosystems = [key for key, _label in catalog.ECOSYSTEM_LABELS]
        categories = [
            "cli",
            "framework",
            "engine",
            "platform",
            "tool",
            "library",
            "plugin",
            "runtime",
        ]
        for ecosystem in ecosystems:
            entry = sample_entry(
                id=f"eco-{ecosystem}",
                ecosystem=ecosystem,
                url=f"https://example.com/eco-{ecosystem}",
            )
            self.assertEqual(self.errors_for(sample_catalog(entry)), [], ecosystem)
        for category in categories:
            entry = sample_entry(
                id=f"cat-{category}",
                category=category,
                url=f"https://example.com/cat-{category}",
            )
            self.assertEqual(self.errors_for(sample_catalog(entry)), [], category)

    def test_rejects_unknown_property(self) -> None:
        entry = sample_entry(stars=10)
        errors = self.errors_for(sample_catalog(entry))
        self.assertTrue(any("unexpected property" in error for error in errors), errors)

    def test_rejects_missing_section(self) -> None:
        entry = sample_entry()
        del entry["section"]
        errors = self.errors_for(sample_catalog(entry))
        self.assertTrue(any("section" in error for error in errors), errors)

    def test_rejects_bad_section(self) -> None:
        errors = self.errors_for(sample_catalog(sample_entry(section="claude")))
        self.assertTrue(any("section" in error for error in errors), errors)

    def test_rejects_ai_legacy_category(self) -> None:
        errors = self.errors_for(sample_catalog(sample_entry(category="sdk")))
        self.assertTrue(any("category" in error for error in errors), errors)

    def test_rejects_old_catalog_version(self) -> None:
        errors = self.errors_for({"version": 1, "entries": [sample_entry()]})
        self.assertTrue(any("version" in error for error in errors), errors)

    def test_rejects_non_https_url(self) -> None:
        errors = self.errors_for(sample_catalog(sample_entry(url="http://example.com/item")))
        self.assertTrue(any("url" in error for error in errors), errors)

    def test_rejects_bad_date(self) -> None:
        errors = self.errors_for(sample_catalog(sample_entry(added_date="2026-13-40")))
        self.assertTrue(any("added_date" in error for error in errors), errors)

    def test_rejects_duplicate_tags(self) -> None:
        errors = self.errors_for(sample_catalog(sample_entry(tags=["api", "api"])))
        self.assertTrue(any("duplicate item" in error for error in errors), errors)


class SemanticTests(unittest.TestCase):
    def test_duplicate_id_and_url(self) -> None:
        first = sample_entry()
        second = sample_entry(id="example-project", url="https://github.com/example/project")
        errors = catalog.semantic_errors(sample_catalog(first, second))
        self.assertTrue(any("duplicate id" in error for error in errors), errors)
        self.assertTrue(any("duplicate URL" in error for error in errors), errors)

    def test_duplicate_url_ignores_trailing_slash(self) -> None:
        first = sample_entry(id="one", url="https://example.com/tool")
        second = sample_entry(id="two", url="https://example.com/tool/")
        errors = catalog.semantic_errors(sample_catalog(first, second))
        self.assertTrue(any("duplicate URL" in error for error in errors), errors)

    def test_updated_date_before_added_date(self) -> None:
        entry = sample_entry(added_date="2026-12-22", updated_date="2026-12-01")
        errors = catalog.semantic_errors(sample_catalog(entry))
        self.assertTrue(any("earlier than" in error for error in errors), errors)

    def test_repo_url_must_differ_from_url(self) -> None:
        entry = sample_entry(repo_url="https://github.com/example/project")
        errors = catalog.semantic_errors(sample_catalog(entry))
        self.assertTrue(any("repo_url" in error for error in errors), errors)

    def test_rejects_awesome_list_url(self) -> None:
        entry = sample_entry(url="https://github.com/sindresorhus/awesome-nodejs")
        errors = catalog.semantic_errors(sample_catalog(entry))
        self.assertTrue(any("awesome-* list" in error for error in errors), errors)

    def test_rejects_awesome_list_repo_url(self) -> None:
        entry = sample_entry(repo_url="https://github.com/vinta/awesome-python")
        errors = catalog.semantic_errors(sample_catalog(entry))
        self.assertTrue(any("repo_url: meta awesome-* list" in error for error in errors), errors)

    def test_rejects_awesome_list_org_segment(self) -> None:
        entry = sample_entry(url="https://github.com/Awesome-Lists/some-project")
        errors = catalog.semantic_errors(sample_catalog(entry))
        self.assertTrue(any("awesome-* list" in error for error in errors), errors)

    def test_allows_name_that_contains_awesome(self) -> None:
        entry = sample_entry(url="https://github.com/example/my-awesome-tool")
        self.assertEqual(catalog.semantic_errors(sample_catalog(entry)), [])

    def test_rejects_whitespace_or_paren_in_url(self) -> None:
        spaced = sample_entry(url="https://example.com/has space")
        paren = sample_entry(url="https://example.com/bad)")
        for entry in (spaced, paren):
            errors = catalog.semantic_errors(sample_catalog(entry))
            self.assertTrue(any("whitespace or ')'" in error for error in errors), errors)

    def test_rejects_bracketed_or_padded_name(self) -> None:
        brackets = sample_entry(name="[Example]")
        padded = sample_entry(name=" Example ")
        for entry in (brackets, padded):
            errors = catalog.semantic_errors(sample_catalog(entry))
            self.assertTrue(any("name" in error for error in errors), errors)

    def test_rejects_multiline_description(self) -> None:
        entry = sample_entry(
            description=(
                "A sufficiently long description of an example catalog entry.\nSecond line."
            )
        )
        errors = catalog.semantic_errors(sample_catalog(entry))
        self.assertTrue(any("description" in error for error in errors), errors)

    def test_changelog_must_cover_entry_dates(self) -> None:
        data = sample_catalog(sample_entry(updated_date="2026-12-23"))
        errors = catalog.changelog_errors(data, "# Changelog\n\n## 2026-12-22\n\n- Seed\n")
        self.assertTrue(any("2026-12-23" in error for error in errors), errors)


def section_icon(section: str) -> str:
    for key, _title, _blurb, icon in catalog.SECTIONS:
        if key == section:
            return icon
    raise AssertionError(f"unknown section {section}")


def section_heading(section: str, title: str) -> str:
    return f"## {section_icon(section)} {title}"


class RenderTests(unittest.TestCase):
    def test_render_orders_sections_and_keeps_catalog_order(self) -> None:
        data = sample_catalog(
            sample_entry(
                id="cli-one",
                name="CLI One",
                section="cli-and-terminal",
                category="cli",
                ecosystem="rust",
                url="https://example.com/cli",
            ),
            sample_entry(
                id="zeta",
                name="Zeta",
                section="cicd",
                category="platform",
                ecosystem="polyglot",
                url="https://example.com/zeta",
            ),
            sample_entry(
                id="alpha",
                name="Alpha",
                section="cicd",
                category="cli",
                ecosystem="go",
                url="https://example.com/alpha",
            ),
        )
        first = catalog.render_readme(data)
        second = catalog.render_readme(data)
        self.assertEqual(first, second)
        self.assertLess(
            first.index(section_heading("cli-and-terminal", "CLIs, Shells & Terminal Tools")),
            first.index(section_heading("cicd", "CI/CD & Release Automation")),
        )
        self.assertLess(first.index("Zeta"), first.index("Alpha"))
        self.assertLess(first.index("(#cicd)"), first.index("## 🚀 CI/CD & Release Automation"))
        self.assertIn('<a id="cicd"></a>\n\n## 🚀 CI/CD & Release Automation', first)
        self.assertIn("**[Zeta](https://example.com/zeta)**", first)
        self.assertNotIn("scripts/generate.py", first)
        self.assertNotIn("scripts/validate.py", first)
        self.assertNotIn("Maintain the index", first)
        self.assertTrue(first.endswith("\n"))

    def test_render_places_docs_after_databases(self) -> None:
        data = sample_catalog(
            sample_entry(
                id="otel",
                name="OTel",
                section="profiling-debugging",
                category="runtime",
                ecosystem="cloud-native",
                url="https://example.com/otel",
            ),
            sample_entry(
                id="atlas-like",
                name="Schema Tool",
                section="databases-apis-network",
                category="cli",
                ecosystem="go",
                url="https://example.com/schema",
            ),
            sample_entry(
                id="docs-site",
                name="Docs Site",
                section="docs-diagramming",
                category="framework",
                ecosystem="javascript",
                url="https://example.com/docs",
            ),
            sample_entry(
                id="gh",
                name="Forge CLI",
                section="git-and-code-review",
                category="cli",
                ecosystem="go",
                url="https://example.com/gh",
            ),
        )
        rendered = catalog.render_readme(data)
        git_pos = rendered.index(
            section_heading("git-and-code-review", "Git, VCS & Code Review")
        )
        profiling = rendered.index(
            section_heading("profiling-debugging", "Debugging, Profiling & Observability")
        )
        databases = rendered.index(
            section_heading("databases-apis-network", "Databases, APIs & Network Dev Tools")
        )
        docs = rendered.index(section_heading("docs-diagramming", "Docs & Diagramming"))
        self.assertLess(git_pos, profiling)
        self.assertLess(profiling, databases)
        self.assertLess(databases, docs)

    def test_render_uses_twelve_section_order_and_titles(self) -> None:
        expected = [
            ("cli-and-terminal", "CLIs, Shells & Terminal Tools"),
            ("editors-ides", "Editors, IDEs & Language Servers"),
            ("build-systems", "Build Systems & Task Runners"),
            ("git-and-code-review", "Git, VCS & Code Review"),
            ("testing", "Testing & Benchmarking"),
            ("linters-and-formatters", "Linters, Formatters & Static Analysis"),
            ("profiling-debugging", "Debugging, Profiling & Observability"),
            ("containers-and-iac", "Containers, Local Dev, Sandboxes & IaC"),
            ("cicd", "CI/CD & Release Automation"),
            ("package-managers", "Package Managers & Supply-Chain Security"),
            ("databases-apis-network", "Databases, APIs & Network Dev Tools"),
            ("docs-diagramming", "Docs & Diagramming"),
        ]
        self.assertEqual(len(expected), len(catalog.SECTIONS))
        entries = [
            sample_entry(
                id=section if len(section) >= 3 else f"{section}-x",
                name=title,
                section=section,
                category="tool",
                ecosystem="polyglot",
                url=f"https://example.com/{section}",
            )
            for section, title in expected
        ]
        rendered = catalog.render_readme(sample_catalog(*entries))
        positions = [
            rendered.index(section_heading(section, title)) for section, title in expected
        ]
        self.assertEqual(positions, sorted(positions))
        for section, title in expected:
            icon = section_icon(section)
            self.assertIn(f"| {icon} [{title}](#{section}) | 1 |", rendered)
            self.assertIn(f'<a id="{section}"></a>\n\n## {icon} {title}', rendered)
        self.assertNotIn("scripts/generate.py", rendered)
        self.assertIn("[Contributing](CONTRIBUTING.md)", rendered)
        self.assertIn('<a id="cicd"></a>\n\n## 🚀 CI/CD & Release Automation', rendered)
        self.assertIn("| 🚀 [CI/CD & Release Automation](#cicd) | 1 |", rendered)
        self.assertIn(
            "Programmable CI, local runners, release/changelog automation, and GitOps deployment tools.",
            rendered,
        )

    def test_repository_catalog_passes(self) -> None:
        problems = catalog.validate_repository()
        self.assertEqual(problems, [], "\n".join(problems))

    def test_seed_catalog_includes_dagger(self) -> None:
        data = catalog.load_json(catalog.CATALOG_PATH)
        self.assertIsInstance(data, dict)
        entries = data["entries"]
        self.assertIsInstance(entries, list)
        dagger = next((entry for entry in entries if entry.get("id") == "dagger"), None)
        self.assertIsNotNone(dagger)
        assert dagger is not None
        self.assertEqual(dagger["url"], "https://github.com/dagger/dagger")
        self.assertEqual(dagger["section"], "cicd")
        self.assertGreaterEqual(len(entries), 100)
        self.assertLessEqual(len(entries), 140)

    def test_sync_detects_readme_drift(self) -> None:
        original = catalog.README_PATH.read_text(encoding="utf-8")
        try:
            catalog.README_PATH.write_text(original + "\nextra\n", encoding="utf-8")
            problems = catalog.sync_errors(catalog.load_json(catalog.CATALOG_PATH))
            self.assertTrue(any("README.md" in problem for problem in problems), problems)
        finally:
            catalog.README_PATH.write_text(original, encoding="utf-8")

    def test_sync_rejects_stale_docs(self) -> None:
        catalog.DOCS_DIR.mkdir(exist_ok=True)
        stray = catalog.DOCS_DIR / "notes.md"
        stray.write_text("# stale\n", encoding="utf-8")
        try:
            problems = catalog.sync_errors(catalog.load_json(catalog.CATALOG_PATH))
            self.assertTrue(any("docs/notes.md" in problem for problem in problems), problems)
        finally:
            stray.unlink()
            if not any(catalog.DOCS_DIR.iterdir()):
                catalog.DOCS_DIR.rmdir()

    def test_format_entry_bolds_the_project_link(self) -> None:
        active = catalog.format_entry(sample_entry())
        self.assertTrue(active.startswith("- **[Example Project](https://github.com/example/project)**"))
        self.assertIn("(`example`, `tests`)", active)
        self.assertNotIn("[active]", active)

        beta = catalog.format_entry(
            sample_entry(
                name="Beta Tool",
                url="https://example.com/beta",
                repo_url="https://github.com/example/beta",
                status="beta",
            )
        )
        self.assertIn("**[Beta Tool](https://example.com/beta)**", beta)
        self.assertIn("([repo](https://github.com/example/beta))", beta)
        self.assertIn("[beta]", beta)

    def test_render_includes_visual_directory_chrome(self) -> None:
        data = sample_catalog(
            sample_entry(
                id="local",
                name="Local Runtime",
                section="containers-and-iac",
                category="cli",
                ecosystem="rust",
                url="https://example.com/local",
                added_date="2026-12-22",
                updated_date="2026-12-22",
            ),
            sample_entry(
                id="js-tool",
                name="JS Tool",
                section="package-managers",
                category="cli",
                ecosystem="javascript",
                url="https://example.com/js-tool",
            ),
        )
        rendered = catalog.render_readme(data)
        self.assertTrue(rendered.startswith('<a id="top"></a>\n'))
        self.assertIn('<div align="center">', rendered)
        self.assertIn(
            '<img alt="Awesome Dev Tooling" src="assets/banner.jpg" width="100%">',
            rendered,
        )
        self.assertNotIn("banner-dark.svg", rendered)
        self.assertNotIn("banner-light.svg", rendered)
        self.assertIn("https://awesome.re/badge-flat2.svg", rendered)
        self.assertIn("https://awesome.re", rendered)
        self.assertIn("style=flat-square", rendered)
        self.assertIn("2%20entries", rendered)
        self.assertIn("2%20sections", rendered)
        self.assertIn(
            "https://img.shields.io/github/actions/workflow/status/will-garrett/awesome-dev-tooling/validate.yml",
            rendered,
        )
        self.assertIn(
            "https://github.com/will-garrett/awesome-dev-tooling/actions/workflows/validate.yml",
            rendered,
        )
        self.assertIn("2026--12--22", rendered)
        self.assertIn('<a id="explore"></a>', rendered)
        self.assertIn("## 🧭 Explore by Category", rendered)
        self.assertIn('<a id="architecture"></a>', rendered)
        self.assertIn("## 🗺️ Dev Tooling Stack Map", rendered)
        self.assertNotIn("```mermaid", rendered)
        self.assertNotIn("flowchart TB", rendered)
        self.assertIn(
            '<source media="(prefers-color-scheme: dark)" srcset="assets/stack-map-dark.svg">',
            rendered,
        )
        self.assertIn(
            '<source media="(prefers-color-scheme: light)" srcset="assets/stack-map-light.svg">',
            rendered,
        )
        self.assertIn(
            '<img alt="Dev Tooling Stack Map: Author &amp; Edit to Build &amp; Quality to Ship &amp; Run to Observe &amp; Document" src="assets/stack-map-light.svg" width="100%">',
            rendered,
        )
        self.assertIn("Author &amp; Edit", rendered)
        self.assertIn("Build &amp; Quality", rendered)
        self.assertIn("Ship &amp; Run", rendered)
        self.assertIn("Observe &amp; Document", rendered)
        self.assertIn('<a id="breakdown"></a>', rendered)
        self.assertIn("## 📊 Catalog Breakdown", rendered)
        self.assertIn("Polyglot", rendered)
        self.assertIn("JavaScript", rendered)
        self.assertIn("█", rendered)
        self.assertIn('<p align="right"><a href="#top">↑ Back to top</a></p>', rendered)
        self.assertIn("[Explore](#explore)", rendered)
        self.assertIn("[Stack map](#architecture)", rendered)
        self.assertIn("[Breakdown](#breakdown)", rendered)

    def test_every_section_has_a_distinct_icon(self) -> None:
        icons = [icon for _key, _title, _blurb, icon in catalog.SECTIONS]
        self.assertEqual(len(icons), 12)
        self.assertEqual(len(set(icons)), 12)
        self.assertTrue(all(icon.strip() for icon in icons))

    def test_banner_jpg_asset_exists(self) -> None:
        path = catalog.BANNER_JPG
        self.assertTrue(path.is_file(), path)
        self.assertGreater(path.stat().st_size, 1024)
        header = path.read_bytes()[:3]
        self.assertEqual(header, b"\xff\xd8\xff")

    def test_stack_map_svgs_are_generated_left_to_right(self) -> None:
        data = catalog.load_json(catalog.CATALOG_PATH)
        self.assertIsInstance(data, dict)
        dark = catalog.render_stack_map(data, "dark")
        light = catalog.render_stack_map(data, "light")
        self.assertEqual(dark, catalog.render_stack_map(data, "dark"))
        self.assertEqual(light, catalog.render_stack_map(data, "light"))
        self.assertNotEqual(dark, light)

        dark_root = ET.fromstring(dark)
        light_root = ET.fromstring(light)
        self.assertTrue(dark_root.tag.endswith("svg"))
        self.assertTrue(light_root.tag.endswith("svg"))
        self.assertEqual(dark_root.attrib.get("viewBox", "").split()[0:3], ["0", "0", "1200"])
        self.assertEqual(light_root.attrib.get("viewBox", "").split()[0:3], ["0", "0", "1200"])

        for svg in (dark, light):
            self.assertIn("Author &amp; Edit", svg)
            self.assertIn("Build &amp; Quality", svg)
            self.assertIn("Ship &amp; Run", svg)
            self.assertIn("Observe &amp; Document", svg)
            self.assertLess(svg.index("Author &amp; Edit"), svg.index("Build &amp; Quality"))
            self.assertLess(
                svg.index("Build &amp; Quality"),
                svg.index("Ship &amp; Run"),
            )
            self.assertLess(
                svg.index("Ship &amp; Run"),
                svg.index("Observe &amp; Document"),
            )
            self.assertIn("CI/CD &amp; Release", svg)
            self.assertIn("Editors &amp; IDEs", svg)
            self.assertIn("Docs &amp; Diagrams", svg)
            self.assertNotIn("@import", svg)
            self.assertNotIn("fonts.googleapis", svg)
            self.assertNotIn("<script", svg.lower())
            self.assertIn("#07111F" if svg is dark else "#F8FBFF", svg)
            self.assertIn(catalog.SVG_FONT, svg)

        grouped = catalog._by_section(data["entries"])
        self.assertIn(f">{len(grouped['cicd'])}</text>", dark)
        self.assertIn(f">{len(grouped['build-systems'])}</text>", light)

        for path, expected in (
            (catalog.STACK_MAP_DARK, dark),
            (catalog.STACK_MAP_LIGHT, light),
        ):
            self.assertTrue(path.is_file(), path)
            self.assertEqual(path.read_text(encoding="utf-8"), expected)

    def test_stack_map_grows_when_a_section_is_added(self) -> None:
        data = sample_catalog(sample_entry())
        original_layers = list(catalog.STACK_LAYERS)
        original_sections = list(catalog.SECTIONS)
        baseline = ET.fromstring(catalog.render_stack_map(data, "light"))
        baseline_height = int(baseline.attrib["viewBox"].split()[3])

        # Unmapped SECTIONS rows append onto the last stack layer. Our tallest
        # layers already have three rows, so two extras are needed to grow height.
        catalog.SECTIONS = original_sections + [
            (
                "example-extra-section",
                "Example Extra Section",
                "A placeholder section used to prove the stack map grows.",
                "✨",
            ),
            (
                "example-extra-section-two",
                "Example Extra Section Two",
                "A second placeholder section used to prove the stack map grows.",
                "🔧",
            ),
        ]
        try:
            svg = catalog.render_stack_map(data, "dark")
            root = ET.fromstring(svg)
            self.assertIn("Example Extra Section", svg)
            self.assertIn("Example Extra Section Two", svg)
            self.assertGreater(int(root.attrib["viewBox"].split()[3]), baseline_height)
        finally:
            catalog.SECTIONS = original_sections

        catalog.STACK_LAYERS = original_layers[:-1] + [
            (
                "operate",
                "Observe & Document",
                original_layers[-1][2]
                + [
                    ("example-extra-section", "Extra"),
                    ("example-extra-section-two", "Extra Two"),
                ],
            )
        ]
        try:
            taller = catalog.render_stack_map(data, "light")
            taller_root = ET.fromstring(taller)
            self.assertIn("Extra", taller)
            self.assertIn("Extra Two", taller)
            self.assertGreater(int(taller_root.attrib["viewBox"].split()[3]), baseline_height)
        finally:
            catalog.STACK_LAYERS = original_layers

    def test_sync_detects_stack_map_drift(self) -> None:
        original = catalog.STACK_MAP_DARK.read_text(encoding="utf-8")
        try:
            catalog.STACK_MAP_DARK.write_text(original + "\n", encoding="utf-8")
            problems = catalog.sync_errors(catalog.load_json(catalog.CATALOG_PATH))
            self.assertTrue(
                any("stack-map-dark.svg" in problem for problem in problems),
                problems,
            )
        finally:
            catalog.STACK_MAP_DARK.write_text(original, encoding="utf-8")

    def test_generated_readme_stays_human_facing(self) -> None:
        readme = catalog.README_PATH.read_text(encoding="utf-8")
        forbidden = [
            "scripts/generate.py",
            "scripts/validate.py",
            "python3 scripts/",
            "python scripts/",
            "data/catalog.json",
            "Maintain the index",
            "Do not edit",
            "agent instruction",
        ]
        for phrase in forbidden:
            self.assertNotIn(phrase, readme)
        self.assertNotIn("```mermaid", readme)
        self.assertNotIn("flowchart TB", readme)
        self.assertIn('src="assets/banner.jpg"', readme)
        self.assertIn('alt="Awesome Dev Tooling"', readme)
        self.assertIn('srcset="assets/stack-map-dark.svg"', readme)
        self.assertIn('srcset="assets/stack-map-light.svg"', readme)
        self.assertIn('src="assets/stack-map-light.svg"', readme)
        for key, title, _blurb, icon in catalog.SECTIONS:
            self.assertIn(f'<a id="{key}"></a>', readme)
            self.assertIn(f"## {icon} {title}", readme)
        self.assertTrue(catalog.BANNER_JPG.is_file())
        self.assertTrue(catalog.STACK_MAP_DARK.is_file())
        self.assertTrue(catalog.STACK_MAP_LIGHT.is_file())


class CopySafetyTests(unittest.TestCase):
    def test_schema_round_trip_does_not_mutate_sample(self) -> None:
        data = sample_catalog()
        snapshot = copy.deepcopy(data)
        schema = catalog.load_json(catalog.SCHEMA_PATH)
        self.assertIsInstance(schema, dict)
        catalog.schema_errors(data, schema)
        self.assertEqual(data, snapshot)
        json.dumps(data)


if __name__ == "__main__":
    unittest.main()
