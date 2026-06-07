export type Country = {
  slug: string;
  code: string;
  name: string;
  locale: string;
  currency: string;
  intro: string;
};

export type Occupation = {
  slug: string;
  name: string;
  family: string;
  summary: string;
  workIntensity: string;
  suitableFor: string[];
  tasks: string[];
  relatedOccupations: string[];
  defaultProfile: OccupationProfile;
};

export type OccupationProfile = {
  educationPath: string[];
  duration: string;
  cost: string;
  licenseRequirements: string;
  salary: string;
  demand: "Low" | "Moderate" | "High" | "Very high";
  competition: "Low" | "Moderate" | "High";
  aiReplacementRisk: "Low" | "Moderate" | "High";
  futureTrend: string;
};

export const countries: Country[] = [
  {
    slug: "australia",
    code: "AU",
    name: "Australia",
    locale: "en-AU",
    currency: "AUD",
    intro: "Career guides with Australian training, licensing, salary, and labour market context.",
  },
  {
    slug: "canada",
    code: "CA",
    name: "Canada",
    locale: "en-CA",
    currency: "CAD",
    intro: "Occupation profiles mapped to Canadian education, provincial rules, and NOC-style research.",
  },
  {
    slug: "united-states",
    code: "US",
    name: "United States",
    locale: "en-US",
    currency: "USD",
    intro: "US career content with state licensing caveats, BLS-style research, and local salary checks.",
  },
  {
    slug: "united-kingdom",
    code: "UK",
    name: "United Kingdom",
    locale: "en-GB",
    currency: "GBP",
    intro: "UK occupation pages built around training pathways, apprenticeships, and job outlook.",
  },
  {
    slug: "germany",
    code: "DE",
    name: "Germany",
    locale: "de-DE",
    currency: "EUR",
    intro: "Germany-focused career profiles with Ausbildung, recognition, and labour market notes.",
  },
  {
    slug: "france",
    code: "FR",
    name: "France",
    locale: "fr-FR",
    currency: "EUR",
    intro: "France-specific occupation guides covering training routes, salary checks, and demand signals.",
  },
];

const electricianProfile: OccupationProfile = {
  educationPath: [
    "Complete secondary school or equivalent practical preparation.",
    "Apply for an electrical apprenticeship with an employer or training provider.",
    "Complete vocational electrical training while building supervised work hours.",
    "Apply for the relevant licence or registration before independent electrical work.",
  ],
  duration: "Usually 4 years for an apprenticeship pathway.",
  cost: "Varies by state, provider, subsidies, tools, and employer arrangements. Apprentices often earn while training.",
  licenseRequirements:
    "Electrical work is licensed. Requirements vary by jurisdiction, so candidates must check the local regulator before working independently.",
  salary:
    "Use local currency and current official sources before publishing exact figures. Apprentice, newly licensed, and experienced earnings differ strongly.",
  demand: "High",
  competition: "Moderate",
  aiReplacementRisk: "Low",
  futureTrend:
    "Demand is supported by construction, maintenance, renewable energy, batteries, and EV charging infrastructure.",
};

const nurseProfile: OccupationProfile = {
  educationPath: [
    "Complete an approved nursing qualification.",
    "Build supervised clinical placement experience.",
    "Meet registration, background check, and continuing practice requirements.",
  ],
  duration: "Usually 2-4 years depending on nursing level and country.",
  cost: "Varies by degree level, public funding, placement costs, and licensing fees.",
  licenseRequirements: "Nursing is regulated. Registration requirements must be checked with the relevant national or regional board.",
  salary: "Salary varies by role, region, seniority, shift patterns, and public or private employer.",
  demand: "Very high",
  competition: "Moderate",
  aiReplacementRisk: "Low",
  futureTrend: "Ageing populations and healthcare demand support long-term need for qualified nurses.",
};

