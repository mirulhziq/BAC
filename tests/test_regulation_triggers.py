"""RegulationTriggerRules.md drives Stage 1, so its tables must stay self-consistent.

Every regulation BAC claims to cover needs a trigger row, a cheatsheet, a Q&A section,
and dates that agree with the cheatsheet it is derived from.
"""

from __future__ import annotations

import pytest

from tests import kb

# Regulation as named in the trigger table -> cheatsheet that backs it.
REGULATION_CHEATSHEETS = {
    "BNM RMiT Policy": "CheatsheetRMiT.md",
    "PDPA 2010 + Amendment 2024": "CheatsheetPDPA.md",
    "Cyber Security Act 2024": "CheatsheetCSA.md",
    "BNM eKYC Policy": "CheatsheeteKYC.md",
    "BNM AML/CFT/CPF Policy": "CheatsheetAMLCFT.md",
    "BNM Open Finance Framework": "CheatsheetOpenFinance.md",
    "FSA 2013": "CheatsheetFSA.md",
}

# Q&A section heading in ComplianceQAGuide.md per regulation.
QA_SECTION_KEYWORDS = {
    "BNM RMiT Policy": "RMiT",
    "PDPA 2010 + Amendment 2024": "PDPA",
    "Cyber Security Act 2024": "Cyber Security Act",
    "BNM eKYC Policy": "eKYC",
    "BNM AML/CFT/CPF Policy": "AML/CFT",
    "BNM Open Finance Framework": "Open Finance",
    "FSA 2013": "FSA 2013",
}

# Cheatsheets whose effective date is a single fixed date (PDPA is phased,
# Open Finance is explicitly "verify at BNM", so neither is comparable).
FIXED_DATE_REGULATIONS = (
    "BNM RMiT Policy",
    "Cyber Security Act 2024",
    "BNM eKYC Policy",
    "BNM AML/CFT/CPF Policy",
    "FSA 2013",
)

ALWAYS_ON = ("RMiT", "RHB Internal Standards")


def trigger_table() -> kb.MarkdownTable:
    tables = kb.parse_tables(kb.read_kb("RegulationTriggerRules.md"))
    return next(table for table in tables if table.header[0] == "Regulation")


def table_by_heading(name: str, heading: str) -> kb.MarkdownTable:
    tables = kb.parse_tables(kb.read_kb(name))
    return next(table for table in tables if table.heading == heading)


def test_trigger_table_lists_every_covered_regulation():
    listed = set(trigger_table().column("Regulation"))
    expected = set(REGULATION_CHEATSHEETS) | {"RHB Internal Standards"}
    assert listed == expected, (
        f"trigger table drift: missing={sorted(expected - listed)} "
        f"unexpected={sorted(listed - expected)}"
    )


def test_every_trigger_row_is_complete():
    table = trigger_table()
    for row in table.rows:
        assert all(cell for cell in row), f"incomplete trigger row: {row}"


@pytest.mark.parametrize("regulation,cheatsheet", sorted(REGULATION_CHEATSHEETS.items()))
def test_every_regulation_has_a_cheatsheet(regulation, cheatsheet):
    assert cheatsheet in kb.KB_FILES
    assert kb.kb_path(cheatsheet).is_file(), (
        f"{regulation} can be triggered but {cheatsheet} is not in the knowledge base"
    )


@pytest.mark.parametrize("regulation,keyword", sorted(QA_SECTION_KEYWORDS.items()))
def test_every_regulation_has_quick_answer_coverage(regulation, keyword):
    headings = kb.headings(kb.read_kb("ComplianceQAGuide.md"), level=2)
    assert any(keyword in heading for heading in headings), (
        f"ComplianceQAGuide.md has no L1 Q&A section for {regulation}"
    )


@pytest.mark.parametrize("regulation", FIXED_DATE_REGULATIONS)
def test_trigger_dates_match_the_cheatsheet(regulation):
    table = trigger_table()
    trigger_date = kb.normalise_date(
        table.rows[table.column("Regulation").index(regulation)][table.header.index("Doc Date")]
    )
    cheatsheet = kb.read_kb(REGULATION_CHEATSHEETS[regulation])
    effective_line = next(
        line for line in cheatsheet.splitlines() if line.startswith("**Effective Date:**")
    )
    assert trigger_date == kb.normalise_date(effective_line), (
        f"{regulation}: RegulationTriggerRules.md and "
        f"{REGULATION_CHEATSHEETS[regulation]} disagree on the effective date"
    )


def test_risk_profile_scoring_covers_all_three_bands():
    table = table_by_heading("RegulationTriggerRules.md", "Risk Profile Scoring")
    assert set(table.column("Profile")) == {"HIGH", "MEDIUM", "LOW"}


def test_always_on_regulations_appear_in_every_project_type():
    table = table_by_heading("RegulationTriggerRules.md", "Common Project Types — Quick Reference")
    assert table.rows, "the quick reference table is empty"
    for row in table.rows:
        triggered = row[table.header.index("BNM Regulations Triggered")]
        for regulation in ALWAYS_ON:
            assert regulation in triggered, (
                f"'{row[0]}' omits {regulation}, which triggers for all projects without exception"
            )


def test_project_type_rows_only_use_known_regulation_names():
    table = table_by_heading("RegulationTriggerRules.md", "Common Project Types — Quick Reference")
    known = {
        "RMiT",
        "PDPA",
        "CSA",
        "eKYC",
        "AML/CFT",
        "Open Finance Framework",
        "FSA",
        "RHB Internal Standards",
    }
    for row in table.rows:
        for item in row[table.header.index("BNM Regulations Triggered")].split(","):
            name = item.split("(")[0].strip()
            assert name in known, f"'{row[0]}' triggers unknown regulation {name!r}"


@pytest.mark.xfail(
    strict=True,
    reason="the routing rows still spell the RHB cheatsheets with an underscore "
    "(CheatsheetRHB_AMLCFT.md) — see tests/test_cross_references.py",
)
def test_rhb_internal_routing_is_documented_for_amlcft_and_techcyber():
    table = table_by_heading("RegulationTriggerRules.md", "RHB INTERNAL DOCUMENT ROUTING")
    documents = " ".join(table.column("RHB Internal Document"))
    for cheatsheet in ("CheatsheetRHBAMLCFT.md", "CheatsheetRHBTechCyber.md"):
        assert cheatsheet in documents, f"{cheatsheet} has no internal routing row"


def test_process_flow_requires_compliance_checkpoints():
    text = kb.read_kb("ProcessFlowFormat.md")
    assert "compliance checkpoint" in text.lower(), (
        "ProcessFlowFormat.md must keep the compliance-checkpoint coverage rule"
    )
