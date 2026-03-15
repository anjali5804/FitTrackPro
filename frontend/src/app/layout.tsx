import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "FitTrackPro - Fitness Tracking Dashboard",
  description: "Track your workouts, meals, and health metrics with AI-powered insights",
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