const developerProfile: OccupationProfile = {
  educationPath: [
    "Build programming foundations through a degree, diploma, bootcamp, or self-directed portfolio.",
    "Create projects that demonstrate practical software development ability.",
    "Learn version control, testing, deployment, and collaboration workflows.",
  ],
  duration: "6 months to 4 years depending on pathway and starting skill level.",
  cost: "Ranges from low-cost self-study to higher-cost university or bootcamp routes.",
  licenseRequirements: "Usually not licensed, though some defence, finance, or safety-critical roles may require checks or credentials.",
  salary: "Salary varies widely by stack, seniority, company size, city, and remote work options.",
  demand: "High",
  competition: "High",
  aiReplacementRisk: "Moderate",
  futureTrend: "AI tools are changing workflows, increasing demand for engineers who can design, verify, and maintain reliable systems.",
};

export const occupations: Occupation[] = [
  {
    slug: "electrician",
    name: "Electrician",
    family: "Skilled Trades",
    summary: "Electricians install, test, maintain, and repair electrical systems in homes, businesses, and infrastructure.",
    workIntensity:
      "High physical intensity with regular site work, standing, lifting, tool use, confined spaces, and strict safety focus.",
    suitableFor: [
      "Hands-on problem solvers",
      "People who like practical training",
      "Safety-minded workers",
      "People comfortable with site work and tools",
    ],
    tasks: ["Install wiring and switchboards", "Inspect systems", "Repair faults", "Follow electrical safety codes"],
    relatedOccupations: ["solar-installer", "hvac-technician", "maintenance-technician"],
    defaultProfile: electricianProfile,
  },
  {
    slug: "nurse",
    name: "Nurse",
    family: "Healthcare",
    summary: "Nurses assess patients, coordinate care, administer medication, and support health outcomes.",
    workIntensity:
      "High emotional and physical intensity, often involving long shifts, patient care pressure, and constant prioritisation.",
    suitableFor: [
      "Calm communicators",
      "People who want direct patient impact",
      "Resilient team workers",
      "People comfortable with regulated clinical practice",
    ],
    tasks: ["Assess patients", "Administer medicine", "Coordinate care", "Document outcomes"],
    relatedOccupations: ["aged-care-worker", "paramedic", "medical-assistant"],
    defaultProfile: nurseProfile,
  },
  {
    slug: "software-developer",
    name: "Software Developer",
    family: "Technology",
    summary: "Software developers design, build, test, and maintain applications and digital systems.",
    workIntensity:
      "Low physical intensity but high cognitive intensity, with sustained screen time, debugging, and delivery deadlines.",
    suitableFor: [
      "Analytical thinkers",
      "People who enjoy building systems",
      "Self-directed learners",
      "People comfortable with constant tool changes",
    ],
    tasks: ["Design software", "Write code", "Test systems", "Maintain applications"],
    relatedOccupations: ["data-analyst", "cybersecurity-analyst", "product-manager"],
    defaultProfile: developerProfile,
  },
];

export function getCountry(slug: string): Country | undefined {
  return countries.find((country) => country.slug === slug);
}

export function getOccupation(slug: string): Occupation | undefined {
  return occupations.find((occupation) => occupation.slug === slug);
}

export function getOccupationProfile(countrySlug: string, occupationSlug: string): OccupationProfile {
  const occupation = getOccupation(occupationSlug);

  if (!occupation) {
    return electricianProfile;
  }

  if (countrySlug === "australia" && occupationSlug === "electrician") {
    return {
      ...electricianProfile,
      cost:
        "Training costs vary by state and provider. Apprentices may receive wages while training, but should budget for tools, safety gear, licensing, and course fees.",
      licenseRequirements:
        "Electricians need the relevant state or territory electrical licence before doing independent electrical work in Australia.",
      salary:
        "Discuss pay in AUD. Verify current apprentice, qualified, and contractor earnings with official labour market sources and current job ads.",
    };
  }

  return occupation.defaultProfile;
}

export function countryOccupationPairs() {
  return countries.flatMap((country) =>
    occupations.map((occupation) => ({
      country: country.slug,
      occupation: occupation.slug,
    })),
  );
}
