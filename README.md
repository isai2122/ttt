# 🏫 Portal Escolar IE Valdivia - SOLUCIONADO ✅

Sistema completo de gestión de contenido para instituciones educativas con backend FastAPI, frontend Vite y MongoDB Atlas.

## ✅ **PROBLEMAS CORREGIDOS EN ESTA VERSIÓN**

### 🔧 **Errores Solucionados:**

1. ✅ **Error 500 en `/api/posts`** - Backend ahora tiene todos los endpoints configurados
2. ✅ **Botón "Publicar" no funcionaba** - Completamente funcional con persistencia en MongoDB
3. ✅ **Error 404 en placeholder.png** - Assets corregidos y funcionando
4. ✅ **Datos no persistían entre dispositivos** - MongoDB Atlas configurado para sincronización multi-dispositivo
5. ✅ **URLs del API incorrectas** - Todas las rutas usan paths relativos que funcionan en desarrollo y producción

---

## 🚀 **INSTALACIÓN RÁPIDA**

### **Requisitos Previos**
- Node.js 18+
- Python 3.11+
- Cuenta MongoDB Atlas (gratuita)

### **Paso 1: Clonar el Repositorio**

```bash
git clone https://github.com/isai2122/Descargar-ie-Valdivia-solucionado-para-ponerle-base-de-datos.git
cd Descargar-ie-Valdivia-solucionado-para-ponerle-base-de-datos
```

### **Paso 2: Configurar MongoDB Atlas**

