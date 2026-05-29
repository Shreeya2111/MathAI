import axios from "axios";

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL;

export async function analyzeMathProblem({
  imageFile,
  studentSolution,
  numberOfQuestions = 3,
}) {
  const formData = new FormData();

  formData.append("image", imageFile);
  formData.append("number_of_questions", numberOfQuestions);

  if (studentSolution && studentSolution.trim() !== "") {
    formData.append("student_solution", studentSolution);
  }

  const response = await axios.post(
    `${API_BASE_URL}/api/math/full-analysis`,
    formData,
    {
      headers: {
        "Content-Type": "multipart/form-data",
      },
    }
  );

  return response.data;
}