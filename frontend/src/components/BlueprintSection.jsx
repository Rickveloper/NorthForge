function BlueprintSection({ title, items }) {
  return (
    <section className="panel blueprint-section">
      <h3>{title}</h3>
      <ul>
        {items.map((item) => (
          <li key={item}>{item}</li>
        ))}
      </ul>
    </section>
  );
}

export default BlueprintSection;
