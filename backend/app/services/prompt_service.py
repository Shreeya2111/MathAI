def extraction_prompt() -> str:
    return """
You are a math OCR and problem understanding assistant.

Your task:
Extract the mathematics problem from the uploaded image.

Rules:
- Return only valid JSON.
- Do not solve the problem.
- Preserve mathematical symbols as clearly as possible.
- If the image is unclear, say that clearly.

Return JSON in this exact format:

{
  "extracted_problem": "..."
}
"""


def solve_prompt(problem: str) -> str:
    return f"""
You are a patient math tutor for school students.

Solve the following math problem step by step.

Problem:
{problem}

Rules:
- Return only valid JSON.
- Explain each step simply.
- Do not skip important algebraic operations.
- Final answer should be clear.
- Avoid overly advanced language.

Return JSON in this exact format:

{{
  "final_answer": "...",
  "step_by_step_solution": [
    "Step 1...",
    "Step 2...",
    "Step 3..."
  ]
}}
"""


def check_solution_prompt(problem: str, student_solution: str) -> str:
    return f"""
You are a math teacher checking a student's solution.

Original problem:
{problem}

Student solution:
{student_solution}

Your task:
Check whether the student's solution is correct.

Rules:
- Return only valid JSON.
- Identify the first mistake if there is one.
- Explain the mistake in simple language.
- If there is no mistake, say has_mistake is false.
- Focus on conceptual and calculation mistakes.

Return JSON in this exact format:

{{
  "has_mistake": true,
  "mistake_step": "...",
  "mistake_explanation": "...",
  "corrected_step": "...",
  "concept_to_review": "..."
}}

If there is no mistake, return:

{{
  "has_mistake": false,
  "mistake_step": null,
  "mistake_explanation": null,
  "corrected_step": null,
  "concept_to_review": null
}}
"""


def practice_prompt(problem: str, number_of_questions: int = 3) -> str:
    return f"""
You are a math practice question generator.

Original problem:
{problem}

Generate {number_of_questions} similar practice questions.

Rules:
- Return only valid JSON.
- Keep the questions at a similar difficulty level.
- Each question must have a hint and answer.
- Do not make the questions too different from the original concept.

Return JSON in this exact format:

{{
  "practice_questions": [
    {{
      "question": "...",
      "hint": "...",
      "answer": "..."
    }}
  ]
}}
"""