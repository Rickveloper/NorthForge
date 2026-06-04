function OpportunityScore({ score }) {
  return (
    <aside className="panel score-card">
      <p className="eyebrow">Opportunity score</p>
      <div className="score-number">{score}</div>
      <p className="muted">
        Early estimate based on demand, startup cost, speed to first customer,
        and pricing potential.
      </p>
    </aside>
  );
}

export default OpportunityScore;
