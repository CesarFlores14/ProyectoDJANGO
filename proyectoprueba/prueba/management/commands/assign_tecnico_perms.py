from django.core.management.base import BaseCommand
from django.contrib.auth.models import User, Permission
from django.contrib.contenttypes.models import ContentType
from appVentas.models import Cliente, Tienda, Compra


class Command(BaseCommand):
    help = 'Asigna permisos de lectura y actualización a tecnico01 para el admin'

    def handle(self, *args, **options):
        self.stdout.write("Asignando permisos a tecnico01...")

        # Obtener usuario tecnico01
        try:
            tecnico = User.objects.get(username='tecnico01')
        except User.DoesNotExist:
            self.stdout.write(self.style.ERROR('❌ Usuario tecnico01 no existe. Ejecuta: python manage.py setup_users'))
            return

        # Obtener content types
        cliente_ct = ContentType.objects.get_for_model(Cliente)
        tienda_ct = ContentType.objects.get_for_model(Tienda)
        compra_ct = ContentType.objects.get_for_model(Compra)

        # Crear o obtener permisos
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

        # Asignar todos los permisos
        permisos = [
            view_cliente, change_cliente,
            view_tienda, change_tienda,
            view_compra, change_compra,
        ]
        
        tecnico.user_permissions.set(permisos)
        
        # Mostrar permisos actuales
        self.stdout.write(self.style.SUCCESS('\n✅ Permisos asignados a tecnico01:'))
        self.stdout.write('\n📋 Permisos actuales:')
        for perm in tecnico.user_permissions.all():
            self.stdout.write(f'  • {perm.content_type.model} - {perm.name}')
        
        self.stdout.write(self.style.SUCCESS('\n✔ tecnico01 ahora puede Ver y Modificar las tablas en el admin'))
        self.stdout.write(self.style.WARNING('\nNota: Si aún no ves las tablas en el admin, ejecuta:'))
        self.stdout.write('  python manage.py migrate')
