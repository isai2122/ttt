# 🚀 Guía Completa - Despliegue en cPanel

## ✅ **TU CONFIGURACIÓN SUPABASE**

- **Proyecto ID**: xuqdqgrzcsnovgcqvubi
- **URL**: https://xuqdqgrzcsnovgcqvubi.supabase.co
- **Connection String**: Ya configurado en el proyecto

---

## 📋 **ARQUITECTURA PARA CPANEL**

Tu hosting cPanel tiene 2 escenarios posibles:

### **Escenario 1: cPanel Compartido (Más Común)**
- ✅ Frontend (HTML/CSS/JS) → cPanel
- ⚠️ Backend (Python) → Necesita configuración especial

### **Escenario 2: cPanel con Python/SSH habilitado**
- ✅ Frontend → cPanel
- ✅ Backend → cPanel

---

## 🔍 **VERIFICAR QUÉ TIPO DE CPANEL TIENES**

### **Paso 1: Verificar acceso SSH**

1. Entra a cPanel
2. Busca "Terminal" o "SSH Access"
3. Si lo encuentras → Tienes Python habilitado
4. Si NO lo encuentras → Solo soporta frontend estático

### **Paso 2: Si tienes Terminal, verifica Python**

```bash
python3 --version
# Debe mostrar: Python 3.x.x

which python3
# Debe mostrar la ruta de Python
```

---

## 🎯 **OPCIÓN A: CPANEL CON PYTHON (VPS/Cloud)**

### **Paso 1: Preparar el Backend**

Ya está configurado con tu Supabase. Solo necesitas:

1. **Subir el proyecto via FTP/File Manager**
   - Carpeta: `/home/tu_usuario/backend/`
   
2. **Conectar via SSH y ejecutar:**

```bash
cd /home/tu_usuario/backend

# Instalar dependencias
pip3 install -r requirements.txt

# Ejecutar backend
nohup python3 -m uvicorn server:app --host 0.0.0.0 --port 8001 &
```

### **Paso 2: Configurar .htaccess para Proxy**

Crea `/home/tu_usuario/public_html/.htaccess`:

```apache
# Proxy para el backend
<IfModule mod_rewrite.c>
    RewriteEngine On
    
    # Redirigir /api a backend Python
    RewriteRule ^api/(.*)$ http://localhost:8001/api/$1 [P,L]
    
    # Frontend - SPA routing
    RewriteCond %{REQUEST_FILENAME} !-f
    RewriteCond %{REQUEST_FILENAME} !-d
    RewriteRule . /index.html [L]
</IfModule>
```

### **Paso 3: Subir Frontend**

1. Compilar el frontend localmente:
```bash
npm run build
```

2. Subir la carpeta `dist/` completa a:
```
/home/tu_usuario/public_html/
```

---

## 🎯 **OPCIÓN B: CPANEL COMPARTIDO (Sin Python)**

Si tu cPanel NO tiene Python, necesitas una solución híbrida.

### **Backend en Hosting Externo GRATUITO**

Dado que cPanel compartido no soporta Python, el backend DEBE ir en otro lugar.

**Opciones gratuitas SIN Vercel:**

#### **1. Railway.app (RECOMENDADO - GRATIS)**

```bash
# Instalar Railway CLI
npm install -g @railway/cli

# Login
railway login

# Desplegar backend
cd backend
railway init
railway up
```

**Configurar variables en Railway:**
```
DATABASE_URL=postgresql://postgres:212228Isa9Josiad%40@db.xuqdqgrzcsnovgcqvubi.supabase.co:5432/postgres
CORS_ORIGINS=*
```

Railway te dará una URL como: `https://tu-backend.railway.app`

#### **2. Render.com (GRATIS)**

1. Ve a: https://render.com
2. New → Web Service
3. Conecta tu repositorio o sube el backend
4. Build command: `pip install -r requirements.txt`
5. Start command: `uvicorn server:app --host 0.0.0.0 --port $PORT`
6. Agregar variable: `DATABASE_URL=postgresql://postgres:212228Isa9Josiad%40@db.xuqdqgrzcsnovgcqvubi.supabase.co:5432/postgres`

#### **3. PythonAnywhere (GRATIS)**

1. Ve a: https://www.pythonanywhere.com
2. Crea cuenta gratuita
3. Sube tu backend
4. Configura WSGI

### **Frontend en cPanel**

1. **Compilar frontend**:
```bash
npm run build
```

2. **Actualizar la URL del API**

Editar `/src/modules/Publish.js` y `/src/modules/News.js`:

```javascript
// Cambiar esto:
const apiUrl = '/api';

// Por esto (URL de tu backend en Railway/Render):
const apiUrl = 'https://tu-backend.railway.app/api';
```

3. **Recompilar**:
```bash
npm run build
```

4. **Subir a cPanel**:
   - Subir TODO el contenido de `dist/` a `/public_html/`

---

## 📁 **ESTRUCTURA EN CPANEL**

```
/home/tu_usuario/
├── public_html/              # Frontend
│   ├── index.html
│   ├── assets/
│   └── ...
└── backend/                  # (Solo si tienes Python)
    ├── server.py
    ├── requirements.txt
    └── .env
```

