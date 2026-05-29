function StudentSolutionBox({ studentSolution, setStudentSolution }) {
  return (
    <section className="card">
      <h2>2. Add Your Solution</h2>
      <p className="helper-text">
        Optional: type your attempted solution so the app can detect mistakes.
      </p>

      <textarea
        value={studentSolution}
        onChange={(event) => setStudentSolution(event.target.value)}
        placeholder={`Example:
2x + 5 = 15
2x = 15 + 5
2x = 20
x = 10`}
      />
    </section>
  );
}

export default StudentSolutionBox;