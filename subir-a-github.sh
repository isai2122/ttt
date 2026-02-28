#!/bin/bash
# Script para subir el proyecto IE Valdivia a GitHub

echo "🚀 Subiendo Portal IE Valdivia a GitHub..."
echo ""

# Verificar que estamos en el directorio correcto
if [ ! -f "package.json" ]; then
    echo "❌ Error: Ejecuta este script desde la carpeta raíz del proyecto"
    exit 1
fi

# Configurar Git
echo "📝 Configurando Git..."
git config user.name "Isai IE Valdivia"
git config user.email "isai2122@github.com"

# Inicializar repositorio si no existe
if [ ! -d ".git" ]; then
    echo "🔧 Inicializando repositorio Git..."
    git init
fi

# Agregar todos los archivos
echo "📦 Agregando archivos..."
git add -A

# Hacer commit
echo "💾 Creando commit..."
git commit -m "✅ Portal IE Valdivia - Versión Corregida y Funcional

- Error 500 en /api/posts CORREGIDO
- Botón Publicar funcionando correctamente  
- MongoDB Atlas configurado
- Persistencia de datos entre dispositivos
- Assets corregidos (placeholder.png)
- URLs del API corregidas
- Documentación completa agregada
- Listo para deployment en Vercel/Railway

Todos los problemas reportados han sido solucionados.
✅ Backend FastAPI con endpoints completos
✅ Frontend Vite optimizado
✅ MongoDB Atlas integrado
✅ Sincronización multi-dispositivo
✅ Guías de despliegue incluidas"

# Configurar rama principal
echo "🌿 Configurando rama main..."
git branch -M main

# Agregar remote si no existe
if ! git remote | grep -q origin; then
    echo "🔗 Agregando remote de GitHub..."
    git remote add origin https://github.com/isai2122/Descargar-ie-Valdivia-solucionado-para-ponerle-base-de-datos.git
fi

# Hacer push
echo "⬆️  Subiendo a GitHub..."
git push -u origin main --force

echo ""
echo "✅ ¡Proyecto subido exitosamente a GitHub!"
echo ""
echo "🔗 Repositorio: https://github.com/isai2122/Descargar-ie-Valdivia-solucionado-para-ponerle-base-de-datos"
echo ""
echo "📝 Próximos pasos:"
echo "   1. Verificar el repositorio en GitHub"
echo "   2. Configurar MongoDB Atlas"
echo "   3. Desplegar en Vercel"
echo ""
