"""IntentAnalyser.md is BAC's router — its taxonomy must be complete and deployable.

Each classification needs a section, a route, a slot in the priority order, and a
counterpart in the deployed solution (a child agent or a Copilot Studio topic).
"""

from __future__ import annotations

import re

import pytest

from tests import kb

# The 9 classes README.md and the deployed orchestrator instructions both promise.
INTENT_CLASSES = (
    "L1",
    "L2",
    "L3",
    "Mid-Flow",
    "Defend",
    "Ambiguous",
    "Out of Scope",
    "Session Reset",
    "Fallback",
)

# Where each class is handled once deployed: a child agent or a Copilot Studio topic.
CLASS_HANDLERS = {
    "L1": "Quick Answer Agent",
    "L2": "Compliance Map Agent",
    "L3": "BR Builder Agent",
    "Mid-Flow": "Compliance Map Agent",
    "Defend": "Compliance Map Agent",
}

CLASS_TOPICS = {
    "Out of Scope": "topic.OutofScope_KTG",
    "Session Reset": "topic.ResetConversation",
    "Fallback": "topic.Fallback",
    "Defend": "topic.DefendTrigger",
}


def intent_sections() -> dict[str, str]:
    """Split IntentAnalyser.md's CLASSIFICATION RULES into `class name -> body`."""
    text = kb.read_kb("IntentAnalyser.md")
    body = text.split("## CLASSIFICATION RULES", 1)[1].split("## PRIORITY ORDER", 1)[0]
    sections: dict[str, str] = {}
    current = None
    for line in body.splitlines():
        match = re.match(r"^###\s+(.*)$", line)
        if match:
            current = match.group(1).split("—")[0].strip()
            sections[current] = ""
        elif current:
            sections[current] += line + "\n"
    return sections


@pytest.mark.parametrize("intent", INTENT_CLASSES)
def test_every_intent_class_has_a_section(intent):
    assert intent in intent_sections(), (
        f"IntentAnalyser.md has no classification section for {intent!r}"
    )


@pytest.mark.parametrize("intent", INTENT_CLASSES)
def test_every_intent_section_states_a_route_or_action(intent):
    body = intent_sections()[intent]
    assert "**Route to:**" in body or "**Action:**" in body, (
        f"{intent} classification does not tell BAC where to route or what to do"
    )


@pytest.mark.parametrize("intent", INTENT_CLASSES)
def test_priority_order_covers_every_intent_class(intent):
    text = kb.read_kb("IntentAnalyser.md")
    priority = text.split("## PRIORITY ORDER", 1)[1].split("---", 1)[0]
    assert intent.lower() in priority.lower(), (
        f"{intent} is classified but has no place in the priority order — "
        "ambiguous precedence when several classes match"
    )


def test_priority_order_is_numbered_without_gaps():
    text = kb.read_kb("IntentAnalyser.md")
    priority = text.split("## PRIORITY ORDER", 1)[1].split("---", 1)[0]
    numbers = [int(match) for match in re.findall(r"^(\d+)\.\s", priority, re.MULTILINE)]
    assert numbers == list(range(1, len(numbers) + 1)), f"priority order misnumbered: {numbers}"


def test_no_unclassified_sections_leak_into_the_taxonomy():
    unexpected = sorted(set(intent_sections()) - set(INTENT_CLASSES))
    assert not unexpected, (
        f"IntentAnalyser.md classifies intents the rest of the KB does not know: {unexpected}"
    )


@pytest.mark.parametrize("intent,handler", sorted(CLASS_HANDLERS.items()))
def test_routed_agents_are_deployed(intent, handler):
    assert handler in intent_sections()[intent], (
        f"{intent} should route to {handler} per README.md's routing model"
    )
    deployed = "\n".join(kb.agent_component_texts().values())
    assert handler in deployed, f"{handler} is not described by any deployed agent component"


@pytest.mark.parametrize("intent,topic", sorted(CLASS_TOPICS.items()))
def test_non_agent_intents_have_a_deployed_topic(intent, topic):
    assert topic in kb.bot_component_names(), (
        f"{intent} is handled by {topic} but that topic is not in the solution export"
    )


def test_orchestrator_classifies_before_generating():
    instructions = kb.orchestrator_instructions()
    assert "IntentAnalyser.md" in instructions
    assert "Do not generate any output before classifying" in instructions


@pytest.mark.parametrize("stage", range(1, 6))
def test_orchestrator_documents_every_output_stage(stage):
    assert f"Stage {stage}" in kb.orchestrator_instructions(), (
        f"the deployed orchestrator never mentions Stage {stage} of the output chain"
    )


@pytest.mark.parametrize(
    "stage,keyword,format_file",
    [(4, "US", "UserStoriesFormat.md"), (5, "PRCA", "PRCAMemoFormat.md")],
)
def test_on_demand_stages_name_their_trigger_and_format(stage, keyword, format_file):
    instructions = kb.orchestrator_instructions()
    line = next(
        line for line in instructions.splitlines() if line.strip().startswith(f"Stage {stage}")
    )
    assert "ON-DEMAND" in line.upper(), f"Stage {stage} must stay on-demand"
    assert keyword in instructions
    assert format_file in instructions, f"Stage {stage} must be generated from {format_file}"


def test_guardrails_are_shared_by_orchestrator_and_child_agents():
    guardrails = kb.read_kb("IntentAnalyser.md").split("## GUARDRAILS FOR ALL CHILD AGENTS", 1)[1]
    for phrase in ("NEEDS VERIFICATION", "web search", "PNC data"):
        assert phrase in guardrails, f"IntentAnalyser guardrails omit {phrase!r}"
        assert phrase in kb.orchestrator_instructions(), (
            f"the deployed orchestrator drops the {phrase!r} guardrail"
        )
