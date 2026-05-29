import { useState } from "react";

import Header from "./components/Header";
import ImageUploadBox from "./components/ImageUploadBox";
import StudentSolutionBox from "./components/StudentSolutionBox";
import LoadingSpinner from "./components/LoadingSpinner";
import ResultSection from "./components/ResultSection";

import { analyzeMathProblem } from "./api/mathApi";

function App() {
  const [imageFile, setImageFile] = useState(null);
  const [previewUrl, setPreviewUrl] = useState("");
  const [studentSolution, setStudentSolution] = useState("");
  const [numberOfQuestions, setNumberOfQuestions] = useState(3);

  const [result, setResult] = useState(null);
  const [error, setError] = useState("");
  const [isLoading, setIsLoading] = useState(false);

  async function handleAnalyze() {
    setError("");
    setResult(null);

    if (!imageFile) {
      setError("Please upload an image of a math problem first.");
      return;
    }

    try {
      setIsLoading(true);

      const data = await analyzeMathProblem({
        imageFile,
        studentSolution,
        numberOfQuestions,
      });

      setResult(data);
    } catch (err) {
      console.error(err);

      const backendMessage =
        err.response?.data?.detail || "Something went wrong while analyzing.";

      setError(backendMessage);
    } finally {
      setIsLoading(false);
    }
  }

  function resetAll() {
    setImageFile(null);
    setPreviewUrl("");
    setStudentSolution("");
    setNumberOfQuestions(3);
    setResult(null);
    setError("");
  }

  return (
    <main className="app">
      <Header />

      <div className="layout">
        <div className="left-panel">
          <ImageUploadBox
            imageFile={imageFile}
            setImageFile={setImageFile}
            previewUrl={previewUrl}
            setPreviewUrl={setPreviewUrl}
          />

          <StudentSolutionBox
            studentSolution={studentSolution}
            setStudentSolution={setStudentSolution}
          />

          <section className="card">
            <h2>3. Practice Settings</h2>

            <label className="input-label">
              Number of similar practice questions
              <input
                type="number"
                min="1"
                max="10"
                value={numberOfQuestions}
                onChange={(event) =>
                  setNumberOfQuestions(Number(event.target.value))
                }
              />
            </label>

            <div className="button-row">
              <button
                type="button"
                className="primary-btn"
                onClick={handleAnalyze}
                disabled={isLoading}
              >
                {isLoading ? "Using AI..." : "Extract & Solve with AI"}
              </button>

              <button
                type="button"
                className="secondary-btn"
                onClick={resetAll}
                disabled={isLoading}
              >
                Reset
              </button>
            </div>

            {error && <p className="error-text">{error}</p>}
          </section>
        </div>

        <div className="right-panel">
          {isLoading && <LoadingSpinner />}

          {!isLoading && !result && (
            <section className="empty-state">
              <h2>Your result will appear here</h2>
              <p>
                Upload a math problem and click Analyze Problem to see the
                extracted question, solution steps, mistake analysis, and
                practice questions.
              </p>
            </section>
          )}

          {!isLoading && result && <ResultSection result={result} />}
        </div>
      </div>
    </main>
  );
}

export default App;