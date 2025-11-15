from django import forms
class ClienteForm(forms.Form):
    nombre = forms.CharField(label='Nombre',required=True, max_length=100)
    email = forms.EmailField(label='Email', required=True)
    anio_nacimiento = forms.IntegerField(label='Año de Nacimiento', required=True)
    pais = forms.CharField(label='País', max_length=100, required=True)