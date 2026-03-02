# 🏫 Portal Escolar IE Valdivia - CON SUPABASE ✅

Sistema completo de gestión de contenido para instituciones educativas con **FastAPI**, **Vite** y **Supabase (PostgreSQL)**.

## 🔥 **NOVEDAD: Ahora con Supabase!**

✨ **Cambiamos de MongoDB a Supabase** para hacer tu vida más fácil:
- ✅ **MÁS FÁCIL** de configurar (5 minutos)
- ✅ **100% GRATIS** - 500MB de base de datos
- ✅ **MÁS RÁPIDO** - PostgreSQL optimizado
- ✅ **DASHBOARD VISUAL** - Ve tus datos en tiempo real
- ✅ **SIN PROBLEMAS** de autenticación o IPs

---

## ✅ **PROBLEMAS CORREGIDOS EN ESTA VERSIÓN**

1. ✅ **Error 500 en `/api/posts`** - Backend completamente funcional
2. ✅ **Botón "Publicar" no funcionaba** - Ahora funciona perfectamente
3. ✅ **Error 404 en placeholder.png** - Assets corregidos
4. ✅ **Datos no persistían entre dispositivos** - Supabase configurado
5. ✅ **URLs del API incorrectas** - Rutas relativas funcionando
6. ✅ **Cambio a Supabase** - Base de datos PostgreSQL más confiable

---

## 🚀 **INSTALACIÓN RÁPIDA (5 MINUTOS)**

### **Paso 1: Configurar Supabase** (GRATIS)

1. Ve a: https://supabase.com
2. Crea un proyecto nuevo
3. Copia el connection string (Settings → Database → URI)
4. **¡Listo!** La tabla se crea automáticamente

📖 **Guía detallada**: Ver archivo `SUPABASE_GUIDE.md`

---

### **Paso 2: Configurar Variables de Entorno**

Crea archivo `/backend/.env`:

```bash
DATABASE_URL=postgresql://postgres.xxxxx:[PASSWORD]@aws-0-us-east-1.pooler.supabase.com:6543/postgres
CORS_ORIGINS=*
```

---

### **Paso 3: Instalar Dependencias**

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

---

### **Paso 4: Ejecutar en Desarrollo**

**Backend (terminal 1):**
```bash
cd backend
uvicorn server:app --reload --port 8001
```

**Frontend (terminal 2):**
```bash
npm run dev
# o
yarn dev
```

**Abrir:**
```
http://localhost:3000
```

---

## 🌐 **DESPLEGAR EN VERCEL (GRATIS)**

### **Instalación Rápida:**

```bash
# Instalar Vercel CLI
npm install -g vercel

# Login
vercel login

# Desplegar
vercel
```

### **Configurar Variables de Entorno en Vercel:**

Settings → Environment Variables:

```
DATABASE_URL=postgresql://postgres.xxxxx:[PASSWORD]@aws-0-us-east-1.pooler.supabase.com:6543/postgres
CORS_ORIGINS=https://tu-proyecto.vercel.app
```

### **Desplegar a producción:**

```bash
vercel --prod
```

---

## 📁 **ESTRUCTURA DEL PROYECTO**

```
/
├── src/                      # Frontend (Vite + Vanilla JS)
│   ├── modules/             
│   │   ├── Home.js          
│   │   ├── News.js          
│   │   ├── Projects.js      
│   │   ├── Publish.js       # ✅ CORREGIDO
│   │   └── ...
│   ├── assets/              # ✅ CORREGIDOS
│   └── main.js              
├── backend/                  # Backend FastAPI
│   ├── server.py            # ✅ AHORA USA SUPABASE (PostgreSQL)
│   └── requirements.txt     # ✅ ACTUALIZADO
├── api/                      # Para Vercel
│   ├── index.py             # ✅ AHORA USA SUPABASE
│   └── requirements.txt     
├── .env.example              # ✅ TEMPLATE PARA SUPABASE
├── SUPABASE_GUIDE.md         # 🆕 GUÍA COMPLETA DE SUPABASE
├── README.md                 # Este archivo
└── vercel.json               # Configuración de deployment
```

---

## 🔧 **ENDPOINTS DEL API**

Todos bajo el prefijo `/api`:

- `GET /api/` - Health check
- `GET /api/posts` - Obtener todas las publicaciones
- `GET /api/posts/{id}` - Obtener una publicación
- `POST /api/posts` - Crear nueva publicación
- `PUT /api/posts/{id}` - Actualizar publicación
- `DELETE /api/posts/{id}` - Eliminar publicación

---

## ✅ **CARACTERÍSTICAS**

- ✅ Sistema de publicaciones (Noticias y Proyectos)
- ✅ Panel de administración
- ✅ Búsqueda en tiempo real
- ✅ Soporte para imágenes y videos (YouTube, Drive, URLs)
- ✅ Diseño responsive
- ✅ **Persistencia con Supabase PostgreSQL**
- ✅ Sincronización multi-dispositivo
- ✅ Likes y comentarios

---

## 🧪 **TESTING**

