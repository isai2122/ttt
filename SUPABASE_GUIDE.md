# 🚀 Guía de Configuración - Supabase + IE Valdivia

## ✅ **POR QUÉ SUPABASE ES MEJOR**

- ✅ **100% GRATIS** - 500MB de base de datos PostgreSQL
- ✅ **MÁS FÁCIL** de configurar que MongoDB
- ✅ **MÁS RÁPIDO** - PostgreSQL es más eficiente
- ✅ **DASHBOARD VISUAL** - Ver tus datos en tiempo real
- ✅ **AUTENTICACIÓN INCLUIDA** (si la necesitas después)
- ✅ **API REST automática** - Bonus si la necesitas

---

## 🔥 **CONFIGURACIÓN EN 5 MINUTOS**

### **Paso 1: Crear Proyecto en Supabase**

1. Ve a: https://supabase.com/
2. Clic en **"Start your project"**
3. Clic en **"New project"**
4. Configurar:
   - **Name**: `ie-valdivia`
   - **Database Password**: (Genera una segura o usa: `IEValdivia2026`)
   - **Region**: Elige la más cercana (ej: South America)
   - **Pricing Plan**: **FREE** (ya está seleccionado)
5. Clic en **"Create new project"** 
6. Espera 1-2 minutos mientras se crea

---

### **Paso 2: Obtener Connection String**

1. En el dashboard de Supabase, ve a **Settings** (⚙️) en la barra lateral
2. Clic en **"Database"**
3. Busca la sección **"Connection string"**
4. Selecciona **"URI"** (no session pooling)
5. Copia el string, se ve así:

```
postgresql://postgres.xxxxxxxxxxxxx:[YOUR-PASSWORD]@aws-0-us-east-1.pooler.supabase.com:6543/postgres
```

6. **Reemplaza `[YOUR-PASSWORD]`** con la contraseña que usaste en el Paso 1

---

### **Paso 3: La Base de Datos se Crea AUTOMÁTICAMENTE**

🎉 **¡No necesitas crear tablas manualmente!**

El backend crea la tabla `posts` automáticamente al iniciar. Pero si quieres verificar o crearla manualmente:

1. En Supabase, ve a **"SQL Editor"** en la barra lateral
2. Pega este código:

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

CREATE INDEX IF NOT EXISTS idx_posts_created_at 
ON posts(created_at DESC);
```

3. Clic en **"Run"** (▶️)
4. Deberías ver: "Success. No rows returned"

---

### **Paso 4: Configurar Variables de Entorno**

**Para desarrollo local**, crea `/backend/.env`:

```bash
DATABASE_URL=postgresql://postgres.xxxxx:[PASSWORD]@aws-0-us-east-1.pooler.supabase.com:6543/postgres
CORS_ORIGINS=*
```

**Para Vercel/producción**, agrega en:
- Settings → Environment Variables:

```
DATABASE_URL=postgresql://postgres.xxxxx:[PASSWORD]@aws-0-us-east-1.pooler.supabase.com:6543/postgres
CORS_ORIGINS=https://tu-dominio.vercel.app
```

---

## 🧪 **PROBAR QUE FUNCIONA**

### **1. Instalar dependencias:**

```bash
cd backend
pip install -r requirements.txt
```

### **2. Ejecutar el backend:**

```bash
uvicorn server:app --reload --port 8001
```

### **3. Probar el API:**

```bash
# Health check
curl http://localhost:8001/api/

# Crear un post de prueba
curl -X POST http://localhost:8001/api/posts \
  -H "Content-Type: application/json" \
  -d '{
    "title": "✅ Prueba con Supabase",
    "description": "Este post se guardó en Supabase PostgreSQL!",
    "category": "noticias",
    "image": "https://via.placeholder.com/400x300",
    "type": "image"
  }'

# Ver todos los posts
curl http://localhost:8001/api/posts
```

Si todo funciona, deberías ver el post creado! 🎉

---

## 📊 **VER TUS DATOS EN SUPABASE**

1. Ve al dashboard de Supabase
2. Clic en **"Table Editor"** en la barra lateral
3. Selecciona la tabla **"posts"**
4. ¡Verás todos tus posts en tiempo real!

Puedes:
- ✅ Ver datos
- ✅ Editar manualmente
- ✅ Eliminar datos
- ✅ Exportar a CSV

---

## 🌐 **DESPLEGAR EN VERCEL**

### **Paso 1: Instalar Vercel CLI**

```bash
npm install -g vercel
```

### **Paso 2: Login y desplegar**

```bash
# Login
vercel login

