from pathlib import Path
from typing import Optional

from app.core.config import settings


class GemmaService:
    def __init__(self):
        self.backend = settings.GEMMA_BACKEND.lower()
        self.model_id = settings.GEMMA_MODEL_ID
        self.max_new_tokens = settings.MAX_NEW_TOKENS

        self.pipe = None

        if self.backend == "hf":
            self._load_huggingface_pipeline()

    def _load_huggingface_pipeline(self):
        """
        Loads Gemma 4 locally using Hugging Face Transformers.

        This requires:
        - Enough RAM/VRAM
        - Hugging Face access to the model
        - transformers, torch, torchvision, accelerate installed
        """

        from transformers import pipeline

        self.pipe = pipeline(
            task="any-to-any",
            model=self.model_id,
            device_map="auto",
            dtype="auto"
        )

    def generate(
        self,
        prompt: str,
        image_path: Optional[str] = None
    ) -> str:
        if self.backend == "mock":
            return self._mock_generate(prompt=prompt, image_path=image_path)

        if self.backend == "hf":
            return self._hf_generate(prompt=prompt, image_path=image_path)

        raise ValueError(f"Unsupported GEMMA_BACKEND: {self.backend}")

    def _hf_generate(
        self,
        prompt: str,
        image_path: Optional[str] = None
    ) -> str:
        if self.pipe is None:
            raise RuntimeError("Hugging Face pipeline is not loaded.")

        content = []

        if image_path:
            absolute_image_path = str(Path(image_path).resolve())

            # Depending on Transformers version, local image paths may work directly.
            # If your version requires hosted image URLs, replace this with a URL.
            content.append({
                "type": "image",
                "url": absolute_image_path
            })

        content.append({
            "type": "text",
            "text": prompt
        })

        messages = [
            {
                "role": "user",
                "content": content
            }
        ]

        result = self.pipe(
            text=messages,
            return_full_text=False,
            generate_kwargs={
                "max_new_tokens": self.max_new_tokens
            }
        )

        if isinstance(result, list) and len(result) > 0:
            return result[0].get("generated_text", "")

        return str(result)

    def _mock_generate(
        self,
        prompt: str,
        image_path: Optional[str] = None
    ) -> str:
        """
        Fake responses for testing backend endpoints before loading Gemma.
        """

        lower_prompt = prompt.lower()

        if "extract the mathematics problem" in lower_prompt:
            return """
{
  "extracted_problem": "Solve for x: 2x + 5 = 15"
}
"""

        if "solve the following math problem" in lower_prompt:
            return """
{
  "final_answer": "x = 5",
  "step_by_step_solution": [
    "Start with the equation 2x + 5 = 15.",
    "Subtract 5 from both sides: 2x = 10.",
    "Divide both sides by 2: x = 5."
  ]
}
"""

        if "checking a student's solution" in lower_prompt:
            return """
{
  "has_mistake": true,
  "mistake_step": "The student changed 2x + 5 = 15 to 2x = 20.",
  "mistake_explanation": "When moving +5 to the other side, it should become -5, not +5.",
  "corrected_step": "2x = 15 - 5, so 2x = 10.",
  "concept_to_review": "Transposition and inverse operations"
}
"""

        if "practice question generator" in lower_prompt:
            return """
{
  "practice_questions": [
    {
      "question": "Solve for x: 3x + 4 = 19",
      "hint": "Subtract 4 from both sides first.",
      "answer": "x = 5"
    },
    {
      "question": "Solve for x: 5x - 10 = 15",
      "hint": "Add 10 to both sides first.",
      "answer": "x = 5"
    },
    {
      "question": "Solve for x: 4x + 8 = 28",
      "hint": "Subtract 8 from both sides first.",
      "answer": "x = 5"
    }
  ]
}
"""

        return """
{
  "message": "Mock response"
}
"""


gemma_service = GemmaService()