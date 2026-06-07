import type { Metadata } from "next";
import { countries, getCountry, occupations } from "../../lib/content";

type PageProps = {
  params: Promise<{
    country: string;
  }>;
};

export function generateStaticParams() {
  return countries.map((country) => ({ country: country.slug }));
}

export async function generateMetadata({ params }: PageProps): Promise<Metadata> {
  const { country: countrySlug } = await params;
  const country = getCountry(countrySlug) ?? countries[0];

  return {
    title: `${country.name} Career Guides | Career Content Factory`,
    description: `Browse occupation guides for ${country.name}, including education, licensing, salary, and demand signals.`,
  };
}

export default async function CountryPage({ params }: PageProps) {
  const { country: countrySlug } = await params;
  const country = getCountry(countrySlug) ?? countries[0];

  return (
    <main className="page">
      <section className="page-header">
        <p className="eyebrow">{country.code} · {country.locale}</p>
        <h1>{country.name} career guides</h1>
        <p>{country.intro}</p>
      </section>

      <section>
        <h2>Popular occupations in {country.name}</h2>
        <div className="card-grid">
          {occupations.map((occupation) => (
            <a
              className="list-card"
              key={occupation.slug}
              href={`/countries/${country.slug}/occupations/${occupation.slug}`}
            >
              <span className="meta">{occupation.family}</span>
              <strong>{occupation.name}</strong>
              <span>{occupation.summary}</span>
            </a>
          ))}
        </div>
      </section>
    </main>
  );
}

