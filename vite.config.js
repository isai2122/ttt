import { defineConfig } from 'vite'

export default defineConfig({
  // Configuración para desarrollo
  server: {
    host: '0.0.0.0',
    port: 3000,
    strictPort: false,
    hmr: {
      protocol: 'wss',
      host: 'multi-device-sync-5.preview.emergentagent.com',
      clientPort: 443
    },
    proxy: {
      '/api': {
        target: 'http://localhost:8001',
        changeOrigin: true,
        secure: false,
      }
    }
  },
  
  // Configuración para producción
  build: {
    outDir: 'dist',
    assetsDir: 'assets',
    sourcemap: false,
    minify: 'terser',
    rollupOptions: {
      output: {
        manualChunks: {
          vendor: ['src/modules/Layout.js'],
          home: ['src/modules/Home.js'],
          about: ['src/modules/About.js'],
          news: ['src/modules/News.js'],
          projects: ['src/modules/Projects.js']
        }
      }
    },
    terserOptions: {
      compress: {
        drop_console: true,
        drop_debugger: true
      }
    }
  },
  
  // Configuración de assets
  assetsInclude: ['**/*.png', '**/*.jpg', '**/*.jpeg', '**/*.gif', '**/*.svg'],
  
  // Optimización
  optimizeDeps: {
    include: ['src/modules/**/*.js']
  },
  
  // Base URL para diferentes entornos
  base: '/',
  
  // Configuración para compatibilidad con navegadores
  esbuild: {
    target: 'es2018'
  },
  
  // Resolve aliases for assets
  resolve: {
    alias: {
      '@': '/src',
      '@assets': '/src/assets'
    }
  }
})