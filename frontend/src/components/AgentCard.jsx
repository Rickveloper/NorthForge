const labels = {
  waiting: "Waiting",
  active: "Working",
  complete: "Complete"
};

function AgentCard({ name, number, status }) {
  return (
    <article className={`agent-card is-${status}`}>
      <div className="agent-index">{number}</div>
      <div>
        <h3>{name}</h3>
        <p className="muted">Preparing this section of the launch plan.</p>
      </div>
      <span className="agent-status">{labels[status]}</span>
    </article>
  );
}

export default AgentCard;
