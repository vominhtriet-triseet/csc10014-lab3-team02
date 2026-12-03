"""Regression tests for the Lab 7 student-facing workflows.

These tests check observable answers and citations rather than implementation details.
"""

from pathlib import Path

import pytest

from assistant_core.knowledge import Handbook, OfficeDirectory
from assistant_core.llm import StubLLM
from assistant_core.models import Intent, Message
from assistant_core.rag.answerer import RagAnswerer
from assistant_core.rag.chunker import load_folder
from assistant_core.rag.index import make_index
from assistant_core.responder import TemplateResponder
from assistant_core.service import AssistantService

DATA = Path(__file__).resolve().parents[1] / "data"


@pytest.fixture
def rag_service(settings):
    """Use the same local knowledge-base path as the Lab 6 service."""
    chunks = load_folder(DATA / "kb")
    index = make_index("bm25", chunks)
    offices = OfficeDirectory.from_csv(DATA / "offices.csv")
    handbook = Handbook.from_json(DATA / "handbook.json")
    return AssistantService(
        settings=settings,
        offices=offices,
        handbook=handbook,
        responder=TemplateResponder(),
        rag=RagAnswerer(index, StubLLM()),
    )


def test_thesis_question_with_118_credits_explains_120_credit_threshold(rag_service):
    response = rag_service.handle(
        Message(text="Can I register my thesis with 118 credits?")
    )

    assert response.intent is Intent.RULE
    assert "H26#5.3" in [source.id for source in response.sources]
    assert "120 accumulated credits" in response.answer
    assert "2.0" in response.answer


def test_lost_student_card_gives_replacement_office_and_fee(rag_service):
    response = rag_service.handle(Message(text="I lost my student card"))

    assert "S26#3" in [source.id for source in response.sources]
    assert "Student Affairs" in response.answer
    assert "I.102" in response.answer
    assert "50,000 VND" in response.answer
    assert "3 working days" in response.answer


def test_tuition_includes_two_retake_credits_in_total(service):
    response = service.handle(
        Message(text="Tuition for 18 credits and 2 retake")
    )

    assert response.intent is Intent.FEE
    assert response.answer == "Your tuition is 9,450,000 VND"
