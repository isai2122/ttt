import { defineConfig } from 'vite'

export default defineConfig({
  // Configuración para desarrollo
  server: {
    host: true,  // Listen on all addresses
    port: 3000,
    strictPort: false,
    allowedHosts: [
      'multi-device-sync-5.preview.emergentagent.com',
      'multi-device-sync-5.cluster-0.preview.emergentcf.cloud',
      'multi-device-sync-5.cluster-3.preview.emergentcf.cloud',
      'localhost',
      '127.0.0.1'
    ],
    hmr: {
      protocol: 'wss',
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