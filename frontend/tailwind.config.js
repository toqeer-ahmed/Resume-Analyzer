/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        background: "#0f0f16", // Deep Dark
        primary: "#0EA5E9",   // Electric Blue
        secondary: "#8B5CF6", // Vibrant Purple
        surface: "rgba(30, 41, 59, 0.5)", // Semi-transparent slate
        "surface-light": "rgba(255, 255, 255, 0.05)",
      },
      fontFamily: {
        heading: ['Poppins', 'sans-serif'],
        sans: ['Inter', 'sans-serif'],
      },
      animation: {
        'spin-slow': 'spin 3s linear infinite',
        'pulse-glow': 'pulse-glow 2s cubic-bezier(0.4, 0, 0.6, 1) infinite',
      },
      keyframes: {
        'pulse-glow': {
          '0%, 100%': { opacity: 1, boxShadow: '0 0 20px rgba(139, 92, 246, 0.5)' },
          '50%': { opacity: 0.7, boxShadow: '0 0 10px rgba(139, 92, 246, 0.2)' },
        }
      }
    },
  },
  plugins: [],
}
