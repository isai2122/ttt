# 🚀 IE Valdivia - Instrucciones FINALES para cPanel

## ✅ **CONFIGURACIÓN COMPLETADA**

Tu proyecto está 100% listo con:
- ✅ Supabase configurado (PostgreSQL)
- ✅ Connection string corregido
- ✅ Backend FastAPI actualizado
- ✅ Frontend Vite optimizado
- ✅ Sin Vercel (todo para cPanel)

---

## 📦 **ARCHIVOS PARA DESCARGAR**

**Archivo**: `ie-valdivia-cpanel-final.zip`

Contiene:
- ✅ Backend con Supabase configurado
- ✅ Frontend compilable
- ✅ `.env` ya configurado con tus credenciales
- ✅ Guías de deployment
- ✅ Scripts para cPanel

---

## 🔧 **TU CONFIGURACIÓN SUPABASE**

```env
DATABASE_URL=postgresql://postgres:212228Isa9Josiad%40@db.xuqdqgrzcsnovgcqvubi.supabase.co:5432/postgres
Proyecto: xuqdqgrzcsnovgcqvubi
URL: https://xuqdqgrzcsnovgcqvubi.supabase.co
API Key: sb_publishable_jxVHHfDFU2vJFYPCOuV97Q_5cP1lha0
```

---

## 🚀 **DESPLIEGUE EN CPANEL - PASO A PASO**

### **OPCIÓN 1: cPanel CON Python (VPS/Cloud)**

#### **1. Subir archivos via FTP/File Manager:**

```
/home/tu_usuario/
├── public_html/          ← Frontend (después de compilar)
└── backend/              ← Backend Python
    ├── server.py
    ├── requirements.txt
    └── .env             ← YA CONFIGURADO
```

#### **2. Conectar via SSH:**

```bash
cd /home/tu_usuario/backend

# Instalar dependencias
pip3 install -r requirements.txt

# Ejecutar backend en background
nohup python3 -m uvicorn server:app --host 0.0.0.0 --port 8001 > backend.log 2>&1 &
```

#### **3. Compilar y subir Frontend:**

**En tu computadora:**
```bash
cd frontend
npm install
npm run build
```

**Subir TODO el contenido de `dist/` a `/public_html/`**

#### **4. Configurar .htaccess en public_html:**

Crear `/home/tu_usuario/public_html/.htaccess`:

```apache
<IfModule mod_rewrite.c>
    RewriteEngine On
    
    # Redirigir /api al backend Python
    RewriteRule ^api/(.*)$ http://localhost:8001/api/$1 [P,L]
    
    # SPA routing - Frontend
    RewriteCond %{REQUEST_FILENAME} !-f
    RewriteCond %{REQUEST_FILENAME} !-d
    RewriteRule . /index.html [L]
</IfModule>
```

#### **5. Verificar que funciona:**

```bash
curl http://localhost:8001/api/
# Debe devolver: {"message":"IE Valdivia API - Running with Supabase (PostgreSQL)"}
```

Abre en navegador:
```
https://tu-dominio.com
```

---

### **OPCIÓN 2: cPanel SIN Python (Compartido)**

Si tu cPanel NO tiene Python, necesitas el backend en otro lugar (Railway es gratis).

#### **Frontend en cPanel:**

1. Compilar:
```bash
npm install
npm run build
```

2. Subir `dist/` a `/public_html/`

#### **Backend en Railway (GRATIS):**

```bash
# Instalar Railway CLI
npm install -g @railway/cli

# Login
railway login

# En la carpeta backend/
cd backend
railway init
railway up
```

Railway te dará una URL: `https://tu-backend.railway.app`

#### **Actualizar Frontend para apuntar a Railway:**

Antes de compilar, editar `/src/modules/Publish.js` y `/src/modules/News.js`:

```javascript
// Cambiar:
const apiUrl = '/api';

// Por:
const apiUrl = 'https://tu-backend.railway.app/api';
```

Recompilar:
```bash
npm run build
```

Subir `dist/` a cPanel.

---

## 🧪 **PROBAR QUE FUNCIONA**

### **1. Probar Backend:**

```bash
# En SSH (si backend en cPanel):
curl http://localhost:8001/api/

# Desde navegador (si backend en Railway):
https://tu-backend.railway.app/api/
```

Debe devolver:
```json
{"message":"IE Valdivia API - Running with Supabase (PostgreSQL)"}
```

### **2. Crear un post de prueba:**

