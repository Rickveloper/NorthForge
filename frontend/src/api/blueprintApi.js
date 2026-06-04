export async function generateBlueprint({ idea, discovery }) {
  const response = await fetch("/api/generate", {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({
      idea,
      location: discovery.location,
      budget: discovery.budget,
      equipment: discovery.equipment,
      commitment: discovery.commitment,
      experienceLevel: discovery.experienceLevel
    })
  });

  let responseBody = null;
  try {
    responseBody = await response.json();
  } catch {
    responseBody = null;
  }

  if (!response.ok) {
    throw new Error(
      responseBody?.message ||
        "NorthForge could not generate this blueprint. Please try again."
    );
  }

  return responseBody;
}
