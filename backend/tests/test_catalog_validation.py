import pytest
from pydantic import ValidationError

from app.schemas.catalog import (
    TopicCreate,
    TopicUpdate,
    ResourceCreate,
    ResourceUpdate,
    QuestionCreate,
    QuestionUpdate,
)


TOPIC_ID = "00000000-0000-0000-0000-000000000001"


def test_topic_create_rejects_blank_fields():
    with pytest.raises(ValidationError):
        TopicCreate(
            name="   ",
            slug="test-topic",
            description="          ",
        )


def test_topic_create_strips_whitespace():
    topic = TopicCreate(
        name="  Python Basics  ",
        slug="python-basics",
        description="  Learn Python basics  ",
    )

    assert topic.name == "Python Basics"
    assert topic.description == "Learn Python basics"


def test_topic_update_rejects_blank_fields():
    with pytest.raises(ValidationError):
        TopicUpdate(
            name="   ",
            description="          ",
        )


def test_resource_create_rejects_blank_fields():
    with pytest.raises(ValidationError):
        ResourceCreate(
            topic_id=TOPIC_ID,
            title="     ",
            description="            ",
            external_url="https://example.com",
            content_type="ARTICLE",
            difficulty="BEGINNER",
        )


def test_resource_update_rejects_blank_fields():
    with pytest.raises(ValidationError):
        ResourceUpdate(
            title="     ",
            description="            ",
        )


def test_question_create_rejects_blank_options():
    with pytest.raises(ValidationError):
        QuestionCreate(
            topic_id=TOPIC_ID,
            question_text="What is the output?",
            option_a="   ",
            option_b="   ",
            option_c="   ",
            option_d="   ",
            correct_option="A",
            explanation="Example explanation",
            difficulty="BEGINNER",
        )


def test_question_update_rejects_blank_options():
    with pytest.raises(ValidationError) as error:
        QuestionUpdate(
            option_a="   ",
            option_b="   ",
            option_c="   ",
            option_d="   ",
        )

    assert len(error.value.errors()) == 4


def test_question_create_preserves_whitespace():
    question = QuestionCreate(
        topic_id=TOPIC_ID,
        question_text="  What is the output?  ",
        code_snippet="    print(123)",
        option_a="  Hello World  ",
        option_b="    print(123)",
        option_c="10",
        option_d="None",
        correct_option="A",
        explanation="  Example explanation  ",
        difficulty="BEGINNER",
    )

    assert question.question_text == "What is the output?"
    assert question.explanation == "Example explanation"
    assert question.code_snippet == "    print(123)"
    assert question.option_a == "  Hello World  "
    assert question.option_b == "    print(123)"
    assert question.option_c == "10"
    assert question.option_d == "None"


def test_question_update_preserves_whitespace():
    question = QuestionUpdate(
        question_text="  What is the output?  ",
        code_snippet="    print(123)",
        option_a="  Hello World  ",
        option_b="    print(123)",
        explanation="  Example explanation  ",
    )

    assert question.question_text == "What is the output?"
    assert question.explanation == "Example explanation"
    assert question.code_snippet == "    print(123)"
    assert question.option_a == "  Hello World  "
    assert question.option_b == "    print(123)"


def test_question_update_rejects_blank_text():
    with pytest.raises(ValidationError) as error:
        QuestionUpdate(
            question_text="     ",
            explanation="     ",
        )

    assert len(error.value.errors()) == 2


def test_question_update_allows_partial_update():
    question = QuestionUpdate(is_active=False)

    assert question.is_active is False
    assert question.question_text is None
    assert question.option_a is None