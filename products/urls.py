from django.urls import path
from . import views

urlpatterns = [
    # Page d'accueil
    path('', views.index, name='index'),
    
    # URLs pour les catégories
    path('categories/', views.categorie_list, name='categorie_list'),
    path('categories/ajouter/', views.categorie_create, name='categorie_create'),
    path('categories/modifier/<int:id>/', views.categorie_update, name='categorie_update'),
    path('categories/supprimer/<int:id>/', views.categorie_delete, name='categorie_delete'),
    
    # URLs pour les produits
    path('produits/', views.produit_list, name='produit_list'),
    path('produits/ajouter/', views.produit_create, name='produit_create'),
    path('produits/modifier/<int:id>/', views.produit_update, name='produit_update'),
    path('produits/supprimer/<int:id>/', views.produit_delete, name='produit_delete'),
]
