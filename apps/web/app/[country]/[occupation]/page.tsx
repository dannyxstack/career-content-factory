import { getCountry, getOccupation } from "../../lib/content";

type PageProps = {
  params: Promise<{
    country: string;
    occupation: string;
  }>;
};

export async function generateMetadata({ params }: PageProps) {
  const resolvedParams = await params;
  const country = findCountry(resolvedParams.country);
  const occupation = findOccupation(resolvedParams.occupation);

  return {
    title: `${occupation.name} in ${country.name}`,
    description: `Career guide for ${occupation.name} roles in ${country.name}.`,
  };
}

export default async function OccupationPage({ params }: PageProps) {
  const resolvedParams = await params;
  const country = findCountry(resolvedParams.country);
  const occupation = findOccupation(resolvedParams.occupation);

  return (
    <main className="page">
      <section className="page-header">
        <p className="eyebrow">Moved</p>
        <h1>{occupation.name} in {country.name}</h1>
        <p>
          This legacy URL is kept for compatibility. The SEO page now lives at{" "}
          <a className="inline-link" href={`/countries/${country.slug}/occupations/${occupation.slug}`}>
            /countries/{country.slug}/occupations/{occupation.slug}
          </a>
          .
        </p>
      </section>
    </main>
  );
}

function findCountry(slug: string) {
  return getCountry(slug) ?? getCountry("australia")!;
}

function findOccupation(slug: string) {
  return getOccupation(slug) ?? getOccupation("electrician")!;
}
