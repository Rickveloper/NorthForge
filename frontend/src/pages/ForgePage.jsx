import { useEffect, useState } from "react";
import Layout from "../components/Layout.jsx";
import AgentProgress from "../components/AgentProgress.jsx";

const agents = [
  "Opportunity Analyst",
  "Startup Planner",
  "Pricing Specialist",
  "Marketing Specialist",
  "Launch Coach"
];

function ForgePage({ idea, discovery, generation, onComplete, onRestart, onRetry }) {
  const [activeIndex, setActiveIndex] = useState(0);

  useEffect(() => {
    setActiveIndex(0);
  }, [generation.attempt]);

  useEffect(() => {
    if (generation.status === "error") {
      return undefined;
    }

    if (activeIndex >= agents.length) {
      return undefined;
    }

    const timer = window.setTimeout(() => {
      setActiveIndex((currentIndex) => currentIndex + 1);
    }, 850);

    return () => window.clearTimeout(timer);
  }, [activeIndex, generation.status]);

  useEffect(() => {
    if (activeIndex >= agents.length) {
      if (generation.status !== "success" || !generation.blueprint) {
        return undefined;
      }

      const completeTimer = window.setTimeout(() => {
        onComplete(generation.blueprint);
      }, 500);
      return () => window.clearTimeout(completeTimer);
    }

    return undefined;
  }, [activeIndex, generation.blueprint, generation.status, onComplete]);

  const isWaitingForBlueprint =
    generation.status === "loading" && activeIndex >= agents.length;

  return (
    <Layout stepLabel="Forge process" onRestart={onRestart}>
      <main className="page-grid">
        <section className="page-copy">
          <p className="eyebrow">Forge process</p>
          <h2>Your blueprint is being assembled.</h2>
          <p className="lead">
            NorthForge is turning <strong>{idea}</strong> into a practical launch
            plan for {discovery.location || "your local market"}.
          </p>
        </section>
        <section className="panel">
          <AgentProgress agents={agents} activeIndex={activeIndex} />
          {generation.status === "error" ? (
            <div className="forge-error">
              <h3>Blueprint generation paused</h3>
              <p>{generation.error}</p>
              <button className="primary-button" type="button" onClick={onRetry}>
                Try again
              </button>
            </div>
          ) : (
            <p className="forge-status">
              {isWaitingForBlueprint
                ? "Finalizing your blueprint..."
                : "Coordinating the launch plan..."}
            </p>
          )}
        </section>
      </main>
    </Layout>
  );
}

export default ForgePage;
