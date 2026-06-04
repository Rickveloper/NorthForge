import Layout from "../components/Layout.jsx";
import DiscoveryForm from "../components/DiscoveryForm.jsx";

function DiscoveryPage({ idea, onBack, onSubmit, onRestart }) {
  return (
    <Layout stepLabel="Discovery" onRestart={onRestart}>
      <main className="page-grid">
        <section className="page-copy">
          <p className="eyebrow">Discovery</p>
          <h2>Shape the plan around the real constraints.</h2>
          <p className="lead">
            Idea: <strong>{idea}</strong>
          </p>
        </section>
        <section className="panel">
          <DiscoveryForm onBack={onBack} onSubmit={onSubmit} />
        </section>
      </main>
    </Layout>
  );
}

export default DiscoveryPage;
