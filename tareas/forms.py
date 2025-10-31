from django import forms

class TareaForm(forms.Form):
    titulo = forms.CharField(label='Titulo Tarea', max_length=150, widget=forms.TextInput(attrs={'class': 'form-control'}))
    descripcion = forms.CharField(label='Descripción', widget=forms.Textarea(attrs={'class': 'form-control'}))