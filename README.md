# StudyWise: Gemma 4 Powered Math Tutor

StudyWise is a web-based AI math tutor that helps students learn mathematics by uploading or capturing an image of a math problem. The system extracts the question from the image, solves it step by step, detects mistakes in a student-submitted solution, explains errors in simple language, and generates similar practice questions for revision.

The project is powered by **Gemma 4 26B A4B IT** through **Vertex AI MaaS** and uses a FastAPI backend with a React frontend deployed on Google Cloud Run.

---

## Live Demo

### Website

https://gemma-math-frontend-408090526541.us-central1.run.app

### Backend API

https://gemma-math-backend-408090526541.us-central1.run.app

### API Documentation

https://gemma-math-backend-408090526541.us-central1.run.app/docs

---

## Project Overview

Many students struggle with mathematics not only because they cannot find the final answer, but because they do not understand the step-by-step process or where they made a mistake. Existing tools often provide direct answers without personalized feedback.

StudyWise solves this by acting like an AI tutor. A student can upload an image of a math problem, optionally enter their own attempted solution, and receive:

* Extracted math problem from the image
* Step-by-step solution
* Final verified answer
* Mistake analysis if a student solution is provided
* Concept-level explanation of the mistake
* Similar practice questions with hints and answers

The application combines multimodal AI understanding with symbolic math verification to make the results more reliable.

---

## Key Features

### 1. Image-Based Math Problem Upload

Students can upload a photo of a printed or handwritten math problem. The backend sends the image to Gemma 4 for extraction and understanding.

### 2. Step-by-Step Solution

The system generates a clear solution in multiple steps instead of only returning the final answer.

### 3. Student Mistake Detection

Students can optionally type their attempted solution. The model checks the solution and identifies the first major mistake.

### 4. Simple Mistake Explanation

The app explains mistakes in student-friendly language and suggests which concept the student should revise.

### 5. Similar Practice Question Generation

The app generates similar questions so students can practice the same concept again.

### 6. Verified Final Answer

For algebraic equation problems, the backend uses SymPy to verify and repair the final answer. This prevents cases where the AI reasoning is correct in the steps but the final answer field is inconsistent.

---

## Tech Stack

### Frontend

* React
* Vite
* JavaScript
* CSS
* Axios

### Backend

* Python
* FastAPI
* Uvicorn
* Pydantic
* Python Multipart
* Requests
* Google Auth
* SymPy

### AI Model

* Gemma 4 26B A4B IT MaaS
* Vertex AI OpenAI-compatible Chat Completions API

### Deployment

* Google Cloud Run for frontend
* Google Cloud Run for backend
* Vertex AI MaaS for Gemma 4 inference

---

## System Architecture

```text
User
 |
 | uploads image / enters solution
 v
React Frontend
 |
 | multipart/form-data request
 v
FastAPI Backend on Cloud Run
 |
 | sends image + prompt
 v
Vertex AI MaaS
 |
 | Gemma 4 26B A4B IT
 v
Backend post-processing
 |
 | JSON extraction + SymPy verification
 v
Frontend result display
```

---

## AI Flow

```text
1. Student uploads a math problem image.
2. Frontend sends the image to the FastAPI backend.
3. Backend creates a structured tutoring prompt.
4. Backend sends image + prompt to Gemma 4 through Vertex AI MaaS.
5. Gemma 4 extracts the problem and generates a solution.
6. Backend parses the JSON response.
7. SymPy verifies algebraic answers where possible.
8. Backend returns structured JSON to the frontend.
9. Frontend displays the solution, final answer, mistakes, and practice questions.
```

---

## Why Gemma 4?

This project uses **Gemma 4 26B A4B IT MaaS** because it supports multimodal reasoning over text and images. This allows the app to process math problem images and generate structured educational explanations.

The current backend mode used for the deployed app is:

```env
GEMMA_BACKEND=vertex_maas_gemma4
VERTEX_MAAS_MODEL=google/gemma-4-26b-a4b-it-maas
```

---

## Folder Structure