# Desplegar
vercel
```

### **Paso 3: Configurar variables de entorno**

En tu proyecto de Vercel:
1. Settings → Environment Variables
2. Agregar:

```
DATABASE_URL=postgresql://postgres.xxxxx:[PASSWORD]@aws-0-us-east-1.pooler.supabase.com:6543/postgres
CORS_ORIGINS=https://tu-proyecto.vercel.app
```

### **Paso 4: Redesplegar**

```bash
vercel --prod
```

---

## 🔒 **SEGURIDAD IMPORTANTE**

### **⚠️ NUNCA compartas públicamente:**
- Tu `DATABASE_URL` completo
- La contraseña de Supabase
- Los archivos `.env`

### **✅ Buenas prácticas:**
- Usa `.env.example` para compartir templates
- Agrega `.env` al `.gitignore`
- Usa variables de entorno en Vercel
- Configura CORS_ORIGINS con tu dominio real en producción

---

## 🆘 **SOLUCIÓN DE PROBLEMAS**

### **Error: "connection refused"**

**Causa**: Connection string incorrecto o contraseña incorrecta.

**Solución**:
1. Ve a Supabase → Settings → Database
2. Verifica que copiaste el connection string correcto
3. Asegúrate de reemplazar `[YOUR-PASSWORD]`
4. La contraseña NO debe tener espacios

---

### **Error: "relation 'posts' does not exist"**

**Causa**: La tabla posts no se creó.

**Solución**:
1. Ve a Supabase → SQL Editor
2. Ejecuta el script SQL del Paso 3
3. Reinicia el backend

---

### **Error: "SSL connection required"**

**Causa**: Supabase requiere SSL por seguridad.

**Solución**: Agrega `?sslmode=require` al final del connection string:

```
postgresql://postgres.xxxxx:[PASSWORD]@aws-0-us-east-1.pooler.supabase.com:6543/postgres?sslmode=require
```

---

### **Los posts no aparecen en otros dispositivos**

**Causa**: Estás usando localStorage en lugar del backend.

**Solución**: Verifica que el frontend esté haciendo llamadas a `/api/posts` y no usando localStorage.

---

## 📈 **MONITOREO**

En Supabase Dashboard puedes ver:

1. **Database** → Número de conexiones activas
2. **API** → Número de requests
3. **SQL Editor** → Ejecutar queries personalizadas
4. **Logs** → Ver logs del sistema

---

## 💡 **VENTAJAS DE SUPABASE**

### **vs MongoDB Atlas:**
- ✅ Más fácil de configurar (sin IPs whitelisting)
- ✅ SQL es más conocido y fácil de debuggear
- ✅ Dashboard más intuitivo
- ✅ Mejor performance para relaciones

### **vs MySQL tradicional:**
- ✅ Gratis y en la nube
- ✅ No necesitas hosting propio
- ✅ Escalable automáticamente
- ✅ Backups automáticos

---

## 🎯 **LÍMITES DEL PLAN GRATUITO**

- ✅ **500 MB** de base de datos (suficiente para miles de posts)
- ✅ **1 GB** de transferencia por mes
- ✅ **50,000** requests por mes
- ✅ **2 proyectos** simultáneos
- ✅ **7 días** de backups

**Para este proyecto**: MÁS QUE SUFICIENTE 🎉

---

## 📝 **QUERIES ÚTILES**

### **Ver cuántos posts hay:**
```sql
SELECT COUNT(*) FROM posts;
```

### **Ver posts por categoría:**
```sql
SELECT category, COUNT(*) 
FROM posts 
GROUP BY category;
```

### **Posts más recientes:**
```sql
SELECT title, created_at 
FROM posts 
ORDER BY created_at DESC 
LIMIT 10;
```

### **Limpiar todos los posts (cuidado!):**
```sql
DELETE FROM posts;
```

---

## ✅ **CHECKLIST FINAL**

- [ ] Proyecto creado en Supabase
- [ ] Connection string copiado
- [ ] Contraseña reemplazada en el string
- [ ] Variable `DATABASE_URL` configurada en `.env`
- [ ] Backend instalado (`pip install -r requirements.txt`)
- [ ] Backend ejecutándose sin errores
- [ ] Tabla `posts` creada (automática o manual)
- [ ] Test curl exitoso (crear y listar posts)
- [ ] Frontend conectado al backend
- [ ] Botón "Publicar" funciona
- [ ] Posts se guardan en Supabase
- [ ] Posts visibles desde otros dispositivos
- [ ] Proyecto desplegado en Vercel
- [ ] Variables de entorno configuradas en Vercel

---

## 🎉 **¡LISTO!**

Tu proyecto ahora usa Supabase (PostgreSQL) en lugar de MongoDB.

**Beneficios:**
- ✅ Más rápido
- ✅ Más fácil
- ✅ Más confiable
- ✅ Mejor para escalar

**¡El botón "Publicar" funcionará perfectamente!** 🚀

---

## 📞 **SOPORTE**

- **Documentación Supabase**: https://supabase.com/docs
- **Dashboard**: https://app.supabase.com
- **Discord Supabase**: https://discord.supabase.com

---

**Versión**: 3.0.0 - CON SUPABASE  
**Última actualización**: Febrero 2026
