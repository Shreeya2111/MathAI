function PracticeQuestions({ questions }) {
  if (!questions || questions.length === 0) return null;

  return (
    <section className="result-card">
      <h2>Similar Practice Questions</h2>

      <div className="practice-list">
        {questions.map((item, index) => (
          <div className="practice-card" key={index}>
            <h3>Question {index + 1}</h3>
            <p>{item.question}</p>

            <div className="mini-section">
              <strong>Hint:</strong>
              <span>{item.hint}</span>
            </div>

            <div className="mini-section">
              <strong>Answer:</strong>
              <span>{item.answer}</span>
            </div>
          </div>
        ))}
      </div>
    </section>
  );
}

export default PracticeQuestions;