import { useState } from "react";

const initialValues = {
  location: "",
  budget: "",
  equipment: "",
  commitment: "part-time",
  experienceLevel: "beginner"
};

function DiscoveryForm({ onBack, onSubmit }) {
  const [values, setValues] = useState(initialValues);

  function updateField(field, value) {
    setValues((currentValues) => ({
      ...currentValues,
      [field]: value
    }));
  }

  function handleSubmit(event) {
    event.preventDefault();
    onSubmit(values);
  }

  return (
    <form className="form-stack" onSubmit={handleSubmit}>
      <div className="field">
        <label htmlFor="location">Location</label>
        <input
          id="location"
          value={values.location}
          onChange={(event) => updateField("location", event.target.value)}
          placeholder="Columbus, Ohio"
        />
      </div>
      <div className="field">
        <label htmlFor="budget">Startup budget</label>
        <input
          id="budget"
          value={values.budget}
          onChange={(event) => updateField("budget", event.target.value)}
          placeholder="$750"
        />
      </div>
      <div className="field">
        <label htmlFor="equipment">Existing equipment</label>
        <textarea
          id="equipment"
          value={values.equipment}
          onChange={(event) => updateField("equipment", event.target.value)}
          placeholder="Basic pressure washer, truck, extension cord"
        />
      </div>
      <div className="field">
        <label htmlFor="commitment">Time commitment</label>
        <select
          id="commitment"
          value={values.commitment}
          onChange={(event) => updateField("commitment", event.target.value)}
        >
          <option value="part-time">Part-time</option>
          <option value="full-time">Full-time</option>
        </select>
      </div>
      <div className="field">
        <label htmlFor="experienceLevel">Experience level</label>
        <select
          id="experienceLevel"
          value={values.experienceLevel}
          onChange={(event) => updateField("experienceLevel", event.target.value)}
        >
          <option value="beginner">Beginner</option>
          <option value="some-experience">Some experience</option>
          <option value="experienced">Experienced</option>
        </select>
      </div>
      <div className="button-row">
        <button className="secondary-button" type="button" onClick={onBack}>
          Back
        </button>
        <button className="primary-button" type="submit">
          Forge blueprint
        </button>
      </div>
    </form>
  );
}

export default DiscoveryForm;
