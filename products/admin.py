from django.contrib import admin
from .models import Categorie, Produit


@admin.register(Categorie)
class CategorieAdmin(admin.ModelAdmin):
    list_display = ('nom', 'nombre_produits', 'created_at')
    search_fields = ('nom', 'description')
    readonly_fields = ('created_at', 'updated_at')
    
    def nombre_produits(self, obj):
        return obj.produits.count()
    nombre_produits.short_description = 'Nombre de produits'


@admin.register(Produit)
class ProduitAdmin(admin.ModelAdmin):
    list_display = ('nom', 'categorie', 'prix', 'created_at')
    list_filter = ('categorie', 'created_at')
    search_fields = ('nom', 'description')
    readonly_fields = ('created_at', 'updated_at')
    list_per_page = 20
