"""Every knowledge file BAC is told to read must actually exist under that name.

BAC resolves these references by filename against its uploaded knowledge base, so a
name that is off by one character makes the bot silently skip the routing target.
"""

from __future__ import annotations

import pytest

from tests import kb

KB_FILE_SET = set(kb.KB_FILES)

# Known defect: these two files route BAC to `CheatsheetRHB_AMLCFT.md`,
# `CheatsheetRHB_TechCyber.md` and `CheatsheetRHB_PRCA.md`, but the deployed knowledge
# files carry no underscore (`CheatsheetRHBAMLCFT.md`, ...). Correcting it requires
# editing the repo copies and re-exporting the Copilot Studio solution together, so the
# defect is recorded as a strict xfail and turns red once the names are fixed.
UNDERSCORED_RHB_REFERENCES = ("RegulationTriggerRules.md", "PRCAMemoFormat.md")

RHB_NAMING_DEFECT = pytest.mark.xfail(
    strict=True,
    reason="RHB cheatsheet references are spelled with an underscore that no KB file uses",
)


@pytest.mark.parametrize(
    "name",
    [
        pytest.param(
            name,
            marks=[RHB_NAMING_DEFECT] if name in UNDERSCORED_RHB_REFERENCES else [],
        )
        for name in kb.KB_FILES
    ],
)
def test_referenced_kb_files_exist(name):
    referenced = kb.markdown_file_references(kb.read_kb(name))
    missing = sorted(ref for ref in referenced if ref not in KB_FILE_SET)
    assert not missing, f"{name} points BAC at knowledge files that do not exist: {missing}"


@pytest.mark.parametrize("name", kb.KB_FILES)
def test_kb_files_do_not_reference_themselves(name):
    assert name not in kb.markdown_file_references(kb.read_kb(name)), (
        f"{name} refers to itself, which loops BAC's knowledge base routing"
    )


def test_readme_links_resolve():
    readme = kb.REPO_ROOT / "README.md"
    broken = []
    for target in kb.markdown_link_targets(readme.read_text(encoding="utf-8")):
        if target.startswith(("http://", "https://", "#")):
            continue
        if not (readme.parent / target).resolve().exists():
            broken.append(target)
    assert not broken, f"README.md has broken relative links: {broken}"


def test_readme_documents_every_kb_file():
    readme = (kb.REPO_ROOT / "README.md").read_text(encoding="utf-8")
    linked = {
        target
        for target in kb.markdown_link_targets(readme)
        if target.endswith(".md") and "/" not in target
    }
    assert linked == KB_FILE_SET, (
        "README.md must link every knowledge file exactly once; "
        f"undocumented={sorted(KB_FILE_SET - linked)} unknown={sorted(linked - KB_FILE_SET)}"
    )


def test_orchestrator_only_routes_to_existing_kb_files():
    referenced = kb.markdown_file_references(kb.orchestrator_instructions())
    missing = sorted(ref for ref in referenced if ref not in KB_FILE_SET)
    assert not missing, (
        f"The deployed orchestrator instructions route to missing knowledge files: {missing}"
    )


@pytest.mark.parametrize("component", sorted(kb.agent_component_texts()))
def test_child_agents_only_route_to_existing_kb_files(component):
    referenced = kb.markdown_file_references(kb.agent_component_texts()[component])
    missing = sorted(ref for ref in referenced if ref not in KB_FILE_SET)
    assert not missing, f"Agent {component} routes to missing knowledge files: {missing}"


def test_dual_source_pairs_reference_each_other():
    """The RHB/BNM pairs are only usable if each half points at its counterpart."""
    pairs = [
        ("CheatsheetRHBAMLCFT.md", "CheatsheetAMLCFT.md"),
        ("CheatsheetRHBTechCyber.md", "CheatsheetRMiT.md"),
    ]
    for rhb, bnm in pairs:
        assert bnm in kb.markdown_file_references(kb.read_kb(rhb)), (
            f"{rhb} must tell BAC to consult {bnm} alongside it"
        )
