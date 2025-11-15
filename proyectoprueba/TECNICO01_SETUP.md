# 🔑 Configuración de Permisos para tecnico01 en Admin

## Problema
El usuario `tecnico01` al iniciar sesión en `/admin/` ve el mensaje:
> "Administración del sitio, No cuenta con permiso para ver ni editar nada"

## Solución Completa

### Paso 1: Ejecutar el Script de Setup
Abre PowerShell en la carpeta del proyecto y ejecuta:

```powershell
cd 'C:\Users\User\Desktop\PWEB_DJANGO\proyectoprueba'
.\env\Scripts\Activate.ps1
python manage.py setup_users
```

Este comando:
- ✓ Crea usuario `tecnico01` con `is_staff=True`
- ✓ Asigna permisos de lectura (view) a Clientes, Tiendas, Compras
- ✓ Asigna permisos de actualización (change) a Clientes, Tiendas, Compras
- ✓ **NO** asigna permisos de creación (add) ni eliminación (delete)

### Paso 2: (Opcional) Ejecutar Script de Asignación de Permisos
Si necesitas reasignar o verificar los permisos:

```powershell
python manage.py assign_tecnico_perms
```

### Paso 3: Ejecutar Migraciones (si es necesario)
```powershell
python manage.py migrate
```

### Paso 4: Reiniciar el Servidor
```powershell
python manage.py runserver
```

### Paso 5: Probar Acceso como tecnico01
1. Ve a http://127.0.0.1:8000/admin/
2. Ingresa:
   - **Usuario:** tecnico01
   - **Contraseña:** 123456

3. Deberías ver:
   - ✓ **Clientes** - Con permisos de Ver y Editar
   - ✓ **Tiendas** - Con permisos de Ver y Editar
   - ✓ **Compras** - Con permisos de Ver y Editar

## ¿Qué Permisos Tiene tecnico01?

### ✅ PUEDE HACER:
- Ver lista de Clientes, Tiendas, Compras
- Abrir y editar registros individuales
- Guardar cambios en registros existentes
- Buscar y filtrar registros

### ❌ NO PUEDE HACER:
- Crear nuevos registros (botón "Agregar" no aparece)
- Eliminar registros (botones de eliminar no aparecen)
- Acceder a otros modelos o aplicaciones

## Permisos Específicos Asignados

| Modelo | Permission Code | Descripción |
|--------|-----------------|-------------|
| Cliente | `view_cliente` | Ver/Listar clientes |
| Cliente | `change_cliente` | Editar clientes existentes |
| Tienda | `view_tienda` | Ver/Listar tiendas |
| Tienda | `change_tienda` | Editar tiendas existentes |
| Compra | `view_compra` | Ver/Listar compras |
| Compra | `change_compra` | Editar compras existentes |

## Solución de Problemas

### Problema: Aún veo "No cuenta con permiso..."
**Solución:**
1. Verifica que `tecnico01` tenga `is_staff=True`:
```powershell
python manage.py shell
>>> from django.contrib.auth.models import User
>>> u = User.objects.get(username='tecnico01')
>>> print(f"is_staff: {u.is_staff}, is_active: {u.is_active}")
>>> exit()
```

2. Si `is_staff=False`, ejecuta:
```powershell
python manage.py shell
>>> from django.contrib.auth.models import User
>>> u = User.objects.get(username='tecnico01')
>>> u.is_staff = True
>>> u.is_active = True
>>> u.save()
>>> print("Usuario actualizado")
>>> exit()
```

3. Luego ejecuta:
```powershell
python manage.py setup_users
python manage.py assign_tecnico_perms
```

### Problema: Puedo editar pero no veo los campos
**Solución:**
- Verifica que el usuario tenga permiso `change_` para el modelo
- Los campos en `fields` del ModelAdmin deben ser accesibles
- Recarga la página del navegador (Ctrl + F5)

### Problema: Veo las tablas pero no puedo editar
**Solución:**
1. Verifica permisos con:
```powershell
python manage.py shell
>>> from django.contrib.auth.models import User
>>> u = User.objects.get(username='tecnico01')
>>> for perm in u.user_permissions.all():
...     print(f"{perm.content_type.model}: {perm.codename}")
>>> exit()
```

2. Si faltan permisos, reasigna:
```powershell
python manage.py assign_tecnico_perms
```

## Verificación Final

Después de completar los pasos, verifica que:

1. **En Shell de Django:**
```powershell
python manage.py shell
>>> from django.contrib.auth.models import User
>>> tecnico = User.objects.get(username='tecnico01')
>>> print(f"✓ Usuario existe: {tecnico.username}")
>>> print(f"✓ Es staff: {tecnico.is_staff}")
>>> print(f"✓ Está activo: {tecnico.is_active}")
>>> print(f"✓ Permisos: {tecnico.user_permissions.count()}")
>>> for p in tecnico.user_permissions.all():
...     print(f"  - {p}")
>>> exit()
```

2. **En Admin:**
   - Inicia sesión como `tecnico01 / 123456`
   - Verifica que ves: Clientes, Tiendas, Compras
   - Intenta editar un registro
   - Verifica que NO ves botón "Agregar nuevo" ni opciones de eliminar

---

**¡Listo! Ahora tecnico01 tiene acceso R+U (Lectura y Actualización) en el admin** ✅
