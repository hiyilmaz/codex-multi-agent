import concurrent.futures
import json
import os
from pathlib import Path
import runpy
import subprocess
from unittest.mock import patch
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
MODULES = "DOCS_RESEARCH FRONTEND MEMORY_ROUTING ORCHESTRATION RECORDS REMOTE_ADMIN REPO_TOOLS SECURITY TDD".split()
TOOLS = "ast-grep betterleaks context7 cplt github graphify opengrep osv-scanner serena".split()


class DeepSeekVariantTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name).resolve()
        self.target = self.home / "custom home"
        self.env = dict(os.environ, HOME=str(self.home), DSH_HOME=str(self.target))

    def install(self, *args):
        return subprocess.run([ROOT / "bin/codex-user-install", "--variant", "deepseek", *args],
                              env=self.env, capture_output=True, text=True)

    def test_native_assets_and_repeat_install(self):
        sentinel = self.target / "profiles/acp/cordis.patch.yml"
        sentinel.parent.mkdir(parents=True)
        sentinel.write_text("personal")
        with concurrent.futures.ThreadPoolExecutor(3) as pool:
            for result in pool.map(lambda _: self.install(), range(3)):
                self.assertEqual(result.returncode, 0, result.stderr)
        rule = (self.target / "AGENTS.md").read_text()
        self.assertIn(str(self.target / "registry/modules"), rule)
        self.assertIn("SOB", rule)
        self.assertEqual({p.name for p in (self.target / "registry/modules").glob("*.md")},
                         {f"CMA_{name}.md" for name in MODULES})
        for name in TOOLS + ["tdd-workflow", "record-archive", "hypothesis-workflow", "orchestration-gate"]:
            self.assertTrue((self.target / "skills" / name / "SKILL.md").is_file(), name)
        self.assertTrue((self.target / "skills/record-archive/scripts/record_archive.py").is_file())
        before = {p:p.stat().st_mtime_ns for p in self.target.rglob("*") if p.is_file()}
        self.assertEqual(self.install().returncode, 0)
        self.assertEqual(before, {p:p.stat().st_mtime_ns for p in self.target.rglob("*") if p.is_file()})
        self.assertEqual(sentinel.read_text(), "personal")

    def test_refuse_conflicts_and_symlinks(self):
        self.target.mkdir()
        rule = self.target / "AGENTS.md"
        rule.write_text("personal")
        self.assertNotEqual(self.install().returncode, 0)
        self.assertEqual(rule.read_text(), "personal")
        self.assertFalse((self.target / "registry").exists())
        other = self.home / "other"
        other.mkdir()
        destination = self.home / "alternate"
        destination.mkdir()
        (destination / "skills").symlink_to(other)
        self.assertNotEqual(self.install("--runtime-home", destination).returncode, 0)
        self.assertFalse((destination / "AGENTS.md").exists())
        self.assertEqual(list(other.iterdir()), [])
        self.assertNotEqual(self.install("--force").returncode, 0)

    def test_first_action_and_exact_policy_upgrade(self):
        self.target.mkdir()
        core = (ROOT / "GLOBAL_AGENTS_TEMPLATE.md").read_text().split("## Core Rules\n")[1]
        core = core.split("## Lazy Module Router")[0].strip()
        def render(source):
            return source.read_text().replace("CMA_CORE", core).replace(
                "DSH_HOME", str(self.target)).replace("DSH_MODULES", str(self.target / "registry/modules"))
        legacy = render(ROOT / "variants/deepseek/migrations/AGENTS.v1.md")
        policy = self.target / "AGENTS.md"
        policy.write_text(legacy + "personal addition\n")
        before = policy.stat().st_mtime_ns
        self.assertNotEqual(self.install().returncode, 0)
        self.assertEqual(policy.read_text(), legacy + "personal addition\n")
        self.assertEqual(before, policy.stat().st_mtime_ns)
        self.assertFalse((self.target / "registry").exists())
        policy.write_text(legacy)
        policy.chmod(0o600)
        result = self.install()
        self.assertEqual(result.returncode, 0, result.stderr)
        current = policy.read_text()
        self.assertIn("## First action", current)
        self.assertLess(current.index("## First action"), current.index("## Module routing"))
        instructions = " ".join(current.split())
        for required in ("puts the action on hold", "Make zero tool calls, including",
                         "answer directly from those two facts", "native scoped search",
                         "Once a scoped tool result answers the question, end discovery",
                         "Stay within the project root"):
            self.assertIn(required, instructions)
        backups = list(self.target.glob("AGENTS.md.cma-previous-*"))
        self.assertEqual([item.read_text() for item in backups], [legacy])
        self.assertEqual(current, render(ROOT / "variants/deepseek/home/AGENTS.md"))
        self.assertNotEqual(current, legacy)
        before = policy.stat().st_mtime_ns
        self.assertEqual(self.install().returncode, 0)
        self.assertEqual(before, policy.stat().st_mtime_ns)

    def test_specialist_policy_upgrades_only_exact_managed_content(self):
        activation = runpy.run_path(str(ROOT / "bin/deepseek-native-activate"))
        template = ROOT / "variants/deepseek/home/AGENTS.md"
        current = activation["render_policy"](template, self.target)
        legacy = (ROOT / "variants/deepseek/migrations/AGENTS.v1.md").read_bytes()
        prior = current
        for start, end in (
            (b"### Scope Lock", b"### Truthful Success Reporting"),
            (b"### Approval And Safety", b"### Execution Integrity"),
        ):
            prior = (
                prior[:prior.index(start)]
                + legacy[legacy.index(start):legacy.index(end)]
                + prior[prior.index(end):]
            )
        start = prior.index(b"## Native specialist calls")
        end = prior.index(b"Workspace declarations")
        earlier = prior[:start] + prior[end:]
        for version, old in (("first action", earlier), ("specialist routing", prior)):
            with self.subTest(version=version), tempfile.TemporaryDirectory(dir=self.home) as directory:
                runtime = Path(directory)
                target = ("--runtime-home", str(runtime))
                policy = runtime / "AGENTS.md"
                old = old.replace(os.fsencode(self.target), os.fsencode(runtime))
                policy.write_bytes(old + b"local edit")
                self.assertNotEqual(self.install(*target).returncode, 0)
                self.assertEqual(policy.read_bytes(), old + b"local edit")
                policy.write_bytes(old)
                result = self.install(*target)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(policy.read_bytes(), activation["render_policy"](template, runtime))
                backups = list(runtime.glob("AGENTS.md.cma-previous-*"))
                self.assertEqual([file.read_bytes() for file in backups], [old])
                self.assertEqual(self.install(*target).returncode, 0)
                self.assertEqual(list(runtime.glob("AGENTS.md.cma-previous-*")), backups)

    def test_gitmcp_policy_and_optional_connection_overlay(self):
        self.assertEqual(self.install().returncode, 0)
        policy = (self.target / "AGENTS.md").read_text()
        self.assertIn("use GitMCP", policy)
        self.assertIn("Do not call DeepWiki", policy)
        self.assertIn("state the gap", policy)
        overlay = self.target / "registry/mcp/public-repo.cordis.yml"
        servers = json.loads(overlay.read_text())[0]["insert"]
        self.assertEqual([(item["config"]["serverName"], item["config"]["url"])
                          for item in servers],
                         [("gitmcp", "https://gitmcp.io/docs")])
        self.assertFalse((self.target / "cordis.patch.yml").exists())

    def test_editor_replacement_at_publication_is_recovered(self):
        activation = runpy.run_path(str(ROOT / "bin/deepseek-native-activate"))
        self.target.mkdir()
        policy = self.target / "AGENTS.md"
        policy.write_bytes(b"managed")
        replacement = self.target / "editor-save"
        replacement.write_bytes(b"concurrent user edit")
        switch = activation["exchange"]
        def edit_then_switch(fd, first, second):
            if replacement.exists():
                os.replace(replacement, policy)
            switch(fd, first, second)
        migrate = activation["migrate_policy"]
        with patch.dict(migrate.__globals__, exchange=edit_then_switch):
            with self.assertRaisesRegex(ValueError, "changed"):
                migrate(self.target, b"managed", b"updated")
        self.assertEqual(policy.read_bytes(), b"concurrent user edit")

    def test_existing_project_preserves_policy_and_sibling_variants(self):
        project = self.home / "project"
        def init(name):
            return subprocess.run([ROOT / "bin/codex-project-init", "--variant", name, project],
                                  env=self.env, input="y\n", text=True, capture_output=True)
        self.assertEqual(init("codex").returncode, 0)
        (project / "AGENTS.md").write_text("project domain rules")
        result = init("deepseek")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual((project / "AGENTS.md").read_text(), "project domain rules")
        state = project / ".codex/template-state.json"
        self.assertEqual(json.loads(state.read_text())["variants"], ["codex", "deepseek"])
        before = state.read_bytes()
        self.assertEqual(init("deepseek").returncode, 0)
        self.assertEqual(state.read_bytes(), before)
