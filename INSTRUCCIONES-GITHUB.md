# 📦 INSTRUCCIONES PARA SUBIR A GITHUB

## 🎯 OPCIÓN 1: Desde tu computadora (RECOMENDADO)

### Paso 1: Crear el repositorio en GitHub
1. Ve a: https://github.com/new
2. Repository name: `Descargar-ie-Valdivia-solucionado-para-ponerle-base-de-datos`
3. **IMPORTANTE**: NO marques "Initialize with README"
4. Clic en "Create repository"

### Paso 2: Descargar el proyecto
- Descarga el archivo: `ie-valdivia-proyecto-solucionado.zip`
- Extrae el ZIP en tu computadora

### Paso 3: Subir a GitHub

**En Windows:**
```cmd
cd ruta\a\la\carpeta\extraida
subir-a-github.bat
```

**En Mac/Linux:**
```bash
cd /ruta/a/la/carpeta/extraida
chmod +x subir-a-github.sh
./subir-a-github.sh
```

**O manualmente:**
```bash
cd /ruta/a/la/carpeta/extraida

git init
git add -A
git commit -m "✅ Portal IE Valdivia - Versión Corregida"
git branch -M main
git remote add origin https://github.com/isai2122/Descargar-ie-Valdivia-solucionado-para-ponerle-base-de-datos.git
git push -u origin main
```

---

## 🎯 OPCIÓN 2: Desde este servidor

Si creaste el repositorio vacío en GitHub, ejecuta:

```bash
cd /app
git push -u origin main --force
```

---

## 📁 ARCHIVOS INCLUIDOS

- ✅ **README.md** - Documentación completa
- ✅ **DEPLOYMENT_GUIDE.md** - Guía de despliegue para Vercel/Hostinger
- ✅ **.env.example** - Template de variables de entorno
- ✅ **subir-a-github.sh** - Script automático para subir
- ✅ **Código fuente completo** - Backend + Frontend
- ✅ **.gitignore** - Configurado correctamente

---

## 🔐 IMPORTANTE: SEGURIDAD

**Archivos que NO se suben (por seguridad):**
- `.env` - Contiene credenciales de MongoDB
- `node_modules/` - Dependencias (se instalan con npm install)
- Archivos temporales y logs

**Debes configurar las variables de entorno en:**
- Desarrollo local: Crear archivo `.env` usando `.env.example` como plantilla
- Vercel: Configurar en Settings → Environment Variables

---

## 🚀 DESPUÉS DE SUBIR A GITHUB

### 1. Verificar que se subió correctamente
https://github.com/isai2122/Descargar-ie-Valdivia-solucionado-para-ponerle-base-de-datos

### 2. Desplegar en Vercel (GRATIS)

```bash
# Instalar Vercel CLI
npm install -g vercel

# Login a Vercel
vercel login

# Desplegar
vercel
```

### 3. Configurar variables de entorno en Vercel

Ve a tu proyecto en Vercel → Settings → Environment Variables:

```
MONGO_URL=mongodb+srv://usuario:password@cluster0.xxxxx.mongodb.net/ievaldivia?retryWrites=true&w=majority
DB_NAME=ievaldivia
CORS_ORIGINS=https://tu-proyecto.vercel.app
```

### 4. Redesplegar

```bash
vercel --prod
```

---

## ✅ CHECKLIST

- [ ] Repositorio creado en GitHub
- [ ] Proyecto descargado y extraído
- [ ] Git configurado (user.name y user.email)
- [ ] Proyecto subido a GitHub con `git push`
- [ ] MongoDB Atlas configurado
- [ ] Variables de entorno copiadas de `.env.example`
- [ ] MONGO_URL actualizado con credenciales reales
- [ ] Proyecto desplegado en Vercel
- [ ] Variables de entorno configuradas en Vercel
- [ ] Sitio funcionando correctamente
- [ ] Botón "Publicar" funciona sin error 500
- [ ] Posts se guardan en MongoDB
- [ ] Posts visibles desde otros dispositivos

---

## 🆘 PROBLEMAS COMUNES

### Error: "repository not found"
**Solución**: Verifica que el repositorio existe en GitHub y el nombre es exacto.

### Error: "permission denied"
**Solución**: 
1. Verifica que iniciaste sesión: `git config user.name`
2. Si usa SSH: Verifica tus llaves SSH
3. Si usa HTTPS: Usa token de acceso personal

### Error: "failed to push"
**Solución**: Usa `git push -u origin main --force`

---

## 📞 SOPORTE

Si tienes problemas:
1. Verifica que GitHub CLI está instalado: `git --version`
2. Verifica que tienes permisos de escritura en el repositorio
3. Crea un issue en GitHub con el error

---

**¡Listo para subir!** 🚀
