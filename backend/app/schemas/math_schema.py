from typing import List, Optional
from pydantic import BaseModel, Field


class TextProblemRequest(BaseModel):
    problem: str = Field(..., example="Solve for x: 2x + 5 = 15")


class CheckSolutionRequest(BaseModel):
    problem: str = Field(..., example="Solve for x: 2x + 5 = 15")
    student_solution: str = Field(
        ...,
        example="2x + 5 = 15\n2x = 15 + 5\n2x = 20\nx = 10"
    )


class PracticeRequest(BaseModel):
    problem: str = Field(..., example="Solve for x: 2x + 5 = 15")
    number_of_questions: int = Field(default=3, ge=1, le=10)


class MistakeAnalysis(BaseModel):
    has_mistake: bool
    mistake_step: Optional[str] = None
    mistake_explanation: Optional[str] = None
    corrected_step: Optional[str] = None
    concept_to_review: Optional[str] = None


class PracticeQuestion(BaseModel):
    question: str
    hint: str
    answer: str


class SolutionResponse(BaseModel):
    extracted_problem: Optional[str] = None
    final_answer: str
    step_by_step_solution: List[str]


class FullAnalysisResponse(BaseModel):
    extracted_problem: str
    final_answer: str
    step_by_step_solution: List[str]
    mistake_analysis: Optional[MistakeAnalysis] = None
    practice_questions: List[PracticeQuestion]