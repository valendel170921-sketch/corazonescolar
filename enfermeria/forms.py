from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Estudiante, VisitaEnfermeria, ItemInventario, PerfilEnfermera


class RegistroForm(UserCreationForm):
    email = forms.EmailField(required=True, label='Email')
    first_name = forms.CharField(max_length=100, required=True, label='Nombres y Apellidos')

    class Meta:
        model = User
        fields = ['email', 'first_name', 'password1', 'password2']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.username = self.cleaned_data['email']
        user.email = self.cleaned_data['email']
        user.first_name = self.cleaned_data['first_name']
        if commit:
            user.save()
            PerfilEnfermera.objects.create(user=user)
        return user


class EstudianteForm(forms.ModelForm):
    class Meta:
        model = Estudiante
        fields = [
            'nombre_completo', 'fecha_nacimiento', 'edad', 'tarjeta_identidad',
            'grado', 'direccion', 'email', 'foto',
            'nombre_tutor', 'telefono_tutor', 'email_tutor', 'parentesco_tutor'
        ]
        widgets = {
            'fecha_nacimiento': forms.DateInput(attrs={'type': 'date'}),
            'nombre_completo': forms.TextInput(attrs={'class': 'form-control'}),
            'edad': forms.NumberInput(attrs={'class': 'form-control'}),
            'tarjeta_identidad': forms.TextInput(attrs={'class': 'form-control'}),
            'grado': forms.Select(attrs={'class': 'form-control'}),
            'direccion': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'nombre_tutor': forms.TextInput(attrs={'class': 'form-control'}),
            'telefono_tutor': forms.TextInput(attrs={'class': 'form-control'}),
            'email_tutor': forms.EmailInput(attrs={'class': 'form-control'}),
            'parentesco_tutor': forms.TextInput(attrs={'class': 'form-control'}),
        }


class VisitaForm(forms.ModelForm):
    class Meta:
        model = VisitaEnfermeria
        fields = ['estudiante', 'fecha', 'hora', 'motivo', 'estado', 'observaciones']
        widgets = {
            'fecha': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'hora': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'estudiante': forms.Select(attrs={'class': 'form-control'}),
            'motivo': forms.Select(attrs={'class': 'form-control'}),
            'estado': forms.Select(attrs={'class': 'form-control'}),
            'observaciones': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }


class InventarioForm(forms.ModelForm):
    class Meta:
        model = ItemInventario
        fields = ['nombre', 'categoria', 'cantidad_actual', 'cantidad_minima', 'unidad', 'descripcion']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'categoria': forms.Select(attrs={'class': 'form-control'}),
            'cantidad_actual': forms.NumberInput(attrs={'class': 'form-control'}),
            'cantidad_minima': forms.NumberInput(attrs={'class': 'form-control'}),
            'unidad': forms.TextInput(attrs={'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }
