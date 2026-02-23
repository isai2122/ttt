# 🏫 Portal Escolar IE Valdivia

Portal web para la Institución Educativa Valdivia con sistema de publicaciones, noticias y proyectos.

## 🚀 **SOLUCIÓN RÁPIDA: Problemas de Despliegue**

### ❌ Problema: Botón "Publicar" no funciona (Error 500)

**Causa**: MongoDB no está configurado correctamente.

**Solución**:

1. **Crear cuenta MongoDB Atlas** (gratis): https://www.mongodb.com/cloud/atlas
2. **Obtener connection string** de MongoDB Atlas
3. **En Vercel** → Settings → Environment Variables, agregar:
   ```
   MONGO_URL=mongodb+srv://usuario:password@cluster.xxxxx.mongodb.net/
   DB_NAME=ie_valdivia
   CORS_ORIGINS=https://tu-dominio.vercel.app
   ```
4. **Redesplegar** el proyecto en Vercel

### ❌ Problema: Placeholder.png no se encuentra (Error 404)

**Solución**: Ya corregido en esta versión. Los assets ahora usan SVG embebido.

### ❌ Problema: Las publicaciones no aparecen en otros dispositivos

**Solución**: Asegúrate de que MongoDB esté configurado. Sin MongoDB, los datos solo se guardan en localStorage del navegador.

## 📋 Características

- ✅ Sistema de publicaciones (Noticias y Proyectos)
- ✅ Gestión de contenido por administradores
- ✅ Búsqueda en tiempo real
- ✅ Diseño responsive (móvil y desktop)
- ✅ Persistencia de datos con MongoDB
- ✅ Sincronización entre dispositivos
- ✅ Soporte para imágenes y videos (YouTube, Google Drive, etc.)

## 🛠️ Tecnologías

- **Frontend**: Vite + Vanilla JavaScript
- **Backend**: FastAPI (Python)
- **Base de datos**: MongoDB
- **Hosting**: Vercel (recomendado)

## 📦 Instalación Local

### Requisitos
- Node.js 18+
- Python 3.11+
- MongoDB (local o Atlas)

### Pasos

1. **Clonar el repositorio**
```bash
git clone <url-del-repo>
cd ie-valdivia-project
```

2. **Configurar MongoDB**

Opción A - MongoDB Local:
```bash
# Ubuntu/Mac
brew install mongodb-community  # Mac
sudo apt install mongodb        # Ubuntu

# Iniciar MongoDB
mongod
```

Opción B - MongoDB Atlas (Recomendado):
- Crear cuenta en https://www.mongodb.com/cloud/atlas
- Crear cluster gratuito
- Obtener connection string

3. **Configurar variables de entorno**
```bash
cp .env.example .env
# Editar .env con tu MONGO_URL
```

4. **Instalar dependencias**

Frontend:
```bash
npm install
# o
yarn install
```

Backend:
```bash
cd backend
pip install -r requirements.txt
```

5. **Ejecutar en desarrollo**

Backend (en una terminal):
```bash
cd backend
uvicorn server:app --reload --port 8001
```

Frontend (en otra terminal):
```bash
npm run dev
```

6. **Abrir en el navegador**
```
http://localhost:3000
```

## 🌐 Despliegue en Vercel

### Pasos Detallados

1. **Configurar MongoDB Atlas**
   - Ir a https://www.mongodb.com/cloud/atlas
   - Crear cuenta gratuita
   - Crear nuevo cluster (M0 - Free tier)
   - En "Database Access": crear usuario
   - En "Network Access": agregar `0.0.0.0/0`
   - Copiar connection string

2. **Configurar Vercel**
   ```bash
   # Instalar Vercel CLI
   npm install -g vercel
   
   # Login
   vercel login
   
   # Desplegar
   vercel
   ```

