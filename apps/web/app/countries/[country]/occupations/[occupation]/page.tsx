import type { Metadata } from "next";
import {
  countries,
  countryOccupationPairs,
  getCountry,
  getOccupation,
  getOccupationProfile,
  occupations,
} from "../../../../lib/content";
import { OccupationDetail } from "../../../../ui/OccupationDetail";

type PageProps = {
  params: Promise<{
    country: string;
    occupation: string;
  }>;
};

export function generateStaticParams() {
  return countryOccupationPairs();
}

export async function generateMetadata({ params }: PageProps): Promise<Metadata> {
  const { country: countrySlug, occupation: occupationSlug } = await params;
  const country = getCountry(countrySlug) ?? countries[0];
  const occupation = getOccupation(occupationSlug) ?? occupations[0];

  return {
    title: `${occupation.name} in ${country.name}: Education, Salary, Demand`,
    description: `Country-specific ${occupation.name} guide for ${country.name}, covering education path, duration, cost, work intensity, suitable audiences, licence requirements, salary, demand, competition, AI risk, and future trends.`,
  };
}

export default async function CountryOccupationPage({ params }: PageProps) {
  const { country: countrySlug, occupation: occupationSlug } = await params;
  const country = getCountry(countrySlug) ?? countries[0];
  const occupation = getOccupation(occupationSlug) ?? occupations[0];
  const profile = getOccupationProfile(country.slug, occupation.slug);

  return (
    <main className="page">
      <OccupationDetail country={country} occupation={occupation} profile={profile} />
    </main>
  );
}
