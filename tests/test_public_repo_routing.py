import json
from pathlib import Path
import runpy
import unittest


ROOT = Path(__file__).resolve().parents[1]
ROUTER = Path("registry/modules/CMA_REPO_TOOLS.md")
URL = "https://gitmcp.io/docs"


class PublicRepositoryRoutingTests(unittest.TestCase):
    def test_all_shared_variant_routers_use_only_gitmcp(self):
        for name in ("codex", "claude", "opencode", "grok"):
            with self.subTest(name=name):
                text = (ROOT / "variants" / name / "home" / ROUTER).read_text()
                self.assertIn("GitMCP, public repositories only", text)
                self.assertIn("Do not call DeepWiki, including as a fallback.", text)
                self.assertIn("state the evidence gap", text)

    def test_remote_registration_shapes(self):
        parity = runpy.run_path(str(ROOT / "bin/cma-mcp-parity"))
        self.assertEqual(parity["claude_servers"]()["gitmcp"], {"type": "http", "url": URL})
        self.assertEqual(parity["opencode_servers"]()["gitmcp"],
                         {"type": "remote", "url": URL, "enabled": True})
        self.assertNotIn("deepwiki", parity["claude_servers"]())
        config = json.loads((ROOT / "variants/opencode/home/opencode.json").read_text())
        self.assertNotIn("mcp", config)

    def test_deepseek_uses_its_own_preexisting_router(self):
        assets = runpy.run_path(str(ROOT / "bin/deepseek-native-activate"))["assets"]
        router = ROOT / "variants/deepseek/home" / ROUTER
        self.assertEqual(assets(Path("/tmp/dsh"))[ROUTER], router.read_bytes())
        self.assertIn(b"GitMCP, public repositories only", router.read_bytes())
