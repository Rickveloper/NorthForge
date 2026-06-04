function Layout({ children, stepLabel, onRestart }) {
  return (
    <div className="app-shell">
      <header className="topbar">
        <div className="brand" aria-label="NorthForge">
          <span className="brand-mark">N</span>
          <span>NorthForge</span>
          <span className="step-label">{stepLabel}</span>
        </div>
        {onRestart ? (
          <button className="restart-button" type="button" onClick={onRestart}>
            Start over
          </button>
        ) : null}
      </header>
      {children}
    </div>
  );
}

export default Layout;
