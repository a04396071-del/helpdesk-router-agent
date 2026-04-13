from app.agents import route_specialist
from app.tools import search_faq


def test_search_faq_returns_relevant_answer():
    answer = search_faq("I need to update my invoice address for billing")
    assert "Billing Settings" in answer or "invoice address" in answer.lower()


def test_billing_like_question_routes_sensibly():
    target = route_specialist("My credit card failed and I need invoice help")
    assert target == "billing"


def test_docs_like_question_routes_sensibly():
    target = route_specialist("Where are your webhook API docs and SDK examples?")
    assert target == "docs"
