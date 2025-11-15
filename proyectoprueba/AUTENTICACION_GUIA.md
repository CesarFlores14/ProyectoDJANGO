# 🔐 Guía de Autenticación y Permisos del Proyecto

## Instalación y Configuración Inicial

### 1. Crear Usuarios y Permisos

Ejecuta el siguiente comando en PowerShell desde la carpeta del proyecto:

```powershell
cd 'C:\Users\User\Desktop\PWEB_DJANGO\proyectoprueba'
.\env\Scripts\Activate.ps1
python manage.py setup_users
```

Este comando creará automáticamente:
- **usuario1** (contraseña: 123456) - Permisos CRUD completo
- **usuario2** (contraseña: 123456) - Permisos RU (Lectura y Actualización)
- **tecnico01** (contraseña: 123456) - Acceso admin con permisos RU (solo leer y modificar)

### 2. Crear o Resetear Superusuario (admin)

Si aún no existe el usuario admin:

```powershell
python manage.py createsuperuser
```

O si necesitas resetear la contraseña:

```powershell
python manage.py changepassword admin
```

## 🌐 Rutas Disponibles

### Para App Prueba (Autenticación):
- **http://127.0.0.1:8000/** - Página inicial
- **http://127.0.0.1:8000/login/** - Formulario de login
- **http://127.0.0.1:8000/dashboard/** - Dashboard (solo usuarios autenticados)
- **http://127.0.0.1:8000/logout/** - Cerrar sesión

### Para Admin:
- **http://127.0.0.1:8000/admin/** - Panel administrativo

## 👥 Usuarios y Permisos

### App Prueba (Sistema de Registros)

| Usuario | Contraseña | Permisos | Acceso |
|---------|-----------|----------|--------|
| usuario1 | 123456 | CRUD | Crear, Leer, Actualizar, Eliminar |
| usuario2 | 123456 | RU | Solo Leer y Actualizar |

**Acceso a través de:**
- Login: http://127.0.0.1:8000/login/
- Dashboard: http://127.0.0.1:8000/dashboard/

### App Admin (Sistema de Ventas)

| Usuario | Contraseña | Nivel | Permisos | Tablas |
|---------|-----------|-------|----------|--------|
| admin | [Establecido] | Superusuario | CRUD | Todas: Clientes, Tiendas, Compras |
| tecnico01 | 123456 | Staff | R + U | Clientes, Tiendas, Compras (sin crear/eliminar) |

**Permisos específicos de tecnico01:**
- ✓ Ver (Read) clientes, tiendas y compras
- ✓ Actualizar (Update) clientes, tiendas y compras
- ✗ Crear (Create) nuevos registros
- ✗ Eliminar (Delete) registros

## 🔐 Características de Seguridad

### En App Prueba:
- Validación de usuario/contraseña en login
- Protección de rutas con `@login_required`
- Cierre de sesión seguro
- Mensajes de éxito/error

### En Admin:
- Sistema de permisos basado en Django
- tecnico01 no puede ver botones "Agregar" ni "Eliminar"
- Restricción de operaciones a nivel de base de datos
- Solo admin (superusuario) tiene acceso CRUD completo

## 🧪 Flujo de Prueba

### Prueba 1: App Prueba - Usuario CRUD
1. Ve a http://127.0.0.1:8000/
2. Haz clic en "Iniciar Sesión"
3. Ingresa: usuario1 / 123456
4. Verás el dashboard con permisos CRUD
5. Acceso a "Registrar Cliente" y "Registrar Equipo"
6. Haz clic en "Cerrar Sesión"

### Prueba 2: App Prueba - Usuario RU
1. Ve a http://127.0.0.1:8000/
2. Haz clic en "Iniciar Sesión"
3. Ingresa: usuario2 / 123456
4. Verás el dashboard con permisos RU (Lectura y Actualización)
5. Las opciones de crear/eliminar estarán restringidas
6. Haz clic en "Cerrar Sesión"

### Prueba 3: Admin - Usuario Técnico
1. Ve a http://127.0.0.1:8000/admin/
2. Ingresa: tecnico01 / 123456
3. Verás las tablas: Clientes, Tiendas, Compras
4. **No verás** los botones "Agregar nuevo" o iconos de eliminar
5. Puedes editar registros existentes usando "Editar"
6. No puedes crear ni eliminar registros

### Prueba 4: Admin - Usuario Admin
1. Ve a http://127.0.0.1:8000/admin/
2. Ingresa: admin / [contraseña establecida]
3. Tienes acceso completo (CRUD) a todas las tablas
4. Ves todos los botones: Agregar, Editar, Eliminar

## 📋 Resumen

**Sistema de autenticación completamente funcional con:**
- ✅ Login/Logout en app prueba
- ✅ Dashboard personalizado por usuario
- ✅ Permisos diferenciados (CRUD vs RU)
- ✅ Admin con usuario técnico con acceso limitado
- ✅ Interfaz segura y amigable

---

**Última actualización:** Noviembre 2025
