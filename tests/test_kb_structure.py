"""Structural invariants every knowledge base file must satisfy.

BAC reads these Markdown files verbatim on every turn, so a malformed table or a
missing section silently degrades the bot's output instead of raising an error.
"""

from __future__ import annotations

import re

import pytest

from tests import kb


@pytest.mark.parametrize("name", kb.KB_FILES)
def test_kb_file_exists_and_is_not_empty(name):
    path = kb.kb_path(name)
    assert path.is_file(), f"{name} is listed in README.md but missing from the repo root"
    assert path.stat().st_size > 0


@pytest.mark.parametrize("name", kb.KB_FILES)
def test_single_top_level_heading_first(name):
    text = kb.read_kb(name)
    assert text.startswith("# "), f"{name} must open with a single H1 title"
    assert len(kb.headings(text, level=1)) == 1, f"{name} must have exactly one H1"


@pytest.mark.parametrize("name", kb.KB_FILES)
def test_no_unresolved_placeholders(name):
    text = kb.read_kb(name)
    for placeholder in ("TODO", "TBD", "FIXME", "Lorem ipsum", "XXX"):
        assert placeholder not in text, f"{name} still contains {placeholder!r}"


@pytest.mark.parametrize("name", kb.KB_FILES)
def test_tables_are_rectangular(name):
    text = kb.read_kb(name)
    tables = kb.parse_tables(text)
    for table in tables:
        for offset, row in enumerate(table.rows):
            assert len(row) == table.width, (
                f"{name} line {table.start_line + 2 + offset}: row has {len(row)} cells "
                f"but the header under '{table.heading}' declares {table.width}"
            )


@pytest.mark.parametrize("name", kb.KB_FILES)
def test_tables_have_no_empty_header_cells(name):
    for table in kb.parse_tables(kb.read_kb(name)):
        assert all(cell for cell in table.header), (
            f"{name}: table under '{table.heading}' has a blank header cell"
        )


@pytest.mark.parametrize("name", kb.BNM_CHEATSHEETS)
def test_bnm_cheatsheet_metadata_block(name):
    header = "\n".join(kb.read_kb(name).splitlines()[:10])
    for field in ("**Document:**", "**Issued by:**", "**Applies to:**"):
        assert field in header, f"{name} is missing the {field} metadata line"


@pytest.mark.parametrize("name", kb.BNM_CHEATSHEETS)
def test_bnm_cheatsheet_ends_with_verifiable_source(name):
    tail = kb.read_kb(name).rstrip().splitlines()[-1]
    assert tail.startswith("*Source:"), f"{name} must end with a *Source: ...* footer"
    assert "verify" in tail.lower() and re.search(r"\b[a-z]+\.gov\.my\b", tail), (
        f"{name} footer must tell the BA where to verify the clause"
    )


@pytest.mark.parametrize("name", kb.BNM_CHEATSHEETS)
def test_bnm_cheatsheet_has_citation_section(name):
    text = kb.read_kb(name)
    assert any("Key Citations" in heading for heading in kb.headings(text)), (
        f"{name} must expose a 'Key Citations' section — FR/NFR rows cite from it"
    )


@pytest.mark.parametrize("name", kb.RHB_CHEATSHEETS)
def test_rhb_cheatsheet_metadata_block(name):
    header = "\n".join(kb.read_kb(name).splitlines()[:10])
    for field in ("**Reference:**", "**Use:**", "**Trigger:**"):
        assert field in header, f"{name} is missing the {field} metadata line"


@pytest.mark.parametrize("name", kb.RHB_CHEATSHEETS)
def test_rhb_cheatsheet_names_its_internal_document(name):
    header = "\n".join(kb.read_kb(name).splitlines()[:10])
    assert re.search(r"R\d{2}_GL\d{3}", header), (
        f"{name} must cite its RHB internal document number (e.g. R07_GL298)"
    )


def test_prca_memo_format_covers_all_eleven_sections():
    text = kb.read_kb("PRCAMemoFormat.md")
    numbered = [
        int(match.group(1))
        for match in (re.match(r"^### (\d+)\.\s", line) for line in text.splitlines())
        if match
    ]
    assert numbered == list(range(1, 12)), (
        f"PRCAMemoFormat.md must define FGRIS 004/2017_v3 sections 1-11 in order, found {numbered}"
    )


def test_prca_memo_format_splits_auto_filled_and_manual_sections():
    text = kb.read_kb("PRCAMemoFormat.md")
    auto, manual = text.split("### What BA must complete manually")[0], text
    assert "### What BAC fills automatically" in auto
    assert "### What BA must complete manually" in manual


def test_user_stories_format_requires_given_when_then():
    text = kb.read_kb("UserStoriesFormat.md")
    for token in ("GIVEN", "WHEN", "THEN", "Traceability Matrix"):
        assert token.lower() in text.lower(), f"UserStoriesFormat.md must specify {token}"


def test_brd_output_formats_defines_fr_nfr_and_overview():
    headings = kb.headings(kb.read_kb("BRDOutputFormats.md"), level=2)
    for expected in ("FR — Functional Requirements", "NFR — Non-Functional Requirements"):
        assert expected in headings, f"BRDOutputFormats.md must document '{expected}'"
    assert any(heading.startswith("OV") for heading in headings)