```bash
curl -X POST http://localhost:8001/api/posts \
  -H "Content-Type: application/json" \
  -d '{
    "title": "✅ Prueba desde cPanel",
    "description": "Este post se guardó en Supabase!",
    "category": "noticias",
    "image": "https://via.placeholder.com/400x300",
    "type": "image"
  }'
```

### **3. Ver en Supabase:**

1. Ve a: https://app.supabase.com
2. Tu proyecto: xuqdqgrzcsnovgcqvubi
3. Table Editor → posts
4. Deberías ver el post creado

### **4. Probar desde el sitio:**

1. Abre: `https://tu-dominio.com`
2. Haz clic en "Publicar" o botón "+"
3. Crea una publicación
4. Debe guardarse SIN error 500
5. Abre desde otro dispositivo → debe aparecer

---

## 📊 **VERIFICAR EN SUPABASE**

Dashboard: https://app.supabase.com

**Ver datos:**
1. Table Editor → posts
2. Ver todas las publicaciones en tiempo real

**Ejecutar queries SQL:**
```sql
-- Ver todos los posts
SELECT * FROM posts ORDER BY created_at DESC;

-- Contar posts por categoría
SELECT category, COUNT(*) FROM posts GROUP BY category;

-- Ver posts recientes
SELECT title, created_at FROM posts ORDER BY created_at DESC LIMIT 10;
```

---

## 🐛 **SOLUCIÓN DE PROBLEMAS**

### **Error: Cannot connect to database**

1. Verificar `.env` tiene el connection string correcto:
```
DATABASE_URL=postgresql://postgres:212228Isa9Josiad%40@db.xuqdqgrzcsnovgcqvubi.supabase.co:5432/postgres
```

2. Verificar que el `@` está codificado como `%40`

3. Probar conexión desde terminal:
```bash
psql "postgresql://postgres:212228Isa9Josiad%40@db.xuqdqgrzcsnovgcqvubi.supabase.co:5432/postgres"
```

### **Error: 500 al publicar**

1. Ver logs del backend:
```bash
cat /home/tu_usuario/backend/backend.log
```

2. Buscar errores relacionados con Supabase

3. Verificar que la tabla `posts` existe en Supabase

### **Error: CORS**

Actualizar `.env`:
```
CORS_ORIGINS=https://tu-dominio.com,https://www.tu-dominio.com
```

Reiniciar backend:
```bash
pkill -f uvicorn
nohup python3 -m uvicorn server:app --host 0.0.0.0 --port 8001 > backend.log 2>&1 &
```

---

## 🔒 **SEGURIDAD**

### **1. Proteger .env en cPanel:**

Agregar a `.htaccess`:
```apache
<Files ".env">
    Order allow,deny
    Deny from all
</Files>
```

### **2. Actualizar CORS después de deployment:**

```env
CORS_ORIGINS=https://ie-valdivia.edu.co,https://www.ie-valdivia.edu.co
```

### **3. Activar SSL/HTTPS:**

En cPanel → SSL/TLS → Activar AutoSSL (Let's Encrypt)

---

## 📞 **SOPORTE**

**Si tienes problemas:**

1. **Verifica tipo de cPanel:**
   - Con Python → Sigue Opción 1
   - Sin Python → Sigue Opción 2 (Railway)

2. **Revisa logs:**
   - Backend: `cat backend.log`
   - Navegador: F12 → Console

3. **Verifica Supabase:**
   - Dashboard: https://app.supabase.com
   - Table Editor → posts debe existir

---

## ✅ **CHECKLIST FINAL**

- [ ] Proyecto descargado y extraído
- [ ] Backend subido a cPanel o Railway
- [ ] Frontend compilado (`npm run build`)
- [ ] `dist/` subido a `/public_html/`
- [ ] `.htaccess` configurado
- [ ] Backend ejecutándose (verificar con curl)
- [ ] SSL activado (HTTPS)
- [ ] Probado crear post desde el sitio
- [ ] Post visible en Supabase
- [ ] Post visible desde otros dispositivos

---

## 🎉 **¡LISTO!**

Tu proyecto está **100% configurado** para cPanel con Supabase.

**El botón "Publicar" funcionará perfectamente!** ✅  
**Los datos se guardan en Supabase!** ✅  
**Sincronización multi-dispositivo!** ✅

---

**¿Necesitas ayuda?** Lee `CPANEL_DEPLOYMENT.md` para más detalles.
