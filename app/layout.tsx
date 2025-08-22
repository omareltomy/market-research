import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Market Skills Trends Dashboard",
  description:
    "Interactive dashboard showing market trends and in-demand skills across various industries",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body className="antialiased">{children}</body>
    </html>
  );
}
