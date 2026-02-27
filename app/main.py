from __future__ import annotations

import argparse
import json
from dataclasses import asdict
from pathlib import Path

from app.engine import MarkingEngine, QuestionEngine
from app.repositories import Repositories
from app.schemas import AskQuestionRequest, Board, GenerateQuestionRequest, GradeRequest


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="ExamMark AI CLI")
    parser.add_argument("command", choices=["health", "grade", "ask", "generate"])
    parser.add_argument("--question-id")
    parser.add_argument("--answer")
    parser.add_argument("--board", choices=[b.value for b in Board])
    parser.add_argument("--subject")
    parser.add_argument("--topic")
    parser.add_argument("--marks", type=int, default=4)
    return parser


def main() -> None:
    args = build_parser().parse_args()
    repos = Repositories(Path("data"))
    marker = MarkingEngine()
    question_engine = QuestionEngine()

    if args.command == "health":
        print(json.dumps({"status": "ok", "records": repos.snapshot()}, indent=2))
        return

    if args.command == "grade":
        if not args.question_id or not args.answer:
            raise SystemExit("grade requires --question-id and --answer")

        req = GradeRequest(question_id=args.question_id, answer=args.answer)
        question = repos.questions.by_id(req.question_id)
        markscheme = repos.markschemes.by_question(req.question_id)
        if question is None or markscheme is None:
            raise SystemExit("Question or markscheme not found")
        result = marker.grade(question, markscheme, req.answer)
        print(json.dumps(asdict(result), indent=2))
        return

    if args.command == "ask":
        if not args.board or not args.subject:
            raise SystemExit("ask requires --board and --subject")
        req = AskQuestionRequest(board=Board(args.board), subject=args.subject, topic=args.topic)
        question = question_engine.ask_from_past_paper(req, repos.questions.list())
        print(json.dumps(asdict(question), indent=2))
        return

    if args.command == "generate":
        if not args.board or not args.subject or not args.topic:
            raise SystemExit("generate requires --board, --subject, --topic")
        req = GenerateQuestionRequest(
            board=Board(args.board),
            subject=args.subject,
            topic=args.topic,
            marks=args.marks,
        )
        print(question_engine.generate_paper_style(req, repos.questions.list()))


if __name__ == "__main__":
    main()
