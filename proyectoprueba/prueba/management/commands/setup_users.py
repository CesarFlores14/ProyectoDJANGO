from django.core.management.base import BaseCommand
from django.contrib.auth.models import User, Group, Permission
from django.contrib.contenttypes.models import ContentType
from appVentas.models import Cliente, Tienda, Compra


class Command(BaseCommand):
    help = 'Crea usuarios y permisos para la aplicación'

    def handle(self, *args, **options):
        self.stdout.write("Creando usuarios y permisos...")

        # ============ CREAR USUARIOS PARA APP PRUEBA ============
        
        # Usuario 1 - CRUD completo
        user1, created = User.objects.get_or_create(
            username='usuario1',
            defaults={
                'email': 'usuario1@example.com',
                'is_active': True
            }
        )
        if created:
            user1.set_password('123456')
            user1.save()
            self.stdout.write(self.style.SUCCESS('✓ Usuario "usuario1" creado (CRUD)'))
        else:
            self.stdout.write('Usuario "usuario1" ya existe')

        # Usuario 2 - RU (Lectura y Actualización)
        user2, created = User.objects.get_or_create(
            username='usuario2',
            defaults={
                'email': 'usuario2@example.com',
                'is_active': True
            }
        )
        if created:
            user2.set_password('123456')
            user2.save()
            self.stdout.write(self.style.SUCCESS('✓ Usuario "usuario2" creado (RU)'))
        else:
            self.stdout.write('Usuario "usuario2" ya existe')

        # ============ CREAR USUARIO TÉCNICO PARA ADMIN ============
        
        tecnico, created = User.objects.get_or_create(
            username='tecnico01',
            defaults={
                'email': 'tecnico01@example.com',
                'is_active': True,
                'is_staff': True,  # Necesario para acceder al admin
            }
        )
        if created:
            tecnico.set_password('123456')
            tecnico.save()
            self.stdout.write(self.style.SUCCESS('✓ Usuario "tecnico01" creado (RU en admin)'))
        else:
            tecnico.is_staff = True  # Asegurar que es staff si ya existía
            tecnico.save()
            self.stdout.write('Usuario "tecnico01" ya existe, actualizando permisos...')

        # ============ CONFIGURAR PERMISOS PARA ADMIN ============
        
        # Obtener content types para Cliente, Tienda, Compra
        cliente_ct = ContentType.objects.get_for_model(Cliente)
        tienda_ct = ContentType.objects.get_for_model(Tienda)
        compra_ct = ContentType.objects.get_for_model(Compra)

        # Obtener o crear permisos (view y change solo)
        view_cliente, _ = Permission.objects.get_or_create(
            content_type=cliente_ct,
            codename='view_cliente',
            defaults={'name': 'Can view cliente'}
        )
        change_cliente, _ = Permission.objects.get_or_create(
            content_type=cliente_ct,
            codename='change_cliente',
            defaults={'name': 'Can change cliente'}
        )
        
        view_tienda, _ = Permission.objects.get_or_create(
            content_type=tienda_ct,
            codename='view_tienda',
            defaults={'name': 'Can view tienda'}
        )
        change_tienda, _ = Permission.objects.get_or_create(
            content_type=tienda_ct,
            codename='change_tienda',
            defaults={'name': 'Can change tienda'}
        )
        
        view_compra, _ = Permission.objects.get_or_create(
            content_type=compra_ct,
            codename='view_compra',
            defaults={'name': 'Can view compra'}
        )
        change_compra, _ = Permission.objects.get_or_create(
            content_type=compra_ct,
            codename='change_compra',
            defaults={'name': 'Can change compra'}
        )

        # Asignar permisos a tecnico01 (solo view y change, sin add y delete)
        permisos = [
            view_cliente, change_cliente,
            view_tienda, change_tienda,
            view_compra, change_compra,
        ]
        tecnico.user_permissions.set(permisos)
        self.stdout.write(self.style.SUCCESS('✓ Permisos R+U asignados a "tecnico01"'))
        
        # Mostrar resumen de permisos asignados
        self.stdout.write(self.style.WARNING('\n📋 Permisos asignados a tecnico01:'))
        self.stdout.write('  • Ver (View) - Clientes')
        self.stdout.write('  • Cambiar (Change) - Clientes')
        self.stdout.write('  • Ver (View) - Tiendas')
        self.stdout.write('  • Cambiar (Change) - Tiendas')
        self.stdout.write('  • Ver (View) - Compras')
        self.stdout.write('  • Cambiar (Change) - Compras')

        self.stdout.write(self.style.SUCCESS('\n✅ Usuarios y permisos configurados correctamente'))
        self.stdout.write(self.style.WARNING('\n📝 Credenciales de acceso:'))
        self.stdout.write('  usuario1 / 123456 (CRUD en app prueba)')
        self.stdout.write('  usuario2 / 123456 (RU en app prueba)')
        self.stdout.write('  tecnico01 / 123456 (R+U en admin - Ver y Modificar)')
        self.stdout.write('  admin / [contraseña establecida] (CRUD en admin)')

