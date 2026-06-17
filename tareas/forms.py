from django import forms
from .models import Proyecto, Tarea


class ProyectoForm(forms.ModelForm):
    class Meta:
        model  = Proyecto
        fields = ["nombre", "descripcion"]
        widgets = {
            "nombre": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Nombre del proyecto"
            }),
            "descripcion": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 3,
                "placeholder": "Descripción (opcional)"
            }),
        }


class TareaForm(forms.ModelForm):
    class Meta:
        model  = Tarea
        fields = ["titulo", "descripcion", "prioridad"]
        widgets = {
            "titulo": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "¿Qué hay que hacer?"
            }),
            "descripcion": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 2,
                "placeholder": "Detalles (opcional)"
            }),
            "prioridad": forms.Select(attrs={
                "class": "form-select"
            }),
        }
