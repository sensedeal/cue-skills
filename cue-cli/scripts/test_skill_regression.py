#!/usr/bin/env python3
"""Guard the unified Cue CLI Skill's result contract."""

import re
import unittest
from pathlib import Path


SKILL = Path(__file__).resolve().parents[1] / "SKILL.md"


class TestRouting(unittest.TestCase):
    def test_workbuddy_prefers_cli_for_new_tasks_only(self):
        guide = SKILL.read_text(encoding="utf-8").split("### Unified Cue MCP")[0]
        for marker in ("new work in WorkBuddy", "prefer Cue CLI 2.x", "built-in Bridge",
                       "Never pass a local path to remote MCP", "original account, tenant, channel and task",
                       "without requiring CLI installation", "never switch connections to retry"):
            self.assertIn(marker, guide)

    def test_route_and_confirmation_boundaries(self):
        instructions = SKILL.read_text(encoding="utf-8").split("## Choose the command")[1].split("## ")[0]
        for marker in ("数据快查", "深度调研", "内容解析", "resolved_kind", "auto_route_disabled",
                       "cue --help", "run immediately by default", "check spending authorization",
                       "Never submit both modes", "--buddy", "buddy_name", "exact name"):
            self.assertIn(marker, instructions)

    def test_clarification_is_optional(self):
        instructions = SKILL.read_text(encoding="utf-8").split("## Optional clarification")[1].split("## ")[0]
        for marker in ("--clarify", "clarify: true", "confirmation.form", "proceed_best_effort",
                       "cue_ask", "do not accept clarification options", "does not grant spending permission", "Never resubmit the question"):
            self.assertIn(marker, instructions)


class TestInstallation(unittest.TestCase):
    def test_updates_require_approval(self):
        guide = SKILL.read_text(encoding="utf-8").split("## Choose the command")[0]
        for marker in ("cue update --json", "checked", "update_available", "user approves the specific version",
                       "Never upgrade silently", "Never replace a host-managed connector"):
            self.assertIn(marker, guide)

    def test_install_uses_published_version_without_waiting_for_hub(self):
        guide = SKILL.read_text(encoding="utf-8").split("## Choose the command")[0]
        self.assertIn("`npm install -g @cueai/cue-cli@2`", guide)
        self.assertIn("`npm install -g @cueai/cue-cli@latest`", guide)
        self.assertNotIn("npm install -g @cueai/cue-cli@2.0.0", guide)
        self.assertIn("cue --version", guide)
        self.assertNotIn("cuecue.cn/hub", guide)
        self.assertNotIn("official release is still 1.x", guide)


