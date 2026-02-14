from django import forms
from .models import Categorie, Produit


class CategorieForm(forms.ModelForm):
    """Formulaire pour créer/modifier une catégorie"""
    
    class Meta:
        model = Categorie
        fields = ['nom', 'description']
        widgets = {
            'nom': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nom de la catégorie'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Description (optionnel)',
                'rows': 4
            }),
        }


class ProduitForm(forms.ModelForm):
    """Formulaire pour créer/modifier un produit"""
    
    class Meta:
        model = Produit
        fields = ['nom', 'description', 'prix', 'categorie']
        widgets = {
            'nom': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nom du produit'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Description du produit (optionnel)',
                'rows': 4
            }),
            'prix': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0.00',
                'step': '0.01',
                'min': '0'
            }),
            'categorie': forms.Select(attrs={
                'class': 'form-control form-select'
            }),
        }
