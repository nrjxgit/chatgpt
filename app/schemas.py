from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Optional


class Board(str, Enum):
    CAIE = "CAIE"
    EDEXCEL = "EDEXCEL"


@dataclass
class SyllabusRecord:
    board: Board
    subject: str
    subject_code: str
    session: str
    objectives: list[str] = field(default_factory=list)
    command_words: list[str] = field(default_factory=list)


@dataclass
class QuestionRecord:
    question_id: str
    board: Board
    subject: str
    paper_id: str
    session: str
    marks: int
    text: str
    topic_tags: list[str] = field(default_factory=list)
    template_style: Optional[str] = None


@dataclass
class RubricPoint:
    point_id: str
    description: str
    keywords_any: list[str] = field(default_factory=list)
    keywords_all: list[str] = field(default_factory=list)
    marks: int = 1


@dataclass
class MarkschemeRecord:
    question_id: str
    total_marks: int
    points: list[RubricPoint]
    command_word: Optional[str] = None


@dataclass
class GradeRequest:
    question_id: str
    answer: str


@dataclass
class AwardedPoint:
    point_id: str
    description: str
    marks: int


@dataclass
class GradeResponse:
    question_id: str
    awarded_marks: int
    total_marks: int
    awarded_points: list[AwardedPoint]
    missing_points: list[str]
    rationale: str


@dataclass
class AskQuestionRequest:
    board: Board
    subject: str
    topic: Optional[str] = None


@dataclass
class GenerateQuestionRequest:
    board: Board
    subject: str
    topic: str
    marks: int = 4
