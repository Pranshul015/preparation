import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  // The question bank JSON files are read at runtime by the "Load question bank" action.
  outputFileTracingIncludes: {
    "/**": ["./bank/**/*.json"],
  },
};

export default nextConfig;
