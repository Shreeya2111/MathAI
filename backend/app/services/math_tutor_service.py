from typing import Optional

from app.services.gemma_service import gemma_service
from app.services.json_service import extract_json_from_text
from app.services.verified_math_service import repair_result_with_verified_solver
from app.services.prompt_service import (
    extraction_prompt,
    solve_prompt,
    check_solution_prompt,
    practice_prompt,
    full_image_analysis_prompt,
)

import re


def normalize_final_answer(result: dict) -> dict:
    """
    Fixes cases where the model writes one final answer in final_answer
    and a different one inside the last solution step.
    """

    steps = result.get("step_by_step_solution", [])

    if not isinstance(steps, list):
        return result

    cleaned_steps = []
    final_answer_from_steps = None

    for step in steps:
        step_text = str(step).strip()

        match = re.search(
            r"final\s+answer\s*[:\-]\s*(.+)",
            step_text,
            flags=re.IGNORECASE | re.DOTALL
        )

        if match:
            final_answer_from_steps = match.group(1).strip()
            continue

        cleaned_steps.append(step_text)

    if final_answer_from_steps:
        result["final_answer"] = final_answer_from_steps

    result["step_by_step_solution"] = cleaned_steps

    return result


class MathTutorService:
    def extract_problem_from_image(self, image_path: str) -> dict:
        prompt = extraction_prompt()
        model_response = gemma_service.generate(
            prompt=prompt,
            image_path=image_path
        )
        return extract_json_from_text(model_response)

    def solve_problem(self, problem: str) -> dict:
        prompt = solve_prompt(problem)
        model_response = gemma_service.generate(prompt=prompt)
        return extract_json_from_text(model_response)

    def check_student_solution(
        self,
        problem: str,
        student_solution: str
    ) -> dict:
        prompt = check_solution_prompt(problem, student_solution)
        model_response = gemma_service.generate(prompt=prompt)
        return extract_json_from_text(model_response)

    def generate_practice_questions(
        self,
        problem: str,
        number_of_questions: int = 3
    ) -> dict:
        prompt = practice_prompt(problem, number_of_questions)
        model_response = gemma_service.generate(prompt=prompt)
        return extract_json_from_text(model_response)

    def full_analysis(
        self,
        image_path: str,
        student_solution: Optional[str] = None,
        number_of_questions: int = 3
    ) -> dict:
        prompt = full_image_analysis_prompt(
            student_solution=student_solution,
            number_of_questions=number_of_questions
        )

        model_response = gemma_service.generate(
            prompt=prompt,
            image_path=image_path
        )

        result = extract_json_from_text(model_response)
        result = repair_result_with_verified_solver(result)

        return result
    
math_tutor_service = MathTutorService()