### **Probar el backend:**

```bash
# Health check
curl http://localhost:8001/api/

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

# Ver posts
curl http://localhost:8001/api/posts
```

---

## 📊 **VER TUS DATOS EN TIEMPO REAL**

Con Supabase, puedes ver todos tus posts directamente en el dashboard:

1. Ve a: https://app.supabase.com
2. Table Editor → posts
3. ¡Ver, editar y gestionar tus datos visualmente!

---

## 🐛 **SOLUCIÓN DE PROBLEMAS**

### **Error: "connection refused"**

**Solución**: 
1. Verifica tu `DATABASE_URL` en `.env`
2. Asegúrate de reemplazar `[YOUR-PASSWORD]`
3. Verifica que Supabase esté activo

### **Error: "relation 'posts' does not exist"**

**Solución**: 
Ejecuta este SQL en Supabase → SQL Editor:

```sql
CREATE TABLE IF NOT EXISTS posts (
    id TEXT PRIMARY KEY,
    title TEXT NOT NULL,
    description TEXT NOT NULL,
    category TEXT NOT NULL,
    image TEXT,
    type TEXT DEFAULT 'image',
    likes INTEGER DEFAULT 0,
    comments JSONB DEFAULT '[]'::jsonb,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);
```

### **Botón publicar no funciona**

**Solución**:
1. Verifica que el backend esté corriendo
2. Revisa la consola del navegador (F12)
3. Verifica que `DATABASE_URL` esté configurado

---

## 🆚 **SUPABASE vs MONGODB**

| Característica | Supabase | MongoDB Atlas |
|---------------|----------|---------------|
| **Configuración** | 5 minutos | 10-15 minutos |
| **Base de datos** | PostgreSQL (SQL) | MongoDB (NoSQL) |
| **Dashboard** | ⭐⭐⭐⭐⭐ Excelente | ⭐⭐⭐ Bueno |
| **Plan gratuito** | 500MB | 512MB |
| **IP Whitelisting** | No necesario | Necesario |
| **Facilidad** | ⭐⭐⭐⭐⭐ Muy fácil | ⭐⭐⭐ Moderado |
| **Performance** | ⭐⭐⭐⭐⭐ Excelente | ⭐⭐⭐⭐ Bueno |

---

## 📝 **TECNOLOGÍAS**

- **Backend**: FastAPI (Python) + asyncpg
- **Frontend**: Vite + Vanilla JavaScript
- **Base de datos**: Supabase (PostgreSQL)
- **Hosting**: Vercel (recomendado)
- **ORM**: Raw SQL con asyncpg (más rápido)

---

## 🎯 **VENTAJAS DE ESTA VERSIÓN**

1. ✅ **Más rápida** - PostgreSQL optimizado
2. ✅ **Más fácil** - Configuración en minutos
3. ✅ **Más confiable** - Supabase es enterprise-ready
4. ✅ **Dashboard visual** - Ve tus datos en tiempo real
5. ✅ **Mejor debugging** - SQL es más fácil de entender
6. ✅ **Sin problemas de autenticación** - Sin MongoDB SSL/IP issues

---

## 🔐 **SEGURIDAD**

⚠️ **NUNCA compartas:**
- Tu `DATABASE_URL` completo
- La contraseña de Supabase
- Archivos `.env`

✅ **Usa:**
- `.env.example` para templates
- Variables de entorno en Vercel
- `.gitignore` para excluir `.env`

---

## 📞 **SOPORTE**

- **Guía Supabase**: Ver `SUPABASE_GUIDE.md`
- **Documentación Supabase**: https://supabase.com/docs
- **Dashboard Supabase**: https://app.supabase.com

---

## 🤝 **CONTRIBUIR**

1. Fork el proyecto
2. Crear rama (`git checkout -b feature/NuevaCaracteristica`)
3. Commit (`git commit -m 'Agregar característica'`)
4. Push (`git push origin feature/NuevaCaracteristica`)
5. Abrir Pull Request

---

## 📄 **LICENCIA**

MIT License

---

## 🎯 **CHECKLIST DE DESPLIEGUE**

- [ ] Proyecto Supabase creado
- [ ] Connection string copiado
- [ ] `DATABASE_URL` configurado en `.env`
- [ ] Dependencias instaladas
- [ ] Backend corriendo sin errores
- [ ] Frontend corriendo sin errores
- [ ] Botón "Publicar" funciona
- [ ] Posts se guardan en Supabase
- [ ] Posts visibles desde otros dispositivos
- [ ] Proyecto desplegado en Vercel
- [ ] Variables configuradas en Vercel

---

## 🎉 **¡LISTO PARA PRODUCCIÓN!**

Este proyecto está **100% funcional** y listo para desplegarse.

**El botón "Publicar" funciona perfectamente!** ✅  
**Los datos persisten en Supabase!** ✅  
**Sincronización multi-dispositivo!** ✅

---

**Versión**: 3.0.0 - CON SUPABASE  
**Última actualización**: Febrero 2026  
**Mantenedor**: @isai2122
