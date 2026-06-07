import type { Metadata } from "next";
import { countries, getOccupation, occupations } from "../../lib/content";
import { OccupationDetail } from "../../ui/OccupationDetail";

type PageProps = {
  params: Promise<{
    occupation: string;
  }>;
};

export function generateStaticParams() {
  return occupations.map((occupation) => ({ occupation: occupation.slug }));
}

export async function generateMetadata({ params }: PageProps): Promise<Metadata> {
  const { occupation: occupationSlug } = await params;
  const occupation = getOccupation(occupationSlug) ?? occupations[0];

  return {
    title: `${occupation.name} Career Guide | Career Content Factory`,
    description: `Education path, duration, cost, work intensity, suitable audiences, licensing, salary, demand, competition, AI risk, and future trend for ${occupation.name}.`,
  };
}

export default async function OccupationPage({ params }: PageProps) {
  const { occupation: occupationSlug } = await params;
  const occupation = getOccupation(occupationSlug) ?? occupations[0];

  return (
    <main className="page">
      <OccupationDetail occupation={occupation} />

      <section>
        <h2>Country-specific versions</h2>
        <div className="pill-grid">
          {countries.map((country) => (
            <a key={country.slug} href={`/countries/${country.slug}/occupations/${occupation.slug}`}>
              {country.name}
            </a>
          ))}
        </div>
      </section>
    </main>
  );
}
