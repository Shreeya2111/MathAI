import os
import shutil
import tempfile
from typing import Optional

from fastapi import APIRouter, UploadFile, File, Form, HTTPException

from app.schemas.math_schema import (
    TextProblemRequest,
    CheckSolutionRequest,
    PracticeRequest,
)
from app.services.math_tutor_service import math_tutor_service

router = APIRouter()


ALLOWED_IMAGE_TYPES = {
    "image/jpeg",
    "image/jpg",
    "image/png"
}


def save_upload_temporarily(upload_file: UploadFile) -> str:
    if upload_file.content_type not in ALLOWED_IMAGE_TYPES:
        raise HTTPException(
            status_code=400,
            detail="Only JPG, JPEG, and PNG images are allowed."
        )

    suffix = os.path.splitext(upload_file.filename or "")[1]

    if suffix.lower() not in [".jpg", ".jpeg", ".png"]:
        suffix = ".png"

    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as temp_file:
        shutil.copyfileobj(upload_file.file, temp_file)
        return temp_file.name


@router.post("/extract-problem")
def extract_problem(
    image: UploadFile = File(...)
):
    image_path = None

    try:
        image_path = save_upload_temporarily(image)
        result = math_tutor_service.extract_problem_from_image(image_path)
        return result

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    finally:
        if image_path and os.path.exists(image_path):
            os.remove(image_path)


@router.post("/solve-problem")
def solve_problem(
    request: TextProblemRequest
):
    try:
        return math_tutor_service.solve_problem(request.problem)

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/check-solution")
def check_solution(
    request: CheckSolutionRequest
):
    try:
        return math_tutor_service.check_student_solution(
            problem=request.problem,
            student_solution=request.student_solution
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/generate-practice")
def generate_practice(
    request: PracticeRequest
):
    try:
        return math_tutor_service.generate_practice_questions(
            problem=request.problem,
            number_of_questions=request.number_of_questions
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/full-analysis")
def full_analysis(
    image: UploadFile = File(...),
    student_solution: Optional[str] = Form(default=None),
    number_of_questions: int = Form(default=3)
):
    image_path = None

    try:
        image_path = save_upload_temporarily(image)

        result = math_tutor_service.full_analysis(
            image_path=image_path,
            student_solution=student_solution,
            number_of_questions=number_of_questions
        )

        return result

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    finally:
        if image_path and os.path.exists(image_path):
            os.remove(image_path)