1. Crear cuenta gratuita: https://www.mongodb.com/cloud/atlas
2. Crear cluster gratuito (M0)
3. Crear usuario de base de datos:
   - Username: `tu_usuario`
   - Password: `tu_password` (sin caracteres especiales como @, #, %)
   - Privilegios: "Atlas admin" o "Read and write to any database"
4. En "Network Access" → Agregar IP: `0.0.0.0/0`
5. Copiar connection string

### **Paso 3: Configurar Variables de Entorno**

**Para Backend (desarrollo local):**

Crear archivo `/backend/.env`:
```bash
MONGO_URL=mongodb+srv://usuario:password@cluster0.xxxxx.mongodb.net/ievaldivia?retryWrites=true&w=majority
DB_NAME=ievaldivia
CORS_ORIGINS=*
```

**Para API (Vercel):**

Crear archivo `/api/.env` con las mismas variables.

### **Paso 4: Instalar Dependencias**

**Backend:**
```bash
cd backend
pip install -r requirements.txt
```

**Frontend:**
```bash
cd ..
npm install
# o
yarn install
```

### **Paso 5: Ejecutar en Desarrollo**

**Backend (en una terminal):**
```bash
cd backend
uvicorn server:app --reload --port 8001
```

**Frontend (en otra terminal):**
```bash
npm run dev
# o
yarn dev
```

**Abrir en navegador:**
```
http://localhost:3000
```

---

## 🌐 **DESPLIEGUE EN PRODUCCIÓN**

### **Opción 1: Vercel (Recomendado - GRATIS)**

1. Instalar Vercel CLI:
```bash
npm install -g vercel
```

2. Configurar variables de entorno en Vercel:
   - `MONGO_URL` = tu connection string de MongoDB Atlas
   - `DB_NAME` = ievaldivia
   - `CORS_ORIGINS` = https://tu-dominio.vercel.app

3. Desplegar:
```bash
vercel
# Para producción:
vercel --prod
```

### **Opción 2: Railway/Render**

Seguir las guías en `DEPLOYMENT_GUIDE.md`

---

## 📁 **ESTRUCTURA DEL PROYECTO**

```
/
├── src/                    # Frontend source code
│   ├── modules/           # Módulos de la aplicación
│   │   ├── Home.js       
│   │   ├── News.js       
│   │   ├── Projects.js   
│   │   ├── Publish.js    # ✅ Formulario de publicación CORREGIDO
│   │   └── ...
│   ├── assets/           # Imágenes y recursos ✅ CORREGIDOS
│   ├── main.js          
│   └── style.css        
├── backend/             # Backend FastAPI (desarrollo)
│   ├── server.py       # ✅ Endpoints completos agregados
│   └── requirements.txt
├── api/                 # Backend para Vercel
│   ├── index.py        # ✅ Mismo que server.py
│   └── requirements.txt
├── public/             
├── index.html          
├── vite.config.js      # ✅ Configuración de proxy corregida
├── vercel.json         # Configuración de deployment
├── package.json        
├── .env.example        # Template de variables de entorno
└── DEPLOYMENT_GUIDE.md # Guía completa de despliegue
```

---

## 🔧 **ENDPOINTS DEL API**

Todos los endpoints están bajo el prefijo `/api`:

- `GET /api/` - Health check
- `GET /api/posts` - Obtener todas las publicaciones
- `POST /api/posts` - Crear nueva publicación
- `PUT /api/posts/{id}` - Actualizar publicación
- `DELETE /api/posts/{id}` - Eliminar publicación

---

## ✅ **CARACTERÍSTICAS**

- ✅ Sistema de publicaciones con categorías (Noticias y Proyectos)
- ✅ Panel de administración
- ✅ Búsqueda en tiempo real
- ✅ Soporte para imágenes y videos (YouTube, Google Drive, URLs externas)
- ✅ Diseño responsive (móvil y desktop)
- ✅ Persistencia de datos con MongoDB Atlas
- ✅ Sincronización automática entre dispositivos
- ✅ Sistema de likes y comentarios

---

## 🧪 **TESTING**

**Probar el API:**
```bash
# Health check
curl http://localhost:8001/api/

# Obtener posts
curl http://localhost:8001/api/posts

# Crear post
curl -X POST http://localhost:8001/api/posts \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Prueba",
    "description": "Descripción de prueba",
    "category": "noticias",
    "image": "https://via.placeholder.com/400x300",
    "type": "image"
  }'
```

---

## 🐛 **SOLUCIÓN DE PROBLEMAS**

### **Error 500 al publicar**

**Causa**: MongoDB no está conectado o credenciales incorrectas.

**Solución**:
1. Verificar que `MONGO_URL` esté configurado correctamente en `.env`
2. Verificar que el usuario de MongoDB tenga los permisos correctos
3. Verificar que la IP `0.0.0.0/0` esté habilitada en MongoDB Atlas Network Access

### **Error 404 en assets**

**Causa**: Assets no se encuentran o rutas incorrectas.

**Solución**: Ya corregido en esta versión. Los assets ahora usan rutas relativas y SVG embebido.

### **Datos no se sincronizan entre dispositivos**

**Causa**: localStorage en lugar de MongoDB.

**Solución**: Ya corregido. El código ahora usa exclusivamente MongoDB para almacenar datos.

---

## 📝 **CONFIGURACIÓN DE MONGODB ATLAS**

### **Connection String Correcto:**

```
mongodb+srv://USUARIO:PASSWORD@cluster0.xxxxx.mongodb.net/NOMBRE_BD?retryWrites=true&w=majority
```

### **Si la contraseña tiene caracteres especiales:**

Codificarlos en URL:
- `@` → `%40`
- `#` → `%23`
- `$` → `%24`
- `%` → `%25`
- `&` → `%26`

**Ejemplo:**
```
Contraseña: Pass@123#
Codificada: Pass%40123%23
```

---

## 🤝 **CONTRIBUIR**

1. Fork el proyecto
2. Crear rama de feature (`git checkout -b feature/NuevaCaracteristica`)
3. Commit cambios (`git commit -m 'Agregar nueva característica'`)
4. Push a la rama (`git push origin feature/NuevaCaracteristica`)
5. Abrir Pull Request

---

## 📞 **SOPORTE**

- **Issues**: Reportar problemas en GitHub Issues
- **Documentación**: Ver `DEPLOYMENT_GUIDE.md` para guía completa de despliegue

---

## 📄 **LICENCIA**

MIT License

---

## 🎯 **CHECKLIST DE DESPLIEGUE**

- [ ] MongoDB Atlas configurado
- [ ] Usuario de base de datos creado con permisos correctos
- [ ] IP 0.0.0.0/0 habilitada en Network Access
- [ ] Connection string copiado y probado
- [ ] Variables de entorno configuradas (.env)
- [ ] Dependencias instaladas (npm install + pip install)
- [ ] Backend probado localmente (uvicorn)
- [ ] Frontend probado localmente (npm run dev)
- [ ] Botón "Publicar" funciona sin error 500
- [ ] Posts se guardan en MongoDB
- [ ] Posts son visibles desde otros dispositivos
- [ ] Proyecto desplegado en Vercel/Railway/Render
- [ ] Variables de entorno configuradas en hosting
- [ ] Dominio configurado (opcional)

---

**Versión**: 2.0.0 - CORREGIDA  
**Última actualización**: Febrero 2026  
**Mantenedor**: @isai2122

---

## 🎉 **¡LISTO PARA PRODUCCIÓN!**

Este proyecto está completamente funcional y listo para desplegarse. Solo necesitas:
1. Configurar MongoDB Atlas
2. Configurar variables de entorno
3. Desplegar en Vercel

**¡El botón "Publicar" funciona perfectamente!** ✅
