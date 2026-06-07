import type { Country, Occupation, OccupationProfile } from "../lib/content";
import { getOccupationProfile } from "../lib/content";

type OccupationDetailProps = {
  country?: Country;
  occupation: Occupation;
  profile?: OccupationProfile;
};

export function OccupationDetail({ country, occupation, profile }: OccupationDetailProps) {
  const resolvedProfile = profile ?? getOccupationProfile(country?.slug ?? "global", occupation.slug);
  const title = country
    ? `${occupation.name} in ${country.name}`
    : `${occupation.name} career guide`;

  return (
    <>
      <section className="page-header">
        <p className="eyebrow">{country ? `${country.code} / ${occupation.family}` : occupation.family}</p>
        <h1>{title}</h1>
        <p>{occupation.summary}</p>
      </section>

      <section className="metric-grid" aria-label={`${occupation.name} career facts`}>
        <Fact label="Duration" value={resolvedProfile.duration} />
        <Fact label="Work intensity" value={occupation.workIntensity} />
        <Fact label="Cost" value={resolvedProfile.cost} />
        <Fact label="Salary" value={resolvedProfile.salary} />
        <Fact label="Demand" value={resolvedProfile.demand} tone="positive" />
        <Fact label="Competition" value={resolvedProfile.competition} />
        <Fact label="AI replacement risk" value={resolvedProfile.aiReplacementRisk} tone="caution" />
      </section>

      <section className="content-layout">
        <article className="article">
          <h2>Education path</h2>
          <ol>
            {resolvedProfile.educationPath.map((step) => (
              <li key={step}>{step}</li>
            ))}
          </ol>

          <h2>License requirements</h2>
          <p>{resolvedProfile.licenseRequirements}</p>

          <h2>Future trend</h2>
          <p>{resolvedProfile.futureTrend}</p>

          <h2>Suitable for</h2>
          <ul>
            {occupation.suitableFor.map((person) => (
              <li key={person}>{person}</li>
            ))}
          </ul>

          <h2>Typical duties</h2>
          <ul>
            {occupation.tasks.map((task) => (
              <li key={task}>{task}</li>
            ))}
          </ul>
        </article>

        <aside className="side-panel">
          <h2>Related occupations</h2>
          <div className="pill-grid compact">
            {occupation.relatedOccupations.map((related) => (
              <span key={related}>{titleCase(related)}</span>
            ))}
          </div>
        </aside>
      </section>
    </>
  );
}

function Fact({
  label,
  value,
  tone,
}: {
  label: string;
  value: string;
  tone?: "positive" | "caution";
}) {
  return (
    <div className={`metric ${tone ?? ""}`}>
      <span>{label}</span>
      <strong>{value}</strong>
    </div>
  );
}

function titleCase(value: string) {
  return value
    .split("-")
    .map((word) => word.charAt(0).toUpperCase() + word.slice(1))
    .join(" ");
}

