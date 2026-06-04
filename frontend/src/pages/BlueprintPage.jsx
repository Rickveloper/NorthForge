import { useEffect, useMemo, useRef, useState } from "react";
import Layout from "../components/Layout.jsx";

const blueprintSections = [
  { id: "score", label: "Score" },
  { id: "budget", label: "Budget" },
  { id: "pricing", label: "Pricing" },
  { id: "customers", label: "Customers" },
  { id: "launch", label: "Launch" },
  { id: "risks", label: "Risks" },
  { id: "personalization", label: "Personalization" }
];

function BlueprintPage({ project, blueprint, onRestart }) {
  const title = blueprint.businessTitle || project.idea;
  const sectionRefs = useRef({});
  const [activeSection, setActiveSection] = useState(blueprintSections[0].id);
  const [visibleSections, setVisibleSections] = useState(() => new Set());

  useEffect(() => {
    const sectionElements = Object.entries(sectionRefs.current)
      .map(([id, element]) => ({ id, element }))
      .filter(({ element }) => element);

    if (!sectionElements.length) {
      return undefined;
    }

    if (!("IntersectionObserver" in window)) {
      setVisibleSections(new Set(sectionElements.map(({ id }) => id)));
      return undefined;
    }

    const revealObserver = new IntersectionObserver(
      (entries) => {
        setVisibleSections((currentSections) => {
          const nextSections = new Set(currentSections);

          entries.forEach((entry) => {
            if (entry.isIntersecting) {
              nextSections.add(entry.target.id);
            }
          });

          return nextSections;
        });
      },
      {
        rootMargin: "0px 0px -12% 0px",
        threshold: 0.14
      }
    );

    const activeObserver = new IntersectionObserver(
      (entries) => {
        const visibleEntry = entries
          .filter((entry) => entry.isIntersecting)
          .sort((first, second) => second.intersectionRatio - first.intersectionRatio)[0];

        if (visibleEntry?.target.id) {
          setActiveSection(visibleEntry.target.id);
        }
      },
      {
        rootMargin: "-22% 0px -55% 0px",
        threshold: [0.1, 0.25, 0.5, 0.75]
      }
    );

    sectionElements.forEach(({ element }) => {
      revealObserver.observe(element);
      activeObserver.observe(element);
    });

    return () => {
      revealObserver.disconnect();
      activeObserver.disconnect();
    };
  }, []);

  const visibleSectionClassNames = useMemo(() => {
    return blueprintSections.reduce((classNames, section) => {
      classNames[section.id] = visibleSections.has(section.id)
        ? "dashboard-section is-visible"
        : "dashboard-section";
      return classNames;
    }, {});
  }, [visibleSections]);

  function handleSectionNavClick(event, sectionId) {
    const targetSection = sectionRefs.current[sectionId];

    if (!targetSection) {
      return;
    }

    event.preventDefault();
    targetSection.focus({ preventScroll: true });
    setActiveSection(sectionId);

    const prefersReducedMotion = window.matchMedia(
      "(prefers-reduced-motion: reduce)"
    ).matches;

    window.history.pushState(null, "", `#${sectionId}`);
    window.scrollTo({
      top: getComfortableScrollTop(targetSection),
      behavior: prefersReducedMotion ? "auto" : "smooth"
    });
  }

  return (
    <Layout stepLabel="Blueprint results" onRestart={onRestart}>
      <main className="blueprint-dashboard">
        <section className="blueprint-hero">
          <div>
            <p className="eyebrow">Premium launch blueprint</p>
            <h2>{title}</h2>
            <p className="lead">{blueprint.summary}</p>
          </div>
          <div className="hero-verdict">
            <span className="verdict-label">Recommended path</span>
            <strong>{blueprint.opportunityScore.label}</strong>
            <p>{blueprint.opportunityScore.verdict}</p>
          </div>
        </section>

        <section className="context-strip" aria-label="Blueprint inputs">
          {blueprint.context.map((item) => (
            <div className="context-item" key={item.label}>
              <span>{item.label}</span>
              <strong>{item.value}</strong>
            </div>
          ))}
        </section>

        <section className="metric-grid" aria-label="Blueprint metrics">
          {blueprint.metrics.map((metric) => (
            <article className="metric-card" key={metric.label}>
              <span>{metric.label}</span>
              <strong>{metric.value}</strong>
              <p>{metric.detail}</p>
            </article>
          ))}
        </section>

        <section className="blueprint-layout">
          <aside className="command-panel">
            <ScoreDial score={blueprint.opportunityScore.score} />
            <nav className="section-nav" aria-label="Blueprint sections">
              {blueprintSections.map((section) => (
                <a
                  className={section.id === activeSection ? "is-active" : undefined}
                  href={`#${section.id}`}
                  key={section.id}
                  onClick={(event) => handleSectionNavClick(event, section.id)}
                >
                  <span aria-hidden="true" />
                  {section.label}
                </a>
              ))}
            </nav>
            <div className="command-block">
              <p className="eyebrow">Best first niche</p>
              <h3>{blueprint.recommendation.title}</h3>
              <p>{blueprint.recommendation.text}</p>
            </div>
            <div className="command-block">
              <p className="eyebrow">Next actions</p>
              <div className="action-stack">
                {blueprint.actionItems.map((item) => (
                  <div className="action-item" key={item.label}>
                    <span>{item.status}</span>
                    <strong>{item.label}</strong>
                  </div>
                ))}
              </div>
            </div>
          </aside>

          <div className="blueprint-content">
            <DashboardSection
              className={visibleSectionClassNames.score}
              eyebrow="Score breakdown"
              id="score"
              refCallback={(element) => {
                sectionRefs.current.score = element;
              }}
              title="Why this opportunity scores 82"
              description="Each score ties the recommendation back to local demand, budget fit, speed to revenue, pricing power, and beginner risk."
            >
              <div className="score-breakdown">
                {blueprint.opportunityScore.breakdown.map((item) => (
                  <ProgressRow
                    key={item.label}
                    label={item.label}
                    score={item.score}
                    max={item.max}
                    reason={item.reason}
                  />
                ))}
              </div>
            </DashboardSection>

            <DashboardSection
              className={visibleSectionClassNames.budget}
              eyebrow="Startup budget"
              id="budget"
              refCallback={(element) => {
                sectionRefs.current.budget = element;
              }}
              title="Spend the $750 where it reduces risk"
              description={`Keep ${formatCurrency(
                blueprint.budgetPlan.reserve
              )} unspent for fuel, replacement parts, and first-job mistakes.`}
            >
              <div className="budget-table">
                {blueprint.budgetPlan.items.map((item) => (
                  <div className="budget-row" key={item.item}>
                    <div>
                      <strong>{item.item}</strong>
                      <p>{item.reason}</p>
                    </div>
                    <span>{item.priority}</span>
                    <strong>{item.cost}</strong>
                  </div>
                ))}
              </div>
              <div className="avoid-list">
                <span>Do not buy yet</span>
                {blueprint.budgetPlan.dontBuyYet.map((item) => (
                  <strong key={item}>{item}</strong>
                ))}
              </div>
            </DashboardSection>

            <DashboardSection
              className={visibleSectionClassNames.pricing}
              eyebrow="Pricing"
              id="pricing"
              refCallback={(element) => {
                sectionRefs.current.pricing = element;
              }}
              title="Three packages that are easy to quote"
              description="Fixed packages help a beginner sell confidently without underpricing setup, travel, and cleanup time."
            >
              <div className="pricing-grid">
                {blueprint.pricingPackages.map((pricingPackage) => (
                  <article className="pricing-card" key={pricingPackage.name}>
                    <span>{pricingPackage.bestFor}</span>
                    <h3>{pricingPackage.name}</h3>
                    <strong className="package-price">{pricingPackage.price}</strong>
                    <ul>
                      {pricingPackage.includes.map((item) => (
                        <li key={item}>{item}</li>
                      ))}
                    </ul>
                    <p>{pricingPackage.rule}</p>
                  </article>
                ))}
              </div>
            </DashboardSection>

            <DashboardSection
              className={visibleSectionClassNames.customers}
              eyebrow="Customer acquisition"
              id="customers"
              refCallback={(element) => {
                sectionRefs.current.customers = element;
              }}
              title={blueprint.customerPlan.target}
              description={`Revenue target: ${blueprint.customerPlan.expectedRevenue}. Start with proof, then turn each job into neighborhood visibility.`}
            >
              <div className="customer-steps">
                {blueprint.customerPlan.steps.map((step) => (
                  <article className="customer-step" key={step.range}>
                    <span>Customers {step.range}</span>
                    <h3>{step.title}</h3>
                    <p>{step.action}</p>
                    <strong>{step.outcome}</strong>
                  </article>
                ))}
              </div>
              <div className="script-box">
                <span>Outreach script</span>
                <p>{blueprint.customerPlan.script}</p>
              </div>
            </DashboardSection>

            <DashboardSection
              className={visibleSectionClassNames.launch}
              eyebrow="7-day launch plan"
              id="launch"
              refCallback={(element) => {
                sectionRefs.current.launch = element;
              }}
              title="A one-week path to first paid jobs"
              description="This plan is built for part-time execution and assumes nights plus one weekend block."
            >
              <div className="launch-timeline">
                {blueprint.launchPlan.map((day, index) => (
                  <article className="timeline-item" key={day.day}>
                    <div className="timeline-marker">{index + 1}</div>
                    <div>
                      <span>{day.day}</span>
                      <h3>{day.title}</h3>
                      <ul>
                        {day.actions.map((action) => (
                          <li key={action}>{action}</li>
                        ))}
                      </ul>
                    </div>
                  </article>
                ))}
              </div>
            </DashboardSection>

            <DashboardSection
              className={visibleSectionClassNames.risks}
              eyebrow="Risk controls"
              id="risks"
              refCallback={(element) => {
                sectionRefs.current.risks = element;
              }}
              title="Mistakes to avoid before you upgrade"
              description="The fastest way to protect the business is to reject jobs your equipment and experience do not support yet."
            >
              <div className="risk-grid">
                {blueprint.risks.map((risk) => (
                  <article className="risk-card" key={risk.title}>
                    <span>{risk.impact} impact</span>
                    <h3>{risk.title}</h3>
                    <p>{risk.guidance}</p>
                  </article>
                ))}
              </div>
            </DashboardSection>

            <DashboardSection
              className={visibleSectionClassNames.personalization}
              eyebrow="Personalization"
              id="personalization"
              refCallback={(element) => {
                sectionRefs.current.personalization = element;
              }}
              title="Recommendations tied to this founder"
              description="These are the rules NorthForge should make visible so the user knows the plan was built from their inputs."
            >
              <div className="recommendation-list">
                {blueprint.personalizedRecommendations.map((recommendation) => (
                  <div className="recommendation-row" key={recommendation}>
                    <span aria-hidden="true" />
                    <p>{recommendation}</p>
                  </div>
                ))}
              </div>
            </DashboardSection>
          </div>
        </section>
      </main>
    </Layout>
  );
}

