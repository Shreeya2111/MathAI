from typing import Optional

from app.services.gemma_service import gemma_service
from app.services.json_service import extract_json_from_text
from app.services.prompt_service import (
    extraction_prompt,
    solve_prompt,
    check_solution_prompt,
    practice_prompt,
)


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
        extraction = self.extract_problem_from_image(image_path)
        problem = extraction["extracted_problem"]

        solution = self.solve_problem(problem)

        mistake_analysis = None
        if student_solution:
            mistake_analysis = self.check_student_solution(
                problem=problem,
                student_solution=student_solution
            )

        practice = self.generate_practice_questions(
            problem=problem,
            number_of_questions=number_of_questions
        )

        return {
            "extracted_problem": problem,
            "final_answer": solution["final_answer"],
            "step_by_step_solution": solution["step_by_step_solution"],
            "mistake_analysis": mistake_analysis,
            "practice_questions": practice["practice_questions"]
        }


math_tutor_service = MathTutorService()