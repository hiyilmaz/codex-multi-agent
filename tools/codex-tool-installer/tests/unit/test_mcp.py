import unittest

from codex_tool_installer.manifest import TOOL_MANIFEST
from codex_tool_installer.mcp import verify_mcp
from codex_tool_installer.models import Status


class Client:
    def __init__(self, visible=True, tools=(), succeeds=True): self.is_visible, self.tool_names, self.succeeds, self.calls = visible, tools, succeeds, []
    def visible(self, name): return self.is_visible
    def tools(self, name): return self.tool_names
    def call_read_only(self, name, tool, arguments=None): self.calls.append((name, tool, arguments)); return self.succeeds


class McpTests(unittest.TestCase):
    gitmcp_tools = ("fetch_generic_documentation", "fetch_generic_url_content", "search_generic_code")

    def test_credentials_and_codex_visibility_are_required(self):
        self.assertEqual(Status.AUTH_REQUIRED, verify_mcp(TOOL_MANIFEST["github"], Client(), False).status)
        self.assertEqual(Status.INVALID_CONFIG, verify_mcp(TOOL_MANIFEST["github"], Client(False), True).status)

    def test_read_only_functional_validation(self):
        github = Client(tools=("search_repositories",))
        self.assertEqual(Status.HEALTHY, verify_mcp(TOOL_MANIFEST["github"], github).status)
        self.assertEqual("search_repositories", github.calls[0][1])
        context = Client(tools=("resolve-library-id", "query-docs"), succeeds=False)
        self.assertEqual(Status.BROKEN, verify_mcp(TOOL_MANIFEST["context7"], context).status)

    def test_gitmcp_renames_are_reported_without_false_pass(self):
        client = Client(tools=("fetch_documentation", *self.gitmcp_tools[1:]))
        state = verify_mcp(TOOL_MANIFEST["gitmcp"], client)
        self.assertEqual(Status.BROKEN, state.status)
        self.assertIn("missing=fetch_generic_documentation", state.detail)
        self.assertIn('expected=["fetch_generic_documentation", "fetch_generic_url_content", "search_generic_code"]', state.detail)
        self.assertIn('actual=["fetch_documentation", "fetch_generic_url_content", "search_generic_code"]', state.detail)
        self.assertEqual("HEALTHY", state.checks["mcp_connection"].status)
        self.assertEqual("BROKEN", state.checks["mcp_tool_names"].status)
        self.assertEqual("NOT_CHECKED", state.checks["mcp_call"].status)
        self.assertEqual([], client.calls)

    def test_gitmcp_connection_failure_identifies_the_list_stage(self):
        class DisconnectedClient(Client):
            def tools(self, name):
                raise TimeoutError("private transport detail")

        client = DisconnectedClient()
        state = verify_mcp(TOOL_MANIFEST["gitmcp"], client)
        self.assertEqual(Status.BROKEN, state.status)
        self.assertIn("connection or tools/list failed: TimeoutError", state.detail)
        self.assertNotIn("private transport detail", state.detail)
        self.assertEqual("HEALTHY", state.checks["mcp_config"].status)
        self.assertEqual("BROKEN", state.checks["mcp_connection"].status)
        self.assertEqual("NOT_CHECKED", state.checks["mcp_tool_names"].status)
        self.assertEqual([], client.calls)

    def test_gitmcp_requires_a_successful_read_only_call(self):
        for succeeds, status in ((True, Status.HEALTHY), (False, Status.BROKEN)):
            with self.subTest(succeeds=succeeds):
                client = Client(tools=self.gitmcp_tools, succeeds=succeeds)
                state = verify_mcp(TOOL_MANIFEST["gitmcp"], client)
                self.assertEqual(status, state.status)
                self.assertEqual(status.value, state.checks["mcp_call"].status)
                self.assertEqual([("gitmcp", "search_generic_code", {"owner": "pallets", "repo": "click", "query": "resolve_command"})], client.calls)
                if not succeeds:
                    self.assertIn("Read-only MCP validation failed: search_generic_code", state.detail)

    def test_empty_functional_result_fails_closed(self):
        class EmptyClient(Client):
            def call_read_only(self, name, tool, arguments=None): return False
        state = verify_mcp(TOOL_MANIFEST["github"], EmptyClient(tools=("search_repositories",)))
        self.assertEqual(Status.BROKEN, state.status)


if __name__ == "__main__": unittest.main()
