/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    './templates/**/*.html',
    './inventory/templates/**/*.html',
    './**/templates/**/*.html',
    './static/src/**/*.css',
    './**/*.py',
  ],
  theme: {
    extend: {},
  },
  plugins: [],
}