```text
GEMMA_MATH_TUTOR/
│
├── backend/
│   ├── app/
│   │   ├── core/
│   │   │   └── config.py
│   │   │
│   │   ├── routes/
│   │   │   └── math_routes.py
│   │   │
│   │   ├── schemas/
│   │   │   └── math_schema.py
│   │   │
│   │   └── services/
│   │       ├── gemma_service.py
│   │       ├── json_service.py
│   │       ├── math_tutor_service.py
│   │       ├── prompt_service.py
│   │       └── verified_math_service.py
│   │
│   ├── main.py
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .dockerignore
│
└── gemma_math_tutor_frontend/
    ├── src/
    │   ├── api/
    │   │   └── mathApi.js
    │   │
    │   ├── components/
    │   │   ├── Header.jsx
    │   │   ├── ImageUploadBox.jsx
    │   │   ├── LoadingSpinner.jsx
    │   │   ├── PracticeQuestions.jsx
    │   │   ├── ResultSection.jsx
    │   │   └── StudentSolutionBox.jsx
    │   │
    │   ├── App.jsx
    │   ├── main.jsx
    │   └── styles.css
    │
    ├── package.json
    ├── Dockerfile
    ├── nginx.conf
    ├── .env.production
    └── .dockerignore
```

---

## Backend API Endpoints

### Health Check

```http
GET /health
```

Example response:

```json
{
  "status": "ok",
  "backend": "vertex_maas_gemma4"
}
```

---

### Full Math Analysis

```http
POST /api/math/full-analysis
```

This is the main endpoint used by the frontend.

Request type:

```text
multipart/form-data
```

Fields:

| Field               | Type    | Required | Description                              |
| ------------------- | ------- | -------- | ---------------------------------------- |
| image               | File    | Yes      | Math problem image                       |
| student_solution    | Text    | No       | Student's attempted solution             |
| number_of_questions | Integer | No       | Number of practice questions to generate |

Example response:

```json
{
  "extracted_problem": "Solve for a and b:\na = 23 - 2b\n3a + 3b = 48",
  "final_answer": "a = 9, b = 7",
  "step_by_step_solution": [
    "We are given the equations: a = 23 - 2b and 3a + 3b = 48.",
    "Use a = 23 - 2b and substitute it into the other equation.",
    "After substitution: 3(23 - 2b) + 3b = 48.",
    "Simplify the equation: 69 - 3b = 48.",
    "Solve for b: b = 7.",
    "Substitute b = 7 back into a = 23 - 2b.",
    "This gives a = 9.",
    "Verification: a = 23 - 2b gives 9 = 9; 3a + 3b = 48 gives 48 = 48."
  ],
  "mistake_analysis": null,
  "practice_questions": [
    {
      "question": "Solve for x and y:\nx = 14 - 2y\n2x + 3y = 23",
      "hint": "Substitute the expression for x into the second equation.",
      "answer": "x = 4, y = 5"
    }
  ],
  "verified_by_solver": true
}
```

---

## Local Setup

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd GEMMA_MATH_TUTOR
```

---

## Backend Setup

Go to the backend folder:

```bash
cd backend
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it:

For Linux/macOS:

```bash
source venv/bin/activate
```

For Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file inside the backend folder:

```env
APP_NAME=Gemma Math Tutor
APP_VERSION=0.1.0

GEMMA_BACKEND=vertex_maas_gemma4

VERTEX_PROJECT_ID=your-google-cloud-project-id
VERTEX_LOCATION=global
VERTEX_MAAS_MODEL=google/gemma-4-26b-a4b-it-maas

MAX_NEW_TOKENS=1200
```

Run the backend:

```bash
uvicorn main:app --reload
```

Backend will run at:

```text
http://127.0.0.1:8000
```

API docs:

```text
http://127.0.0.1:8000/docs
```

---

## Frontend Setup

Go to the frontend folder:

```bash
cd gemma_math_tutor_frontend
```

Install dependencies:

```bash
npm install
```

Create a `.env` file:

```env
VITE_API_BASE_URL=http://127.0.0.1:8000
```

Run frontend locally:

```bash
npm run dev
```

Frontend will run at:

```text
http://localhost:5173
```

---

## Deployment

### Backend Deployment on Cloud Run

The backend is deployed on Google Cloud Run.

Example deployment command:

```bash
gcloud run deploy gemma-math-backend \
  --source . \
  --region us-central1 \
  --allow-unauthenticated \
  --memory 512Mi \
  --cpu 1 \
  --min-instances 0 \
  --max-instances 1 \
  --timeout 600 \
  --set-env-vars GEMMA_BACKEND=vertex_maas_gemma4,VERTEX_PROJECT_ID=your-project-id,VERTEX_LOCATION=global,VERTEX_MAAS_MODEL=google/gemma-4-26b-a4b-it-maas,MAX_NEW_TOKENS=1200,APP_NAME="Gemma Math Tutor",APP_VERSION=0.1.0
```

### Frontend Deployment on Cloud Run

The frontend is also deployed on Cloud Run using an Nginx container.

