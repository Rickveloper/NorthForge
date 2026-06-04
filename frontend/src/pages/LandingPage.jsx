import Layout from "../components/Layout.jsx";
import IdeaForm from "../components/IdeaForm.jsx";

function LandingPage({ onSubmit }) {
  return (
    <Layout stepLabel="Business idea">
      <main className="page-grid">
        <section className="page-copy">
          <p className="eyebrow">Forge your first dollar</p>
          <h1>Turn a practical skill into a launch plan.</h1>
          <p className="lead">
            NorthForge creates a focused business blueprint for local service
            businesses, starting with the idea you already have.
          </p>
        </section>
        <section className="panel">
          <IdeaForm onSubmit={onSubmit} />
        </section>
      </main>
    </Layout>
  );
}

export default LandingPage;
