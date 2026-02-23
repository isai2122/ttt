# 🚀 Guía de Despliegue - Portal IE Valdivia

## ⚠️ **IMPORTANTE: Configuración de MongoDB**

Este proyecto requiere una base de datos MongoDB para funcionar correctamente. **Sin MongoDB, el botón de publicar NO funcionará** y los datos no persistirán.

## 📋 Opciones de Despliegue

### Opción 1: Vercel con MongoDB Atlas (Recomendado)

#### Paso 1: Configurar MongoDB Atlas

1. Crear cuenta gratuita en [MongoDB Atlas](https://www.mongodb.com/cloud/atlas)
2. Crear un nuevo cluster (el tier gratuito funciona perfectamente)
3. En "Database Access", crear un usuario de base de datos:
   - Username: `ievaldivia`
   - Password: (genera una contraseña segura y guárdala)
4. En "Network Access", agregar: `0.0.0.0/0` (permite acceso desde cualquier IP)
5. En "Database", hacer clic en "Connect" → "Connect your application"
6. Copiar la connection string, se verá similar a:
   ```
   mongodb+srv://ievaldivia:<password>@cluster0.xxxxx.mongodb.net/?retryWrites=true&w=majority
   ```
7. Reemplazar `<password>` con tu contraseña real

#### Paso 2: Configurar Variables de Entorno en Vercel

1. En tu proyecto de Vercel, ir a **Settings** → **Environment Variables**
2. Agregar las siguientes variables:

```bash
# MongoDB Configuration
MONGO_URL=mongodb+srv://ievaldivia:<TU_PASSWORD>@cluster0.xxxxx.mongodb.net/?retryWrites=true&w=majority
DB_NAME=ie_valdivia

# CORS Configuration (tu dominio de Vercel)
CORS_ORIGINS=https://tu-proyecto.vercel.app,https://*.vercel.app
```

**IMPORTANTE**: Reemplaza `<TU_PASSWORD>` con la contraseña real de MongoDB Atlas.

#### Paso 3: Desplegar a Vercel

```bash
# Instalar Vercel CLI
npm install -g vercel

# Desplegar
vercel

# Para producción
vercel --prod
```

#### Paso 4: Verificar que Funciona

1. Visita tu sitio en Vercel
2. Inicia sesión como admin (si tienes autenticación)
3. Intenta crear una publicación
4. Abre la consola del navegador (F12) → pestaña Network
5. Busca la petición a `/api/posts` - debe devolver status 200 (no 500)
6. Refresca la página desde otro dispositivo - debe mostrar la publicación

### Opción 2: Hosting tradicional (cPanel/Hostinger/etc)

**⚠️ IMPORTANTE**: El hosting tradicional generalmente NO soporta Python/FastAPI directamente. Necesitarás:

#### Solución A: Usar Vercel solo para el backend

1. Despliega solo el backend (`/api` folder) en Vercel con MongoDB Atlas
2. Despliega el frontend compilado (`dist/`) en tu hosting tradicional
3. En tu hosting, actualiza `.env` para apuntar al backend de Vercel:
   ```bash
   VITE_API_URL=https://tu-backend.vercel.app/api
   ```

#### Solución B: VPS con MongoDB (Avanzado)

Si tienes un VPS (DigitalOcean, Linode, etc.):

1. Instalar MongoDB:
   ```bash
   # Ubuntu/Debian
   sudo apt update
   sudo apt install mongodb
   sudo systemctl start mongodb
   sudo systemctl enable mongodb
   ```

2. Configurar `.env`:
   ```bash
   MONGO_URL=mongodb://localhost:27017
   DB_NAME=ie_valdivia
   CORS_ORIGINS=*
   ```

3. Instalar dependencias y ejecutar:
   ```bash
   # Backend
   cd api
   pip install -r requirements.txt
   uvicorn index:app --host 0.0.0.0 --port 8001

   # Frontend (en otra terminal)
   cd /
   npm run build
   # Servir la carpeta dist/ con Nginx o Apache
   ```

## 🔧 Solución de Problemas

### Error 500 en `/api/posts`

**Causa**: MongoDB no está configurado o la conexión falló.

**Solución**:
1. Verifica que `MONGO_URL` esté configurado en las variables de entorno
2. Verifica que la contraseña en MONGO_URL sea correcta (sin caracteres especiales sin escapar)
3. Verifica que tu IP esté permitida en MongoDB Atlas (Network Access)
4. Revisa los logs de Vercel/servidor para ver el error exacto

### Error 404 en `placeholder.png`

**Causa**: Rutas de assets incorrectas.

**Solución**: Ya corregido en esta versión. Los assets ahora usan rutas relativas correctas.

### Los datos no persisten entre dispositivos

**Causa**: Estás usando localStorage en lugar del backend.

**Solución**: Verifica que:
1. El código esté usando `fetch('/api/posts')` y no `localStorage.getItem('posts')`
2. El backend esté respondiendo correctamente (status 200)
3. MongoDB esté conectado correctamente

### El botón publicar no funciona

**Causa**: El frontend no puede conectar con el backend.

**Solución**:
1. Abre la consola del navegador (F12)
2. Busca errores de CORS o de red
3. Verifica que `CORS_ORIGINS` incluya tu dominio
4. Verifica que las rutas del API sean correctas (`/api/posts`)

## 📱 Probar en Múltiples Dispositivos

1. Despliega el sitio
2. Desde dispositivo 1 (ej: computadora):
   - Inicia sesión como admin
   - Crea una publicación
3. Desde dispositivo 2 (ej: celular):
   - Abre el sitio
   - Debes ver la publicación creada
   - Si no aparece, revisa la consola para errores

## 🎯 Checklist de Despliegue

- [ ] MongoDB Atlas configurado
- [ ] Connection string de MongoDB copiado
- [ ] Variables de entorno configuradas en Vercel
- [ ] Backend desplegado y respondiendo en `/api/`
- [ ] Frontend desplegado y cargando correctamente
- [ ] Botón publicar funciona sin error 500
- [ ] Las publicaciones se guardan en MongoDB
- [ ] Las publicaciones son visibles desde otros dispositivos
- [ ] CORS configurado correctamente
- [ ] Assets (imágenes/logo) cargan correctamente

## 🔗 Enlaces Útiles

- [MongoDB Atlas](https://www.mongodb.com/cloud/atlas)
- [Vercel](https://vercel.com)
- [Documentación FastAPI](https://fastapi.tiangolo.com/)
- [Documentación Vite](https://vitejs.dev/)

## 📞 Soporte

Si tienes problemas:
1. Revisa los logs de Vercel (o tu hosting)
2. Revisa la consola del navegador (F12)
3. Verifica que todas las variables de entorno estén configuradas
4. Asegúrate de que MongoDB Atlas esté en el tier gratuito (M0)

---

**Nota**: La versión actual del código ya está optimizada para funcionar correctamente en producción. Solo necesitas configurar MongoDB Atlas y las variables de entorno en Vercel.