---

## 🔧 **CONFIGURAR DOMINIO EN CPANEL**

### **Paso 1: DNS**

En cPanel → Zone Editor:

```
Tipo: A
Host: @
Points to: [IP del servidor cPanel]
TTL: 14400

Tipo: A
Host: www
Points to: [IP del servidor cPanel]
TTL: 14400
```

### **Paso 2: SSL (HTTPS)**

En cPanel → SSL/TLS:
- Activar "AutoSSL" (Let's Encrypt gratis)
- Esperar 10-15 minutos

---

## 🧪 **PROBAR QUE FUNCIONA**

### **1. Probar Backend** (si está en cPanel):
```bash
curl https://tu-dominio.com/api/
```

Debe devolver:
```json
{"message":"IE Valdivia API - Running with Supabase (PostgreSQL)"}
```

### **2. Probar Frontend**:
```
https://tu-dominio.com
```

Debe cargar el sitio.

### **3. Probar Botón Publicar**:
1. Abre el sitio
2. Inicia sesión como admin
3. Haz clic en "Publicar"
4. Crea una publicación
5. Debe guardarse sin error 500

---

## 🐛 **SOLUCIÓN DE PROBLEMAS**

### **Error: "Cannot connect to database"**

**Causa**: Connection string incorrecto o firewall bloqueando.

**Solución**:
1. Verifica el `.env` tiene el connection string correcto:
   ```
   postgresql://postgres:212228Isa9Josiad%40@db.xuqdqgrzcsnovgcqvubi.supabase.co:5432/postgres
   ```
2. Verifica que la contraseña tenga `%40` en lugar de `@`
3. En Supabase → Settings → Database → Connection Pooling debe estar habilitado

---

### **Error: "500 Internal Server Error"**

**Causa**: Backend no está corriendo o hay error en el código.

**Solución**:
1. Si backend en cPanel:
   ```bash
   cd /home/tu_usuario/backend
   cat nohup.out  # Ver logs
   ```

2. Si backend en Railway/Render:
   - Ir al dashboard
   - Ver logs
   - Verificar que el deploy fue exitoso

---

### **Error: "CORS policy"**

**Causa**: CORS no configurado correctamente.

**Solución**:
1. En `.env` del backend:
   ```
   CORS_ORIGINS=https://tu-dominio.com,https://www.tu-dominio.com
   ```

2. Reiniciar backend

---

### **Error: "404 Not Found" en /api/**

**Causa**: Proxy no configurado correctamente en cPanel.

**Solución**:
1. Verifica `.htaccess` en `public_html`
2. Asegúrate que mod_rewrite está habilitado
3. Contacta soporte de hosting para habilitar mod_proxy

---

## 📊 **VERIFICAR DATOS EN SUPABASE**

1. Ve a: https://app.supabase.com
2. Selecciona tu proyecto: xuqdqgrzcsnovgcqvubi
3. Table Editor → posts
4. Deberías ver tus publicaciones

---

## 🔐 **SEGURIDAD**

### **1. Actualizar CORS_ORIGINS**

Después de configurar tu dominio, actualiza en `.env`:

```bash
CORS_ORIGINS=https://ie-valdivia.edu.co,https://www.ie-valdivia.edu.co
```

### **2. Permisos de Archivos en cPanel**

```
Carpetas: 755
Archivos: 644
.env: 600 (solo lectura para el dueño)
```

### **3. Proteger .env**

Agregar a `.htaccess`:

```apache
<Files ".env">
    Order allow,deny
    Deny from all
</Files>
```

---

## 📞 **NECESITAS AYUDA?**

**Si tu cPanel NO tiene Python:**
1. Pregunta a tu proveedor de hosting si pueden habilitarlo
2. O usa Railway/Render para el backend (gratis)

**Si tienes errores:**
1. Revisa logs del backend
2. Revisa la consola del navegador (F12)
3. Verifica connection string en `.env`

---

## ✅ **CHECKLIST DE DEPLOYMENT**

- [ ] Connection string de Supabase configurado en `.env`
- [ ] Tabla `posts` creada en Supabase (automática)
- [ ] Backend funcionando (cPanel o Railway/Render)
- [ ] Frontend compilado (`npm run build`)
- [ ] Archivos subidos a cPanel via FTP/File Manager
- [ ] `.htaccess` configurado para SPA routing
- [ ] SSL activado (HTTPS)
- [ ] Dominio apuntando a cPanel
- [ ] CORS configurado con tu dominio
- [ ] Probado: Backend responde en /api/
- [ ] Probado: Frontend carga correctamente
- [ ] Probado: Botón "Publicar" funciona
- [ ] Probado: Posts se guardan en Supabase
- [ ] Probado: Posts visibles desde otros dispositivos

---

## 🎉 **¡LISTO PARA PRODUCCIÓN!**

Tu sitio estará 100% funcional en cPanel con Supabase.

**NOTA IMPORTANTE**: Si tu cPanel es compartido y NO tiene Python, el backend DEBE ir en Railway, Render o PythonAnywhere (todos gratis).

---

**Última actualización**: Febrero 2026  
**Proyecto Supabase**: xuqdqgrzcsnovgcqvubi
