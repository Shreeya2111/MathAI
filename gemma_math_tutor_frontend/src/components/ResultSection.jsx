import PracticeQuestions from "./PracticeQuestions";

function ResultSection({ result }) {
  if (!result) return null;

  const mistake = result.mistake_analysis;

  return (
    <div className="results">
      <section className="result-card">
        <h2>Extracted Problem</h2>
        <p className="problem-text">{result.extracted_problem}</p>
      </section>

      <section className="result-card">
        <h2>Step-by-Step Solution</h2>

        <ol className="steps-list">
          {result.step_by_step_solution?.map((step, index) => (
            <li key={index}>{step}</li>
          ))}
        </ol>

        <div className="answer-box">
          <strong>Final Answer:</strong>
          <span>{result.final_answer}</span>
        </div>
      </section>

      {mistake && (
        <section className="result-card">
          <h2>Mistake Analysis</h2>

          {!mistake.has_mistake ? (
            <p className="success-text">
              Great work. No mistake was detected in your solution.
            </p>
          ) : (
            <div className="mistake-box">
              <div>
                <strong>Mistake Step:</strong>
                <p>{mistake.mistake_step}</p>
              </div>

              <div>
                <strong>Explanation:</strong>
                <p>{mistake.mistake_explanation}</p>
              </div>

              <div>
                <strong>Corrected Step:</strong>
                <p>{mistake.corrected_step}</p>
              </div>

              <div>
                <strong>Concept to Review:</strong>
                <p>{mistake.concept_to_review}</p>
              </div>
            </div>
          )}
        </section>
      )}

      <PracticeQuestions questions={result.practice_questions} />
    </div>
  );
}

export default ResultSection;