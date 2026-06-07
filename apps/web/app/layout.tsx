import type { Metadata } from "next";
import "./styles.css";

export const metadata: Metadata = {
  title: "Career Content Factory",
  description: "Country-specific occupation guides for global career planning.",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}

