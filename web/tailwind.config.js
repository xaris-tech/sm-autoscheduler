/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    './src/pages/**/*.{js,ts,jsx,tsx,mdx}',
    './src/components/**/*.{js,ts,jsx,tsx,mdx}',
    './src/app/**/*.{js,ts,jsx,tsx,mdx}',
  ],
  darkMode: 'class',
  theme: {
    extend: {
      colors: {
        background: '#0D0D0D',
        surface: '#131313',
        'surface-container': '#201f1f',
        'surface-container-low': '#1c1b1b',
        'surface-container-lowest': '#0e0e0e',
        'surface-container-high': '#2a2a2a',
        'surface-container-highest': '#353534',
        'outline-variant': '#4a454f',
        'on-surface': '#e5e2e1',
        'on-surface-variant': '#ccc4d1',
        'primary-container': '#7b5ea7',
        'on-primary-container': '#f6ebff',
        'secondary-container': '#004b93',
        'on-secondary-container': '#96bdff',
        'tertiary-container': '#975877',
        'on-tertiary-container': '#ffe9f0',
        'custom-yellow': '#D4A843',
        error: '#E05252',
      },
      fontFamily: {
        sans: ['Inter', 'system-ui', 'sans-serif'],
      },
      borderRadius: {
        DEFAULT: '0.125rem',
        lg: '0.25rem',
        xl: '0.375rem',
        '2xl': '0.5rem',
      },
    },
  },
  plugins: [],
}