class TestDeviceAuthorization(unittest.TestCase):
    def setUp(self):
        instructions = SKILL.read_text(encoding="utf-8")
        self.section = instructions.partition("## Continue after device authorization\n")[2]
        self.section = self.section.partition("\n## ")[0]

    def test_reader_denial_preserves_account_and_task(self):
        for marker in (
            "`device_credentials_required`", "`invalid_credentials`",
            "`CUE_API_KEY`", "same Cue account", "existing task ID",
            "Never print", "do not resubmit",
        ):
            with self.subTest(marker=marker):
                self.assertIn(marker, self.section)

    def test_key_validation_is_distinct_from_device_authorization(self):
        for marker in (
            "`status: valid`", "device authorization", "Reader",
            "Key metadata", "`cue login keys --json`", "ordinary API Key",
        ):
            with self.subTest(marker=marker):
                self.assertIn(marker, self.section)

    def test_reader_reuses_ordinary_key_without_device_login(self):
        for marker in (
            "ordinary API Key", "Reader URLs and approved local files",
            "without device authorization", "original task and its billing",
            "older Reader", "`local_bridge_key_unsupported`", "upgrading the CLI",
            "do not resubmit", "Key metadata still requires",
        ):
            with self.subTest(marker=marker):
                self.assertIn(marker, self.section)
        self.assertNotIn("device authorization for Reader", self.section)

    def test_reader_uses_the_requested_detail_without_retrying_a_rejected_upload(self):
        guide = SKILL.read_text(encoding="utf-8").partition("## Handle a source file\n")[2]
        guide = guide.partition("\n## ")[0]
        for marker in (
            "public HTTPS", "Markdown", "--detail grounded --json", "--detail layout --json",
            "`invalid_local_file`", "`local_bridge_media_unsupported`", "do not rename",
        ):
            with self.subTest(marker=marker):
                self.assertIn(marker, guide)

    def test_reader_delivers_the_original_body_once(self):
        instructions = SKILL.read_text(encoding="utf-8")
        for marker in (
            "one source per submission", "foreground", "local_detail_unavailable",
            "local_bridge_failed", "cleanup_pending", "result.text", "HTML tables",
            "preview", "do not parse again", "omni.result_bundle.v1", "content.text", "grounding.value",
        ):
            with self.subTest(marker=marker):
                self.assertIn(marker, instructions)

    def test_search_evidence_and_live_research_choices(self):
        instructions = SKILL.read_text(encoding="utf-8")
        for marker in (
            "reporting period", "service error", "current choices", "template ID",
            "create or edit a template", "do not switch to Research",
        ):
            with self.subTest(marker=marker):
                self.assertIn(marker, instructions)

    def test_file_permission_is_separate_and_cannot_be_bypassed(self):
        section = SKILL.read_text(encoding="utf-8").partition("## Handle a source file\n")[2]
        section = section.partition("\n## ")[0]
        for marker in (
            "explicitly selects", "without another confirmation", "outside the workspace",
            "host", "do not retry", "change directories", "copy the file",
            "files discovered by the agent", "selected file only",
            "naming its path or attaching it", "does not authorize searching its directory",
        ):
            with self.subTest(marker=marker):
                self.assertIn(marker, section)
        self.assertNotIn("before the first upload", section)
        self.assertNotIn("`needs_file_access`", section)


class TestResultContract(unittest.TestCase):
    def setUp(self):
        instructions = SKILL.read_text(encoding="utf-8")
        self.delivery = instructions.partition("## Deliver a completed result\n")[2]
        self.delivery = self.delivery.partition("\n## ")[0]
        self.recovery = instructions.partition("## Follow the original task\n")[2]
        self.recovery = self.recovery.partition("\n## ")[0]

    def test_search_and_research_have_distinct_result_types(self):
        rows = re.findall(
            r"^\| `(search|research)` \| `(answer|report)` \|",
            self.delivery,
            re.M,
        )
        self.assertCountEqual(rows, [("search", "answer"), ("research", "report")])

    def test_legacy_fallback_requires_an_absent_type_and_matching_payload(self):
        fallback = next(
            (line for line in self.delivery.splitlines() if "is absent" in line),
            "",
        )
        self.assertIn("`result.type`", fallback)
        self.assertIn("`kind`", fallback)
        self.assertIn("payload", fallback)
        self.assertIn("`null`", self.delivery)

    def test_delivery_uses_task_status_and_preserves_partial_evidence(self):
        self.assertIn("`status: completed`", self.delivery)
        for field in ("`data`", "`sources`", "`missing`", "`result.report`"):
            with self.subTest(field=field):
                self.assertIn(field, self.delivery)

    def test_structured_results_preserve_mode_and_evidence(self):
        for marker in (
            "`result.document`", "`quick_answer`", "`deep_research`",
            "`PARTIAL_COMPLETED`", "`gaps`", "`materials.groups`",
            "`citations`", "`cell_citations`", "`[]`", "`null`", "`0`",
            "do not inherit", "same document", "across runs",
        ):
            with self.subTest(marker=marker):
                self.assertIn(marker, self.delivery)

    def test_unknown_delivery_is_not_permission_to_resubmit(self):
        for rule in (
            "same host, configuration directory, endpoint, credential and input",
            "original pending submission is still available",
            "If the agent lost the CLI output",
            "do not automatically submit again",
            "may consume additional credits",
        ):
            self.assertIn(rule, self.recovery)
        self.assertNotIn("CLI has no task ID, repeat", self.recovery)

    def test_invalid_result_keeps_read_only_task_recovery(self):
        self.assertIn("`invalid_response`", self.delivery)
        self.assertIn("`--task <ID> --json`", self.delivery)

    def test_unavailable_reader_result_preserves_the_charge_and_uses_original_task(self):
        guidance = next(
            (line for line in self.recovery.splitlines() if "`reader_result_unavailable`" in line),
            "",
        )
        self.assertTrue(guidance, "Reader result unavailability needs dedicated recovery guidance")
        for field in ("`credits_charged`", "`cue credit usage --task <ID>`", "`retryable: false`"):
            with self.subTest(field=field):
                self.assertIn(field, guidance)


