import AgentCard from "./AgentCard.jsx";

function AgentProgress({ agents, activeIndex }) {
  return (
    <div className="agent-list" aria-live="polite">
      {agents.map((agent, index) => {
        const status =
          index < activeIndex ? "complete" : index === activeIndex ? "active" : "waiting";

        return (
          <AgentCard
            key={agent}
            name={agent}
            number={index + 1}
            status={status}
          />
        );
      })}
    </div>
  );
}

export default AgentProgress;
