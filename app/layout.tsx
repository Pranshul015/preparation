import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "CET 2027 Mock Tests",
  description: "Private MAH MBA CET 2027 mock test practice",
  robots: { index: false, follow: false },
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
