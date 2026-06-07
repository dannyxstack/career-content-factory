import { countries, occupations } from "./lib/content";

export default function Home() {
  return (
    <main className="page">
      <section className="hero">
        <p className="eyebrow">Career content factory</p>
        <h1>SEO career guides for every country and occupation pair</h1>
        <p>
          Browse structured occupation pages with education pathways, licensing,
          salaries, demand, competition, AI risk, future trends, and related careers.
        </p>
        <div className="hero-actions">
          <a className="button" href="/countries">
            Browse countries
          </a>
          <a className="button secondary" href="/occupations/electrician">
            View Electrician
          </a>
        </div>
      </section>

      <section className="grid-section">
        <div>
          <h2>Countries</h2>
          <div className="link-grid">
            {countries.map((country) => (
              <a key={country.slug} href={`/countries/${country.slug}`}>
                <strong>{country.name}</strong>
                <span>{country.intro}</span>
              </a>
            ))}
          </div>
        </div>

        <div>
          <h2>Occupations</h2>
          <div className="link-grid">
            {occupations.map((occupation) => (
              <a key={occupation.slug} href={`/occupations/${occupation.slug}`}>
                <strong>{occupation.name}</strong>
                <span>{occupation.family}</span>
              </a>
            ))}
          </div>
        </div>
      </section>
    </main>
  );
}

