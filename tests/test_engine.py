from app.engine import MarkingEngine
from app.schemas import Board, MarkschemeRecord, QuestionRecord, RubricPoint


def test_marking_engine_awards_expected_marks() -> None:
    question = QuestionRecord(
        question_id="9709_w24_q1",
        board=Board.CAIE,
        subject="Mathematics",
        paper_id="9709/12",
        session="2024",
        marks=3,
        text="State the gradient and y-intercept of y = 2x + 5.",
        topic_tags=["algebra"],
    )
    markscheme = MarkschemeRecord(
        question_id=question.question_id,
        total_marks=3,
        points=[
            RubricPoint(
                point_id="M1",
                description="Identifies gradient as 2",
                keywords_any=["gradient 2", "gradient is 2"],
                marks=1,
            ),
            RubricPoint(
                point_id="M2",
                description="Identifies y-intercept as 5",
                keywords_any=["intercept 5", "y-intercept 5", "y intercept 5"],
                marks=2,
            ),
        ],
    )

    engine = MarkingEngine()
    result = engine.grade(
        question,
        markscheme,
        "The gradient is 2 and the y-intercept 5.",
    )

    assert result.awarded_marks == 3
    assert result.total_marks == 3
    assert len(result.missing_points) == 0
