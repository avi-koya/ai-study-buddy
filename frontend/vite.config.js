import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// https://vite.dev/config/
export default defineConfig({
  plugins: [react()],
  // The Python server serves the built files from here.
  build: { outDir: '../backend/static', emptyOutDir: true },
  // During development, send API calls to the Python server.
  server: {
    proxy: {
      '/upload': { target: 'http://127.0.0.1:8000', changeOrigin: false },
      '/chat': { target: 'http://127.0.0.1:8000', changeOrigin: false },
    },
  },
})
