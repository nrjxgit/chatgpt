from __future__ import annotations

import json
from dataclasses import asdict
from pathlib import Path
from typing import Dict, List

from app.schemas import Board, MarkschemeRecord, QuestionRecord, RubricPoint, SyllabusRecord


def _board(row: dict) -> Board:
    return row["board"] if isinstance(row["board"], Board) else Board(row["board"])


class JsonRepository:
    def __init__(self, path: Path):
        self.path = path
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists():
            self._write([])

    def _read(self) -> List[dict]:
        return json.loads(self.path.read_text(encoding="utf-8"))

    def _write(self, rows: List[dict]) -> None:
        self.path.write_text(json.dumps(rows, indent=2), encoding="utf-8")


class SyllabusRepo(JsonRepository):
    def add(self, record: SyllabusRecord) -> SyllabusRecord:
        rows = self._read()
        rows.append(asdict(record))
        self._write(rows)
        return record

    def list(self) -> List[SyllabusRecord]:
        return [SyllabusRecord(**{**row, "board": _board(row)}) for row in self._read()]


class QuestionRepo(JsonRepository):
    def add(self, record: QuestionRecord) -> QuestionRecord:
        rows = self._read()
        rows.append(asdict(record))
        self._write(rows)
        return record

    def list(self) -> List[QuestionRecord]:
        return [QuestionRecord(**{**row, "board": _board(row)}) for row in self._read()]

    def by_id(self, question_id: str) -> QuestionRecord | None:
        for row in self._read():
            if row["question_id"] == question_id:
                return QuestionRecord(**{**row, "board": _board(row)})
        return None


class MarkschemeRepo(JsonRepository):
    def add(self, record: MarkschemeRecord) -> MarkschemeRecord:
        rows = self._read()
        rows = [row for row in rows if row["question_id"] != record.question_id]
        rows.append(asdict(record))
        self._write(rows)
        return record

    def by_question(self, question_id: str) -> MarkschemeRecord | None:
        for row in self._read():
            if row["question_id"] == question_id:
                points = [RubricPoint(**point) for point in row["points"]]
                return MarkschemeRecord(
                    question_id=row["question_id"],
                    total_marks=row["total_marks"],
                    points=points,
                    command_word=row.get("command_word"),
                )
        return None


class Repositories:
    def __init__(self, root: Path):
        self.syllabus = SyllabusRepo(root / "syllabus.json")
        self.questions = QuestionRepo(root / "questions.json")
        self.markschemes = MarkschemeRepo(root / "markschemes.json")

    def snapshot(self) -> Dict[str, int]:
        return {
            "syllabus": len(self.syllabus.list()),
            "questions": len(self.questions.list()),
            "markschemes": len(self.markschemes._read()),
        }
