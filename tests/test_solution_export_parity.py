"""The repo copies must stay byte-identical to what is deployed in Copilot Studio.

README.md states the root Markdown files are copies of the live versions inside the
solution export. These tests turn that promise into an assertion so an edit to one
side without the other is caught.
"""

from __future__ import annotations

import zipfile

import pytest

from tests import kb


def test_solution_export_is_a_valid_solution():
    assert kb.SOLUTION_ZIP.is_file(), "the Copilot Studio solution export is missing"
    assert zipfile.is_zipfile(kb.SOLUTION_ZIP)
    names = kb.solution_namelist()
    for required in ("solution.xml", "customizations.xml"):
        assert required in names, f"{required} missing — not a Dataverse solution export"


@pytest.mark.parametrize("name", kb.KB_FILES)
def test_repo_copy_matches_deployed_copy(name):
    copies = kb.solution_kb_copies(name)
    assert copies, f"{name} is not uploaded to the deployed bot's knowledge base"
    expected = kb.kb_path(name).read_bytes()
    stale = [path for path in copies if kb.read_solution_member(path) != expected]
    assert not stale, (
        f"{name} in the repo root differs from the deployed copy in {stale} — "
        "update both or the bot reads different content than this repo shows"
    )


@pytest.mark.parametrize("name", kb.KB_FILES)
def test_deployed_copies_of_a_file_are_identical(name):
    """A knowledge file uploaded more than once must not drift between copies."""
    copies = kb.solution_kb_copies(name)
    contents = {kb.read_solution_member(path) for path in copies}
    assert len(contents) == 1, f"{name} has {len(contents)} differing copies inside the export"


def test_export_contains_no_undocumented_knowledge_markdown():
    deployed = {
        name.rsplit("/", 1)[1]
        for name in kb.solution_namelist()
        if "/filedata/" in name and name.endswith(".md")
    }
    undocumented = sorted(deployed - set(kb.KB_FILES))
    assert not undocumented, (
        f"the bot reads knowledge files that are not mirrored in this repo: {undocumented}"
    )


def test_expected_bot_components_are_present():
    components = kb.bot_component_names()
    for required in (
        "gpt.default",
        "topic.ConversationStart",
        "topic.Fallback",
        "topic.OnError",
        "topic.Escalate",
    ):
        assert required in components, f"solution export is missing {required}"
