/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        'telangana-teal': '#0d9488',
        'telangana-navy': '#1e3a8a',
        'telangana-gold': '#fbbf24',
      },
    },
  },
  plugins: [],
}
