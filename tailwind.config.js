/** @type {import('tailwindcss').Config} */
module.exports = {
  // Scan every Django template, every static JS file, and inquiry form widgets
  // that inject Tailwind classes from Python. Purging is automatic in v3.
  content: [
    './templates/**/*.html',
    './apps/**/templates/**/*.html',
    './apps/**/forms.py',
    './static/js/**/*.js',
  ],
  theme: {
    extend: {
      fontFamily: {
        sans: ['Inter', 'ui-sans-serif', 'system-ui', 'sans-serif'],
      },
      colors: {
        primary: '#0B1F33',
        secondary: '#163A5F',
        accent: '#FF8C42',
        'accent-dark': '#E67730',
        bg: '#F8FAFC',
        text: '#111827',
        'text-muted': '#6B7280',
        border: '#E5E7EB',
      },
      boxShadow: {
        soft: '0 2px 12px rgba(11, 31, 51, 0.06)',
        card: '0 8px 28px rgba(11, 31, 51, 0.08)',
        hover: '0 14px 40px rgba(11, 31, 51, 0.12)',
      },
      borderRadius: { '2xl': '1.25rem' },
      maxWidth: { '7xl': '80rem' },
    },
    container: {
      center: true,
      padding: '1rem',
    },
  },
  plugins: [],
};
