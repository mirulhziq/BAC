"""Helpers for reading the BAC knowledge base and the Copilot Studio solution export."""

from __future__ import annotations

import re
import zipfile
from dataclasses import dataclass
from functools import cache, lru_cache
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

SOLUTION_ZIP = REPO_ROOT / "RHBBusinessAnalystCoPilotBAC_1_0_0_1.zip"

AGENT_LOGIC_FILES = (
    "IntentAnalyser.md",
    "RegulationTriggerRules.md",
    "BRDOutputFormats.md",
    "ProcessFlowFormat.md",
    "ComplianceQAGuide.md",
)

OUTPUT_FORMAT_FILES = (
    "UserStoriesFormat.md",
    "PRCAMemoFormat.md",
    "PDFUploadGuide.md",
)

BNM_CHEATSHEETS = (
    "CheatsheetRMiT.md",
    "CheatsheetPDPA.md",
    "CheatsheetCSA.md",
    "CheatsheeteKYC.md",
    "CheatsheetAMLCFT.md",
    "CheatsheetOpenFinance.md",
    "CheatsheetFSA.md",
)

RHB_CHEATSHEETS = (
    "CheatsheetRHBAMLCFT.md",
    "CheatsheetRHBTechCyber.md",
    "CheatsheetRHBPRCA.md",
)

CHEATSHEETS = BNM_CHEATSHEETS + RHB_CHEATSHEETS

# The 18 files the deployed bot reads on every turn, per README.md.
KB_FILES = AGENT_LOGIC_FILES + OUTPUT_FORMAT_FILES + CHEATSHEETS


def kb_path(name: str) -> Path:
    return REPO_ROOT / name


@cache
def read_kb(name: str) -> str:
    return kb_path(name).read_text(encoding="utf-8")


@dataclass(frozen=True)
class MarkdownTable:
    """A pipe table parsed out of a Markdown document."""

    heading: str
    header: tuple[str, ...]
    rows: tuple[tuple[str, ...], ...]
    start_line: int

    @property
    def width(self) -> int:
        return len(self.header)

    def column(self, name: str) -> list[str]:
        return [row[self.header.index(name)] for row in self.rows]


_SEPARATOR_RE = re.compile(r"^\|[\s:|-]+\|$")


def _split_row(line: str) -> tuple[str, ...]:
    return tuple(cell.strip() for cell in line.strip().strip("|").split("|"))


def parse_tables(text: str) -> list[MarkdownTable]:
    """Parse every pipe table, tagging each with the nearest preceding heading."""
    tables: list[MarkdownTable] = []
    lines = text.splitlines()
    heading = ""
    index = 0
    while index < len(lines):
        line = lines[index]
        if line.startswith("#"):
            heading = line.lstrip("#").strip()
        is_table_start = (
            line.strip().startswith("|")
            and index + 1 < len(lines)
            and _SEPARATOR_RE.match(lines[index + 1].strip())
        )
        if not is_table_start:
            index += 1
            continue
        header = _split_row(line)
        rows: list[tuple[str, ...]] = []
        cursor = index + 2
        while cursor < len(lines) and lines[cursor].strip().startswith("|"):
            rows.append(_split_row(lines[cursor]))
            cursor += 1
        tables.append(
            MarkdownTable(
                heading=heading,
                header=header,
                rows=tuple(rows),
                start_line=index + 1,
            )
        )
        index = cursor
    return tables


def headings(text: str, level: int | None = None) -> list[str]:
    found = []
    for line in text.splitlines():
        match = re.match(r"^(#{1,6})\s+(.*)$", line)
        if match and (level is None or len(match.group(1)) == level):
            found.append(match.group(2).strip())
    return found


def markdown_file_references(text: str) -> set[str]:
    """Every `Something.md` mentioned in prose, links, or backticks."""
    return set(re.findall(r"[A-Za-z0-9][A-Za-z0-9_.-]*\.md", text))


def markdown_link_targets(text: str) -> list[str]:
    return [target for _, target in re.findall(r"\[([^\]]+)\]\(([^)]+)\)", text)]


@lru_cache(maxsize=1)
def solution_namelist() -> tuple[str, ...]:
    with zipfile.ZipFile(SOLUTION_ZIP) as archive:
        return tuple(archive.namelist())


@cache
def read_solution_member(name: str) -> bytes:
    with zipfile.ZipFile(SOLUTION_ZIP) as archive:
        return archive.read(name)


def solution_kb_copies(filename: str) -> list[str]:
    """Paths inside the export holding the deployed copy of a knowledge file."""
    suffix = f"/filedata/{filename}"
    return [name for name in solution_namelist() if name.endswith(suffix)]


def bot_component_names() -> set[str]:
    """Component names such as `topic.Fallback` or `agent.Agent1`."""
    prefix = "botcomponents/"
    names = set()
    for name in solution_namelist():
        if not name.startswith(prefix):
            continue
        component = name[len(prefix) :].split("/", 1)[0]
        names.add(component.split(".", 1)[1] if "." in component else component)
    return names


@lru_cache(maxsize=1)
def orchestrator_instructions() -> str:
    """The top-level BAC agent (`gpt.default`) instructions text."""
    data = read_solution_member(
        "botcomponents/cr5fc_malaysiaBankingComplianceHub.gpt.default/data"
    ).decode("utf-8")
    return data


@lru_cache(maxsize=1)
def agent_component_texts() -> dict[str, str]:
    texts = {}
    for name in solution_namelist():
        if ".agent." in name and name.endswith("/data"):
            component = name.split("botcomponents/", 1)[1].split("/", 1)[0]
            texts[component.split(".", 1)[1]] = read_solution_member(name).decode("utf-8")
    return texts


MONTHS = {
    "jan": "January",
    "feb": "February",
    "mar": "March",
    "apr": "April",
    "may": "May",
    "jun": "June",
    "jul": "July",
    "aug": "August",
    "sep": "September",
    "oct": "October",
    "nov": "November",
    "dec": "December",
}

_DATE_RE = re.compile(r"(\d{1,2})\s+([A-Za-z]{3,9})\.?\s+(\d{4})")


def normalise_date(text: str) -> str | None:
    """`28 Nov 2025` and `28 November 2025` both normalise to `2025-11-28`."""
    match = _DATE_RE.search(text)
    if not match:
        return None
    day, month, year = match.groups()
    full_month = MONTHS.get(month[:3].lower())
    if full_month is None:
        return None
    return f"{year}-{list(MONTHS).index(month[:3].lower()) + 1:02d}-{int(day):02d}"
