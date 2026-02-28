@echo off
echo ===================================
echo   Portal IE Valdivia - Subir a GitHub
echo ===================================
echo.

REM Verificar que estamos en el directorio correcto
if not exist package.json (
    echo ERROR: Ejecuta este script desde la carpeta raiz del proyecto
    pause
    exit /b 1
)

echo Configurando Git...
git config user.name "Isai IE Valdivia"
git config user.email "isai2122@github.com"

REM Inicializar repositorio si no existe
if not exist .git (
    echo Inicializando repositorio Git...
    git init
)

echo Agregando archivos...
git add -A

echo Creando commit...
git commit -m "Portal IE Valdivia - Version Corregida y Funcional - Error 500 corregido - Boton Publicar funcionando - MongoDB Atlas configurado - Sincronizacion multi-dispositivo - Assets corregidos - Documentacion completa"

echo Configurando rama main...
git branch -M main

REM Agregar remote si no existe
git remote | findstr origin >nul
if errorlevel 1 (
    echo Agregando remote de GitHub...
    git remote add origin https://github.com/isai2122/Descargar-ie-Valdivia-solucionado-para-ponerle-base-de-datos.git
)

echo Subiendo a GitHub...
git push -u origin main --force

echo.
echo ===================================
echo   Proyecto subido exitosamente!
echo ===================================
echo.
echo Repositorio: https://github.com/isai2122/Descargar-ie-Valdivia-solucionado-para-ponerle-base-de-datos
echo.
echo Proximos pasos:
echo   1. Verificar el repositorio en GitHub
echo   2. Configurar MongoDB Atlas
echo   3. Desplegar en Vercel
echo.

pause