function DashboardSection({
  children,
  className = "dashboard-section",
  description,
  eyebrow,
  id,
  refCallback,
  title
}) {
  return (
    <section className={className} id={id} ref={refCallback} tabIndex="-1">
      <div className="section-heading">
        <p className="eyebrow">{eyebrow}</p>
        <h3>{title}</h3>
        <p>{description}</p>
      </div>
      {children}
    </section>
  );
}

function ScoreDial({ score }) {
  const dialRef = useRef(null);
  const [hasAnimated, setHasAnimated] = useState(false);
  const [displayScore, setDisplayScore] = useState(0);

  useEffect(() => {
    if (typeof window === "undefined") {
      return undefined;
    }

    const prefersReducedMotion = window.matchMedia(
      "(prefers-reduced-motion: reduce)"
    ).matches;

    if (prefersReducedMotion || !("IntersectionObserver" in window)) {
      setHasAnimated(true);
      setDisplayScore(score);
      return undefined;
    }

    const dialElement = dialRef.current;
    if (!dialElement) {
      return undefined;
    }

    const observer = new IntersectionObserver(
      ([entry]) => {
        if (entry.isIntersecting) {
          setHasAnimated(true);
          observer.disconnect();
        }
      },
      { threshold: 0.55 }
    );

    observer.observe(dialElement);

    return () => observer.disconnect();
  }, [score]);

  useEffect(() => {
    if (!hasAnimated) {
      return undefined;
    }

    const prefersReducedMotion = window.matchMedia(
      "(prefers-reduced-motion: reduce)"
    ).matches;

    if (prefersReducedMotion) {
      setDisplayScore(score);
      return undefined;
    }

    let animationFrame = 0;
    const duration = 1500;
    const startTime = performance.now();

    function animateScore(currentTime) {
      const elapsed = currentTime - startTime;
      const progress = Math.min(elapsed / duration, 1);
      const easedProgress = easeInOutCubic(progress);

      setDisplayScore(Math.round(score * easedProgress));

      if (progress < 1) {
        animationFrame = requestAnimationFrame(animateScore);
      }
    }

    animationFrame = requestAnimationFrame(animateScore);

    return () => cancelAnimationFrame(animationFrame);
  }, [hasAnimated, score]);

  return (
    <div className="score-dial-card">
      <div
        className={`score-dial${hasAnimated ? " is-animated" : ""}`}
        ref={dialRef}
        role="img"
        aria-label={`Opportunity score ${score} out of 100`}
        style={{ "--score": `${displayScore}%` }}
      >
        <span>{displayScore}</span>
      </div>
      <p>Opportunity score</p>
      <strong>Launchable with focus</strong>
    </div>
  );
}

