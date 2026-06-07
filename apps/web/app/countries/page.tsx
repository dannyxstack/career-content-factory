import type { Metadata } from "next";
import { countries } from "../lib/content";

export const metadata: Metadata = {
  title: "Countries | Career Content Factory",
  description: "Browse country-specific career guides and occupation pathways.",
};

export default function CountriesPage() {
  return (
    <main className="page">
      <section className="page-header">
        <p className="eyebrow">Countries</p>
        <h1>Career guides by country</h1>
        <p>
          Compare occupation pathways across local education systems, licensing rules,
          salaries, and labour market signals.
        </p>
      </section>

      <section className="card-grid">
        {countries.map((country) => (
          <a className="list-card" key={country.slug} href={`/countries/${country.slug}`}>
            <span className="meta">{country.code} · {country.locale}</span>
            <strong>{country.name}</strong>
            <span>{country.intro}</span>
          </a>
        ))}
      </section>
    </main>
  );
}

