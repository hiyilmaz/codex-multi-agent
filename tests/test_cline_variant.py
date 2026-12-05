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

    def test_shared_skill_is_preserved_without_a_duplicate(self):
        shared = self.home / ".agents/skills/tdd-workflow/SKILL.md"
        shared.parent.mkdir(parents=True)
        shared.write_text("user skill")
        result = self.invoke()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(shared.read_text(), "user skill")
        self.assertFalse((self.runtime / "skills/tdd-workflow").exists())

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
