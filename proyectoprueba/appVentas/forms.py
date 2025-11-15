from django import forms

class clienteForm(forms.Form):
    nombre = forms.CharField(label='Nombre', required =True)
    email = forms.EmailField(label='Email', required=True)

class tiendaForm(forms.Form):
    nombre = forms.CharField(label='Nombre', required=True)
    direccion = forms.CharField(label='Dirección', required=True)

class comprasForm(forms.Form):
    id_cliente = forms.IntegerField(label='ID Cliente', required=True)
    id_tienda = forms.IntegerField(label='ID Tienda', required=True)
    fecha_compra = forms.DateField(label='Fecha de Compra', required=True, widget=forms.SelectDateWidget)

