# 🔴 IMPORTANTE: Necesito el Connection String Correcto de Supabase

## 📝 **CÓMO OBTENER EL CONNECTION STRING CORRECTO**

### **Paso 1: Ir a tu Proyecto Supabase**

1. Ve a: https://app.supabase.com
2. Selecciona tu proyecto: **xuqdqgrzcsnovgcqvubi**

### **Paso 2: Ir a Database Settings**

1. Haz clic en **"Settings"** (⚙️) en la barra lateral izquierda
2. Haz clic en **"Database"**
3. Scroll hacia abajo hasta **"Connection string"**

### **Paso 3: Seleccionar el Modo Correcto**

Hay 3 opciones, necesito que copies **URI** con estas características:

#### **Opción 1: Session mode (RECOMENDADO para cPanel)**
- Transaction pooler
- Port: **5432**
- Copia el string que dice:
  ```
  postgresql://postgres.[PROJECT-REF]:[YOUR-PASSWORD]@aws-0-[REGION].pooler.supabase.com:5432/postgres
  ```

#### **Opción 2: Transaction mode**
- Port: **6543**
- Copia el string que dice:
  ```
  postgresql://postgres.[PROJECT-REF]:[YOUR-PASSWORD]@aws-0-[REGION].pooler.supabase.com:6543/postgres
  ```

### **Paso 4: Reemplazar la Contraseña**

El string que copies tendrá `[YOUR-PASSWORD]`, reemplázalo con:
```
212228Isa9Josiad@
```

**PERO OJO**: El `@` debe estar codificado como `%40`, entonces la contraseña final es:
```
212228Isa9Josiad%40
```

---

## ✅ **EJEMPLOS DE CÓMO SE VE**

### **Correcto** (Session mode - Port 5432):
```
postgresql://postgres.xuqdqgrzcsnovgcqvubi:212228Isa9Josiad%40@aws-0-us-east-1.pooler.supabase.com:5432/postgres
```

### **Correcto** (Transaction mode - Port 6543):
```
postgresql://postgres.xuqdqgrzcsnovgcqvubi:212228Isa9Josiad%40@aws-0-us-east-1.pooler.supabase.com:6543/postgres
```

### **Correcto** (Direct connection - Sin pooler):
```
postgresql://postgres:212228Isa9Josiad%40@db.xuqdqgrzcsnovgcqvubi.supabase.co:5432/postgres
```

---

## 📸 **CAPTURA DE PANTALLA DE DÓNDE ESTÁ**

En Supabase, se ve así:

```
Connection string
┌─────────────────────────────────────────────┐
│ Session mode ▼                               │
├─────────────────────────────────────────────┤
│ URI                                          │
│ postgresql://postgres.xuqdqgrzcsnovgcqvubi...│
│                                              │
│ Transaction mode                             │
│ postgresql://postgres.xuqdqgrzcsnovgcqvubi...│
└─────────────────────────────────────────────┘
```

---

## 🎯 **LO QUE NECESITO**

**Copia EXACTAMENTE el connection string** que aparece en:

**Supabase → Settings → Database → Connection string → URI (Session mode)**

Y pégalo aquí, ya con la contraseña reemplazada.

Debe verse algo así:
```
postgresql://postgres.xuqdqgrzcsnovgcqvubi:212228Isa9Josiad%40@aws-0-us-east-1.pooler.supabase.com:PUERTO/postgres
```

Donde:
- `xuqdqgrzcsnovgcqvubi` = Tu project ref
- `212228Isa9Josiad%40` = Tu contraseña (con @ codificado)
- `aws-0-us-east-1.pooler.supabase.com` = El pooler
- `PUERTO` = 5432 o 6543

---

## ⚠️ **ERRORES COMUNES**

### **❌ INCORRECTO** - Solo el dominio:
```
db.xuqdqgrzcsnovgcqvubi.supabase.co
```

### **❌ INCORRECTO** - Sin usuario:
```
postgresql://db.xuqdqgrzcsnovgcqvubi.supabase.co:5432/postgres
```

### **❌ INCORRECTO** - Sin codificar la @:
```
postgresql://postgres:212228Isa9Josiad@@db.xuqdqgrzcsnovgcqvubi.supabase.co:5432/postgres
```

### **✅ CORRECTO**:
```
postgresql://postgres.xuqdqgrzcsnovgcqvubi:212228Isa9Josiad%40@aws-0-us-east-1.pooler.supabase.com:5432/postgres
```

---

## 🚀 **CUANDO ME LO DES**

En cuanto me des el connection string correcto:
1. Lo configuro en el proyecto
2. Pruebo la conexión
3. Creo el ZIP final para cPanel
4. Te doy instrucciones de deployment

---

**¿Dónde lo pego?**
Justo pégalo en el chat como respuesta a este mensaje.