3. **Configurar Variables de Entorno en Vercel**
   - Ir a tu proyecto en Vercel
   - Settings → Environment Variables
   - Agregar:
     ```
     MONGO_URL=mongodb+srv://usuario:pass@cluster.xxx.mongodb.net/
     DB_NAME=ie_valdivia
     CORS_ORIGINS=https://tu-proyecto.vercel.app
     ```

4. **Redesplegar**
   ```bash
   vercel --prod
   ```

5. **Verificar que funciona**
   - Abrir tu sitio en Vercel
   - Iniciar sesión como admin
   - Crear una publicación
   - Verificar que no hay error 500
   - Abrir desde otro dispositivo - debe aparecer la publicación

## 🔍 Solución de Problemas

### Error 500 al publicar

**Logs a revisar**:
1. Vercel → Deployment → Functions → Logs
2. Buscar errores relacionados con MongoDB

**Soluciones comunes**:
- Verificar que MONGO_URL esté configurado
- Verificar que la IP esté permitida en MongoDB Atlas
- Verificar que la contraseña no tenga caracteres especiales sin escapar

### CORS errors

**Solución**:
- Agregar tu dominio a `CORS_ORIGINS`
- Formato: `https://dominio1.com,https://dominio2.com`

### Backend no responde

**Verificar**:
```bash
# Local
curl http://localhost:8001/api/

# Producción
curl https://tu-proyecto.vercel.app/api/
```

Debe devolver: `{"message":"IE Valdivia API - Running"}`

## 📱 Uso

### Como Administrador

1. Iniciar sesión (si tienes autenticación configurada)
2. Hacer clic en el botón flotante "+" o en "Nueva noticia/proyecto"
3. Llenar el formulario:
   - Título
   - Descripción
   - Categoría (Noticias o Proyectos)
   - Tipo de contenido (Imagen o Video)
   - URL externa (YouTube, Google Drive, etc.) o subir archivo local
4. Hacer clic en "Publicar"
5. La publicación aparecerá inmediatamente

### Como Visitante

1. Ver publicaciones en la página principal
2. Usar el buscador para encontrar contenido
3. Hacer clic en una publicación para ver detalles
4. Dar "me gusta" a las publicaciones

## 📄 Estructura del Proyecto

```
/
├── src/                    # Código fuente del frontend
│   ├── modules/           # Módulos de la aplicación
│   │   ├── Home.js       # Página principal
│   │   ├── News.js       # Noticias
│   │   ├── Projects.js   # Proyectos
│   │   ├── Publish.js    # Formulario de publicación
│   │   └── ...
│   ├── assets/           # Imágenes y recursos
│   ├── main.js          # Punto de entrada
│   └── style.css        # Estilos globales
├── api/                  # Backend para Vercel
│   ├── index.py         # FastAPI app
│   └── requirements.txt
├── backend/             # Backend para desarrollo local
│   ├── server.py       # FastAPI app
│   └── requirements.txt
├── public/             # Archivos públicos
├── index.html          # HTML principal
├── vite.config.js      # Configuración de Vite
├── vercel.json         # Configuración de Vercel
└── package.json        # Dependencias de Node

## 🤝 Contribuir

1. Fork el proyecto
2. Crear una rama (`git checkout -b feature/AmazingFeature`)
3. Commit cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abrir un Pull Request

## 📞 Soporte

Para problemas o preguntas:

1. Revisar la sección "Solución de Problemas"
2. Revisar el archivo `DEPLOYMENT_GUIDE.md`
3. Abrir un issue en GitHub

## 📝 Licencia

Este proyecto está bajo la Licencia MIT.

## 🎯 Checklist de Despliegue

- [ ] MongoDB Atlas configurado
- [ ] Variables de entorno configuradas en Vercel
- [ ] Proyecto desplegado en Vercel
- [ ] Backend responde en `/api/`
- [ ] Botón publicar funciona sin error 500
- [ ] Las publicaciones se guardan correctamente
- [ ] Las publicaciones son visibles desde otros dispositivos

---

**Versión**: 1.0.0  
**Última actualización**: Febrero 2026