function ProgressRow({ label, score, max, reason }) {
  const percentage = Math.round((score / max) * 100);

  return (
    <article className="progress-row">
      <div className="progress-copy">
        <strong>{label}</strong>
        <span>
          {score}/{max}
        </span>
      </div>
      <div
        className="progress-track"
        role="progressbar"
        aria-label={label}
        aria-valuenow={score}
        aria-valuemin="0"
        aria-valuemax={max}
      >
        <div style={{ width: `${percentage}%` }} />
      </div>
      <p>{reason}</p>
    </article>
  );
}

function getComfortableScrollTop(targetSection) {
  const isNarrowViewport = window.matchMedia("(max-width: 1080px)").matches;
  const topOffset = isNarrowViewport ? 92 : 44;
  const targetRect = targetSection.getBoundingClientRect();
  const targetTop = targetRect.top + window.scrollY;
  const readableHeight = window.innerHeight - topOffset;

  if (targetRect.height < readableHeight * 0.72) {
    return Math.max(targetTop - topOffset - (readableHeight - targetRect.height) / 2, 0);
  }

  return Math.max(targetTop - topOffset, 0);
}

function easeInOutCubic(progress) {
  if (progress < 0.5) {
    return 4 * progress ** 3;
  }

  return 1 - (-2 * progress + 2) ** 3 / 2;
}

function formatCurrency(value) {
  return new Intl.NumberFormat("en-US", {
    style: "currency",
    currency: "USD",
    maximumFractionDigits: 0
  }).format(value);
}

export default BlueprintPage;
