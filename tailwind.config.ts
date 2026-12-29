
import type { Config } from "tailwindcss";
const config: Config = { content: ["./src/**/*.{js,ts,jsx,tsx,mdx}"], theme: { extend: { colors: { ink:"#172033", muted:"#687386", brand:"#244b8f", canvas:"#f5f7fb" }, boxShadow:{soft:"0 8px 30px rgba(21,38,70,.06)"} } }, plugins: [] };
export default config;
