import { useState } from "react";

function IdeaForm({ onSubmit }) {
  const [idea, setIdea] = useState("I want to start a pressure washing business.");

  function handleSubmit(event) {
    event.preventDefault();

    const trimmedIdea = idea.trim();
    if (!trimmedIdea) {
      return;
    }

    onSubmit(trimmedIdea);
  }

  return (
    <form className="form-stack" onSubmit={handleSubmit}>
      <div className="field">
        <label htmlFor="idea">What service business do you want to start?</label>
        <textarea
          id="idea"
          value={idea}
          onChange={(event) => setIdea(event.target.value)}
          placeholder="I want to start a mobile detailing business."
        />
      </div>
      <button className="primary-button" type="submit">
        Start blueprint
      </button>
    </form>
  );
}

export default IdeaForm;
