import base64
import mimetypes
from typing import Optional

import requests
import google.auth
from google.auth.transport.requests import Request as GoogleAuthRequest

from app.core.config import settings


class GemmaService:
    def __init__(self):
        self.backend = settings.GEMMA_BACKEND.lower()

        self.gemini_model = settings.GEMINI_MODEL
        self.gemini_api_key = settings.GEMINI_API_KEY

        self.vertex_project_id = settings.VERTEX_PROJECT_ID
        self.vertex_location = settings.VERTEX_LOCATION
        self.vertex_maas_model = settings.VERTEX_MAAS_MODEL
        self.max_new_tokens = settings.MAX_NEW_TOKENS

        self.gemini_client = None

        if self.backend == "gemini":
            self._load_gemini_client()

        if self.backend == "vertex_maas_gemma4":
            if not self.vertex_project_id:
                raise RuntimeError("VERTEX_PROJECT_ID is missing.")

    def _load_gemini_client(self):
        if not self.gemini_api_key:
            raise RuntimeError("GEMINI_API_KEY is missing.")

        from google import genai

        self.gemini_client = genai.Client(api_key=self.gemini_api_key)

    def generate(self, prompt: str, image_path: Optional[str] = None) -> str:
        if self.backend == "mock":
            return self._mock_generate(prompt=prompt, image_path=image_path)

        if self.backend == "gemini":
            return self._gemini_generate(prompt=prompt, image_path=image_path)

        if self.backend == "vertex_maas_gemma4":
            return self._vertex_maas_gemma4_generate(
                prompt=prompt,
                image_path=image_path,
            )

        raise ValueError(f"Unsupported GEMMA_BACKEND: {self.backend}")

    def _get_google_access_token(self) -> str:
        credentials, _ = google.auth.default(
            scopes=["https://www.googleapis.com/auth/cloud-platform"]
        )
        credentials.refresh(GoogleAuthRequest())
        return credentials.token

    def _vertex_maas_gemma4_generate(
        self,
        prompt: str,
        image_path: Optional[str] = None
    ) -> str:
        """
        Calls Gemma 4 MaaS using Vertex AI's OpenAI-compatible chat completions API.
        """

        url = (
            f"https://aiplatform.googleapis.com/v1/projects/"
            f"{self.vertex_project_id}/locations/{self.vertex_location}"
            f"/endpoints/openapi/chat/completions"
        )

        token = self._get_google_access_token()

        headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
        }

        content = []

        if image_path:
            mime_type, _ = mimetypes.guess_type(image_path)
            if not mime_type:
                mime_type = "image/png"

            with open(image_path, "rb") as image_file:
                image_base64 = base64.b64encode(image_file.read()).decode("utf-8")

            content.append({
                "type": "image_url",
                "image_url": {
                    "url": f"data:{mime_type};base64,{image_base64}"
                }
            })

        content.append({
            "type": "text",
            "text": prompt,
        })

        payload = {
            "model": self.vertex_maas_model,
            "stream": False,
            "max_tokens": self.max_new_tokens,
            "temperature": 0.1,
            "messages": [
                {
                    "role": "user",
                    "content": content,
                }
            ],
        }

        response = requests.post(
            url,
            headers=headers,
            json=payload,
            timeout=600,
        )

        if response.status_code >= 400:
            raise RuntimeError(
                f"Gemma 4 MaaS error {response.status_code}: {response.text}"
            )

        data = response.json()
        return data["choices"][0]["message"]["content"]

    def _gemini_generate(self, prompt: str, image_path: Optional[str] = None) -> str:
        if self.gemini_client is None:
            raise RuntimeError("Gemini client is not loaded.")

        from google.genai import types

        if image_path:
            mime_type, _ = mimetypes.guess_type(image_path)
            if not mime_type:
                mime_type = "image/png"

            with open(image_path, "rb") as image_file:
                image_bytes = image_file.read()

            image_part = types.Part.from_bytes(
                data=image_bytes,
                mime_type=mime_type,
            )

            contents = [
                image_part,
                prompt,
            ]
        else:
            contents = prompt

        response = self.gemini_client.models.generate_content(
            model=self.gemini_model,
            contents=contents,
        )

        return response.text or ""

    def _mock_generate(self, prompt: str, image_path: Optional[str] = None) -> str:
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

        if "you will receive an image of a math problem" in lower_prompt:
            return """
{
  "extracted_problem": "Solve for x: 2x + 5 = 15",
  "final_answer": "x = 5",
  "step_by_step_solution": [
    "Start with the equation 2x + 5 = 15.",
    "Subtract 5 from both sides: 2x = 10.",
    "Divide both sides by 2: x = 5."
  ],
  "mistake_analysis": null,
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