from concurrent.futures import ThreadPoolExecutor
import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class ClineVariantTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.home = Path(directory.name).resolve()
        self.runtime = self.home / ".cline"
        self.policy = self.runtime / "rules/cma-core.md"

    def invoke(self, tool="codex-user-install", *args):
        return subprocess.run(
            [ROOT / "bin" / tool, "--variant", "cline", *args],
            input="y\n", capture_output=True, text=True,
            env={**os.environ, "HOME": str(self.home)},
        )

    def test_install_is_additive_and_repeatable(self):
        for path in ["rules/personal.md", "data/settings/providers.json",
                     "data/settings/cline_mcp_settings.json", "data/settings/global-settings.json"]:
            file = self.runtime / path
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text("preserve")
        self.assertEqual(self.invoke().returncode, 0)
        self.assertIn("AGENTS.md", self.policy.read_text())
        self.assertTrue((self.runtime / "registry/modules/CMA_TDD.md").is_file())
        installed_skill = self.runtime / "skills/tdd-workflow/SKILL.md"
        source = ROOT / "variants/codex/home/skills/tdd-workflow/SKILL.md"
        self.assertEqual(installed_skill.read_bytes(), source.read_bytes())

        def snapshot():
            return {p: (p.read_bytes(), p.stat().st_mtime_ns)
                    for p in self.runtime.rglob("*") if p.is_file()}
        before = snapshot()
        self.assertEqual(self.invoke().returncode, 0)
        self.assertEqual(before, snapshot())
        self.assertEqual((self.runtime / "rules/personal.md").read_text(), "preserve")
        self.assertTrue(all(p.read_text() == "preserve" for p in (self.runtime / "data/settings").iterdir()))

    def test_every_cma_route_resolves_in_a_custom_home(self):
        runtime = self.home / "test workspace/.cline"
        result = self.invoke("codex-user-install", "--runtime-home", runtime)
        self.assertEqual(result.returncode, 0, result.stderr)
        rule = (runtime / "rules/cma-core.md").read_text()
        routes = {
            "DOCS_RESEARCH": "documentation", "FRONTEND": "browser",
            "MEMORY_ROUTING": "prior decisions", "ORCHESTRATION": "delegation",
            "RECORDS": "changelog", "REMOTE_ADMIN": "remote service",
            "REPO_TOOLS": "repository", "SECURITY": "permissions", "TDD": "bug",
        }
        modules = runtime / "registry/modules"
        self.assertEqual({p.stem for p in modules.glob("*.md")}, {"CMA_" + name for name in routes})
        self.assertIn(str(modules), rule)
        for name, trigger in routes.items():
            filename = f"CMA_{name}.md"
            self.assertTrue(any(filename in line and trigger in line.lower() for line in rule.splitlines()))
            content = (modules / filename).read_bytes()
            relative = Path("registry/modules") / filename
            override = ROOT / "variants/cline/home" / relative
            source = override if override.exists() else ROOT / "variants/codex/home" / relative
            self.assertEqual(content, source.read_bytes())
            self.assertGreater(len(content), 160)
        for skill in ("tdd-workflow", "hypothesis-workflow", "record-archive", "orchestration-gate"):
            self.assertTrue((runtime / "skills" / skill / "SKILL.md").is_file())
        self.assertTrue((runtime / "skills/record-archive/scripts/record_archive.py").is_file())

    def test_new_module_conflict_prevents_partial_upgrade(self):
        target = self.runtime / "registry/modules/CMA_FRONTEND.md"
        target.parent.mkdir(parents=True)
        target.write_text("personal")
        result = self.invoke()
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(target.read_text(), "personal")
        self.assertFalse(self.policy.exists())
        self.assertEqual(list(target.parent.iterdir()), [target])

    def test_conflict_and_symlink_fail_before_publication(self):
        self.policy.parent.mkdir(parents=True)
        self.policy.write_text("custom")
        self.assertNotEqual(self.invoke().returncode, 0)
        self.assertEqual(self.policy.read_text(), "custom")
        self.assertFalse((self.runtime / "registry").exists())
        self.policy.unlink()
        outside = self.home / "outside"
        outside.mkdir()
        (self.runtime / "registry").symlink_to(outside)
        self.assertNotEqual(self.invoke().returncode, 0)
        self.assertFalse(self.policy.exists())
        self.assertEqual(list(outside.iterdir()), [])

    def test_overlapping_first_installs_converge(self):
        with ThreadPoolExecutor(4) as pool:
            results = list(pool.map(lambda _: self.invoke(), range(4)))
        for result in results:
            self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("AGENTS.md", self.policy.read_text())
        self.assertIn("0 files added", self.invoke().stdout)

    def test_unverified_shared_skill_is_preserved_and_blocks_install(self):
        shared = self.home / ".agents/skills/tdd-workflow/SKILL.md"
        shared.parent.mkdir(parents=True)
        shared.write_text("user skill")
        result = self.invoke()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("shared skill", result.stderr)
        self.assertFalse(self.policy.exists())
        self.assertEqual(shared.read_text(), "user skill")
        self.assertFalse((self.runtime / "skills/tdd-workflow").exists())

    def test_matching_shared_skill_is_reused_without_duplication(self):
        relative = Path("skills/tdd-workflow/SKILL.md")
        shared = self.home / ".agents" / relative
        shared.parent.mkdir(parents=True)
        shared.write_bytes((ROOT / "variants/codex/home" / relative).read_bytes())
        result = self.invoke()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse((self.runtime / relative).exists())
        self.assertTrue(self.policy.exists())

    def test_force_and_symlinked_rule_file_are_rejected(self):
        self.assertNotEqual(self.invoke("codex-user-install", "--force").returncode, 0)
        self.assertFalse(self.runtime.exists())
        self.policy.parent.mkdir(parents=True)
        target = self.home / "personal.md"
        target.write_text("unchanged")
        self.policy.symlink_to(target)
        result = self.invoke()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("symbolic link", result.stderr)
        self.assertEqual(target.read_text(), "unchanged")
        self.assertFalse((self.runtime / "registry").exists())

    def test_fresh_and_additive_project_use_shared_instructions(self):
        project = self.home / "project"
        first = self.invoke("codex-project-init", project)
        self.assertEqual(first.returncode, 0, first.stderr)
        policy = project / "AGENTS.md"
        self.assertTrue(policy.is_file())
        policy.write_text("custom project instructions\n")
        second = self.invoke("codex-project-init", project)
        self.assertEqual(second.returncode, 0, second.stderr)
        self.assertEqual(policy.read_text(), "custom project instructions\n")
        self.assertFalse((project / ".cline").exists())
        manifest = json.loads((project / ".codex/template-state.json").read_text())
        self.assertEqual(manifest["variants"], ["cline"])
