import { useRef, useState } from "react";
import LandingPage from "./pages/LandingPage.jsx";
import DiscoveryPage from "./pages/DiscoveryPage.jsx";
import ForgePage from "./pages/ForgePage.jsx";
import BlueprintPage from "./pages/BlueprintPage.jsx";
import { generateBlueprint } from "./api/blueprintApi.js";

const initialProject = {
  idea: "",
  discovery: {},
  blueprint: null
};

const initialGeneration = {
  status: "idle",
  error: "",
  blueprint: null,
  attempt: 0
};

function App() {
  const [step, setStep] = useState("landing");
  const [project, setProject] = useState(initialProject);
  const [generation, setGeneration] = useState(initialGeneration);
  const generationIdRef = useRef(0);

  function handleIdeaSubmit(idea) {
    setProject({ ...initialProject, idea });
    setGeneration(initialGeneration);
    setStep("discovery");
  }

  function handleDiscoverySubmit(discovery) {
    const nextProject = {
      ...project,
      discovery
    };

    setProject(nextProject);
    setStep("forge");
    startBlueprintGeneration(nextProject.idea, discovery);
  }

  function startBlueprintGeneration(idea, discovery) {
    const generationId = generationIdRef.current + 1;
    generationIdRef.current = generationId;

    setGeneration((currentGeneration) => ({
      status: "loading",
      error: "",
      blueprint: null,
      attempt: currentGeneration.attempt + 1
    }));

    generateBlueprint({ idea, discovery })
      .then((blueprint) => {
        if (generationId !== generationIdRef.current) {
          return;
        }

        setGeneration((currentGeneration) => ({
          ...currentGeneration,
          status: "success",
          error: "",
          blueprint
        }));
      })
      .catch((error) => {
        if (generationId !== generationIdRef.current) {
          return;
        }

        setGeneration((currentGeneration) => ({
          ...currentGeneration,
          status: "error",
          error:
            error.message ||
            "NorthForge could not generate this blueprint. Please try again."
        }));
      });
  }

  function handleForgeRetry() {
    startBlueprintGeneration(project.idea, project.discovery);
  }

  function handleForgeComplete(blueprint) {
    setProject((currentProject) => ({
      ...currentProject,
      blueprint
    }));
    setStep("blueprint");
  }

  function handleRestart() {
    generationIdRef.current += 1;
    setProject(initialProject);
    setGeneration(initialGeneration);
    setStep("landing");
  }

  if (step === "discovery") {
    return (
      <DiscoveryPage
        idea={project.idea}
        onBack={() => setStep("landing")}
        onSubmit={handleDiscoverySubmit}
        onRestart={handleRestart}
      />
    );
  }

  if (step === "forge") {
    return (
      <ForgePage
        idea={project.idea}
        discovery={project.discovery}
        generation={generation}
        onComplete={handleForgeComplete}
        onRetry={handleForgeRetry}
        onRestart={handleRestart}
      />
    );
  }

  if (step === "blueprint") {
    return (
      <BlueprintPage
        project={project}
        blueprint={project.blueprint}
        onRestart={handleRestart}
      />
    );
  }

  return <LandingPage onSubmit={handleIdeaSubmit} />;
}

export default App;
