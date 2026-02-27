from __future__ import annotations

import random
import re

from app.schemas import (
    AskQuestionRequest,
    AwardedPoint,
    GenerateQuestionRequest,
    GradeResponse,
    MarkschemeRecord,
    QuestionRecord,
)


class MarkingEngine:
    @staticmethod
    def _normalize(text: str) -> str:
        return re.sub(r"\s+", " ", text.strip().lower())

    def grade(
        self,
        question: QuestionRecord,
        markscheme: MarkschemeRecord,
        answer: str,
    ) -> GradeResponse:
        norm_answer = self._normalize(answer)
        awarded = []

        for point in markscheme.points:
            has_all = all(k.lower() in norm_answer for k in point.keywords_all)
            has_any = True if not point.keywords_any else any(
                k.lower() in norm_answer for k in point.keywords_any
            )
            if has_all and has_any:
                awarded.append(
                    AwardedPoint(
                        point_id=point.point_id,
                        description=point.description,
                        marks=point.marks,
                    )
                )

        awarded_marks = sum(item.marks for item in awarded)
        awarded_marks = min(awarded_marks, markscheme.total_marks)

        awarded_ids = {item.point_id for item in awarded}
        missing = [
            f"{point.point_id}: {point.description}"
            for point in markscheme.points
            if point.point_id not in awarded_ids
        ]

        rationale = (
            f"Scored against {len(markscheme.points)} explicit markscheme points for "
            f"{question.question_id}."
        )

        return GradeResponse(
            question_id=question.question_id,
            awarded_marks=awarded_marks,
            total_marks=markscheme.total_marks,
            awarded_points=awarded,
            missing_points=missing,
            rationale=rationale,
        )


class QuestionEngine:
    def ask_from_past_paper(
        self, req: AskQuestionRequest, bank: list[QuestionRecord]
    ) -> QuestionRecord:
        candidates = [
            q
            for q in bank
            if q.board == req.board
            and q.subject.lower() == req.subject.lower()
            and (req.topic is None or req.topic.lower() in [t.lower() for t in q.topic_tags])
        ]
        if not candidates:
            raise ValueError("No matching past-paper question found.")
        return random.choice(candidates)

    def generate_paper_style(
        self, req: GenerateQuestionRequest, bank: list[QuestionRecord]
    ) -> str:
        style_candidates = [
            q
            for q in bank
            if q.board == req.board and q.subject.lower() == req.subject.lower()
        ]
        if not style_candidates:
            raise ValueError("No template question found for this board/subject.")

        template = random.choice(style_candidates)
        stem = template.text.split("?")[0]
        return (
            f"{stem} in the context of {req.topic}. "
            f"Structure your response using examination command words and show working where relevant. "
            f"[{req.marks} marks]"
        )