class TestRecurringRequests(unittest.TestCase):
    def test_respects_ownership_and_does_not_trigger_paid_work(self):
        guide = SKILL.read_text(encoding="utf-8")
        for marker in ("Cue website", "external agent", "original system", "Never turn a request",
                       "spending permission for recurring work", "original task"):
            self.assertIn(marker, guide)
        for retired in ("confirm_schedule", "select_schedule", "research/schedules", "research/batches", "sentinel-link"):
            self.assertNotIn(retired, guide)


class TestUnifiedChannels(unittest.TestCase):
    def test_one_connection_and_no_implicit_charge(self):
        instructions = SKILL.read_text(encoding="utf-8").split("## Check the host")[0]
        for marker in ("tools/list", "cue_ask", "cue_search", "cue_research", "cue_reader",
                       "cue_task", "task_id", "after_task_id", "read-only",
                       "Check spending authorization", "Never submit the same work through two paths",
                       "Never send a local path", "clarify: true", "buddy_name"):
            self.assertIn(marker, instructions)
        self.assertNotIn("mcp-catalog", instructions)
        self.assertNotIn('action: "prepare"', instructions)

    def test_mcp_resume_keeps_one_operation(self):
        section = SKILL.read_text(encoding="utf-8").split("### Unified Cue MCP")[1].split("## Check")[0]
        for marker in ("structuredContent", "isError", "submission_unconfirmed", "replayed: true",
                       "original timestamp", "terminal result", "Never substitute a REST task ID",
                       "current session actually loaded", "cue_credit", "across sessions", "Never combine it with a stable operation key",
                       "Save the returned `id`", "Reject a mismatched response ID"):
            self.assertIn(marker, section)

    def test_connection_check_and_unsettled_costs(self):
        guide = SKILL.read_text(encoding="utf-8")
        for marker in ("enabled and trusted", "native tool discovery", "credits_charged_so_far",
                       "never a final charge", "saved copy"):
            self.assertIn(marker, guide)

    def test_reader_has_a_distinct_delivery_contract(self):
        guide = SKILL.read_text(encoding="utf-8").split("## Deliver a completed result")[1]
        row = next(line for line in guide.splitlines() if line.startswith("| `reader`"))
        self.assertIn("`media_type`", row)
        self.assertIn("`detail`", row)
        self.assertIn("`result.artifact.url`", guide)
        self.assertIn("`result.availability`", guide)

    def test_api_examples_are_one_shot(self):
        import json
        guide = (SKILL.parent / "references/api.md").read_text(encoding="utf-8")
        bodies = [json.loads(raw) for raw in re.findall(r"`(\{.*?\})`", guide) if raw.startswith('{"')]
        self.assertEqual([b.get("kind") for b in bodies], [None, "search", "research", "reader"])
        for body in bodies[:3]:
            self.assertEqual(set(body["input"]), {"query"})
        self.assertTrue(bodies[3]["input"]["source"]["url"].startswith("https://"))
        for marker in ("Idempotency-Key", "GET /tasks/{id}", "GET /tasks/{id}/billing", "GET /credits/balance"):
            self.assertIn(marker, guide)
        for retired in ("schedules", "/batches", "sentinel-link", "/chat/stream"):
            self.assertNotIn(retired, guide)

    def test_automatic_followup_uses_the_resolved_command(self):
        guide = SKILL.read_text(encoding="utf-8").split("## Follow the original task")[1]
        for kind in ("search", "research"):
            self.assertIn(f"cue {kind} --task <ID> --json", guide)
        self.assertIn("resolved_kind", guide)


if __name__ == "__main__":
    unittest.main()