The production frontend environment file contains:

```env
VITE_API_BASE_URL=https://gemma-math-backend-408090526541.us-central1.run.app
```

Example deployment command:

```bash
gcloud run deploy gemma-math-frontend \
  --source . \
  --region us-central1 \
  --allow-unauthenticated \
  --memory 256Mi \
  --cpu 1 \
  --min-instances 0 \
  --max-instances 1
```

---

## Environment Variables

### Backend

| Variable          | Description                          |
| ----------------- | ------------------------------------ |
| APP_NAME          | Application name                     |
| APP_VERSION       | Application version                  |
| GEMMA_BACKEND     | AI backend mode                      |
| VERTEX_PROJECT_ID | Google Cloud project ID              |
| VERTEX_LOCATION   | Vertex AI location, currently global |
| VERTEX_MAAS_MODEL | Gemma 4 MaaS model ID                |
| MAX_NEW_TOKENS    | Maximum model output tokens          |

### Frontend

| Variable          | Description          |
| ----------------- | -------------------- |
| VITE_API_BASE_URL | Backend API base URL |

---

## AI Backend Modes

The backend was designed to support multiple AI backends.

| Mode               | Description                                |
| ------------------ | ------------------------------------------ |
| mock               | Returns fixed sample responses for testing |
| gemini             | Uses Gemini API fallback                   |
| vertex_maas_gemma4 | Uses Gemma 4 through Vertex AI MaaS        |

Current production mode:

```env
GEMMA_BACKEND=vertex_maas_gemma4
```

---

## Why SymPy Verification Was Added

During testing, the AI sometimes correctly solved the problem inside the step-by-step explanation but returned a different final answer field. To fix this, the backend includes a symbolic verification layer using SymPy.

For algebraic equation problems, SymPy parses the extracted equations, solves them, and overwrites the final answer if needed.

This makes the system more reliable for math tutoring because:

* Gemma 4 handles image understanding and explanation.
* SymPy verifies algebraic correctness.
* The frontend shows the verified final answer.

---

## Example Use Case

Input image:

```text
Solve for a and b

a = 23 - 2b
3a + 3b = 48
```

Output:

```text
Final Answer: a = 9, b = 7
```

Step-by-step explanation:

```text
1. We are given the equations: a = 23 - 2b and 3a + 3b = 48.
2. Substitute a = 23 - 2b into the second equation.
3. Simplify: 69 - 3b = 48.
4. Solve for b: b = 7.
5. Substitute b = 7 into a = 23 - 2b.
6. This gives a = 9.
7. Verify both equations.
```

---

## Screenshots

Add screenshots here after uploading images to your repository:

```md
![Home Page](screenshots/home.png)
![Uploaded Problem](screenshots/upload.png)
![Step-by-Step Solution](screenshots/solution.png)
```

---

## Limitations

* Works best with clear printed or neatly handwritten math images.
* Current symbolic verification is strongest for algebraic equations.
* Complex geometry diagrams, calculus notation, or very messy handwriting may require additional processing.
* The model response is parsed as JSON, so malformed AI output may require retry handling.
* No user authentication or saved history is included in the current MVP.

---

## Future Improvements

* Add support for handwritten student solution image upload.
* Add user login and learning history.
* Add difficulty levels for practice questions.
* Add topic classification such as algebra, geometry, trigonometry, and calculus.
* Add progress tracking dashboard.
* Add voice-based explanation.
* Add OCR fallback for cases where image extraction fails.
* Add LaTeX rendering for cleaner math display.
* Add mobile app version using Flutter or React Native.
* Add teacher dashboard for reviewing student mistakes.

---

## Cost and Deployment Notes

This project uses Google Cloud Run and Vertex AI MaaS. The Cloud Run services are configured with:

```text
min-instances = 0
max-instances = 1
```

This helps reduce unnecessary resource usage during testing and demos.

Gemma 4 is accessed through Vertex AI MaaS instead of a self-hosted GPU endpoint. This avoids keeping a dedicated GPU service running continuously.

---

## Security Notes

Do not commit sensitive files such as:

```text
.env
service-account.json
API keys
tokens
credentials
```

Recommended `.gitignore` entries:

```gitignore
.env
venv/
__pycache__/
*.pyc
node_modules/
dist/
service-account.json
```

---

## Project Status

Current status:

* Frontend deployed
* Backend deployed
* Gemma 4 MaaS connected
* Image-based math solving working
* SymPy answer verification added
* Practice question generation working

---

## Author

Developed by K. S. Shreeya.

