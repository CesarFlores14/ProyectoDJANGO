from django.contrib import admin
from .models import Cliente, Tienda, Compra


class RestrictedAdminMixin:
    """Mixin para restringir permisos de usuarios sin CRUD completo (como tecnico01)"""
    
    def has_add_permission(self, request):
        # Solo superusuario puede crear
        return request.user.is_superuser
    
    def has_delete_permission(self, request, obj=None):
        # Solo superusuario puede eliminar
        return request.user.is_superuser
    
    def get_list_editable(self, request):
        # tecnico01 y otros pueden editar en lista solo si tienen permiso change
        if request.user.is_superuser:
            return self.list_editable
        # Para usuarios restringidos, solo permitir edición si no es superusuario pero tiene change perm
        if request.user.has_perm(f'{self.model._meta.app_label}.change_{self.model._meta.model_name}'):
            return self.list_editable
        return ()


class ClienteAdmin(RestrictedAdminMixin, admin.ModelAdmin):
    list_display = ('id_cliente', 'nombre', 'email')
    list_editable = ('nombre', 'email')
    search_fields = ('nombre', 'email')
    fields = ('nombre', 'email')


class TiendaAdmin(RestrictedAdminMixin, admin.ModelAdmin):
    list_display = ('id_tienda', 'nombre', 'direccion')
    list_editable = ('nombre', 'direccion')
    search_fields = ('nombre', 'direccion')
    fields = ('nombre', 'direccion')


class CompraAdmin(RestrictedAdminMixin, admin.ModelAdmin):
    list_display = ('id_compra', 'fecha', 'monto', 'id_cliente', 'id_tienda')
    list_editable = ('fecha', 'monto', 'id_cliente', 'id_tienda')
    search_fields = ('fecha', 'monto')
    list_filter = ('fecha',)
    fields = ('fecha', 'monto', 'id_cliente', 'id_tienda')
    
    def get_queryset(self, request):
        """Mostrar todas las compras a usuarios con permiso view_compra"""
        qs = super().get_queryset(request)
        # Si el usuario no es superusuario pero tiene permiso view_compra, mostrar todos
        if not request.user.is_superuser and request.user.has_perm('appVentas.view_compra'):
            return qs
        return qs


# Register models with their ModelAdmin classes
admin.site.register(Cliente, ClienteAdmin)
admin.site.register(Tienda, TiendaAdmin)
admin.site.register(Compra, CompraAdmin)