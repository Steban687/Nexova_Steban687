/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ['./uis/website/**/*.html', './uis/website/js/**/*.js'],
  theme: {
    extend: {
      colors: {
        brand: {
          50: '#eef2ff',
          100: '#e0e7ff',
          600: '#4f46e5',
          700: '#4338ca',
          800: '#3730a3',
          900: '#1e1b4b',
        },
      },
    },
  },
  plugins: [],
};
