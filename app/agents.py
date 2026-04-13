"""Agent definitions and routing logic."""

from __future__ import annotations

import os
from typing import Literal

from .tools import search_faq

try:
    from agents import Agent, Runner, function_tool
except Exception:  # pragma: no cover - fallback for environments without SDK
    Agent = None
    Runner = None

    def function_tool(func):
        return func


@function_tool
def faq_lookup(question: str) -> str:
    """Search local FAQ data for a relevant answer."""
    return search_faq(question)


def route_specialist(question: str) -> Literal["billing", "docs"]:
    text = question.lower()
    billing_terms = {
        "invoice",
        "billing",
        "payment",
        "card",
        "refund",
        "charged",
        "subscription",
        "plan",
    }
    docs_terms = {
        "api",
        "docs",
        "documentation",
        "guide",
        "sdk",
        "example",
        "integration",
        "webhook",
    }

    billing_score = sum(1 for t in billing_terms if t in text)
    docs_score = sum(1 for t in docs_terms if t in text)

    if billing_score >= docs_score:
        return "billing"
    return "docs"


def build_agents():
    if Agent is None:
        return None, None, None

    docs_agent = Agent(
        name="DocsAgent",
        instructions=(
            "You are a documentation support specialist. Keep answers short, clear, "
            "and practical. Prefer actionable setup and usage steps."
        ),
        tools=[faq_lookup],
    )

    billing_agent = Agent(
        name="BillingAgent",
        instructions=(
            "You are a billing support specialist. Be concise, policy-aware, and "
            "offer the next best billing action in plain language."
        ),
        tools=[faq_lookup],
    )

    triage_agent = Agent(
        name="TriageAgent",
        instructions=(
            "You are a triage agent. Decide whether a request is primarily about "
            "billing or docs and hand off to BillingAgent or DocsAgent."
        ),
        handoffs=[billing_agent, docs_agent],
        tools=[faq_lookup],
    )

    return triage_agent, billing_agent, docs_agent


def _fallback_response(question: str) -> str:
    target = route_specialist(question)
    answer = search_faq(question)
    agent_name = "BillingAgent" if target == "billing" else "DocsAgent"
    return f"[{agent_name}] {answer}"


async def handle_question(question: str) -> str:
    """Handle an incoming question using SDK when available, else local fallback."""
    api_key = os.getenv("OPENAI_API_KEY")

    triage_agent, _, _ = build_agents()
    if not api_key or Runner is None or triage_agent is None:
        return _fallback_response(question)

    result = await Runner.run(triage_agent, question)
    return str(result.final_output)
