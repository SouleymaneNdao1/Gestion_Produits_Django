from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from django.contrib import messages
from django.db.models import Q, Count
from .models import Categorie, Produit
from .forms import CategorieForm, ProduitForm


def index(request):
    """Page d'accueil avec statistiques"""
    total_produits = Produit.objects.count()
    total_categories = Categorie.objects.count()
    
    # Catégorie avec le plus de produits
    categorie_top = Categorie.objects.annotate(
        nb_produits=Count('produits')
    ).order_by('-nb_produits').first()
    
    # Produits récents
    produits_recents = Produit.objects.all()[:6]
    
    context = {
        'total_produits': total_produits,
        'total_categories': total_categories,
        'categorie_top': categorie_top,
        'produits_recents': produits_recents,
    }
    return render(request, 'products/index.html', context)


# ============================================
# VUES POUR LES CATÉGORIES
# ============================================

def categorie_list(request):
    """Liste toutes les catégories"""
    categories = Categorie.objects.annotate(nb_produits=Count('produits'))
    
    context = {
        'categories': categories,
    }
    return render(request, 'products/categorie_list.html', context)


def categorie_create(request):
    """Ajouter une nouvelle catégorie"""
    if request.method == 'POST':
        form = CategorieForm(request.POST)
        if form.is_valid():
            categorie = form.save()
            messages.success(request, f'La catégorie "{categorie.nom}" a été créée avec succès.')
            return redirect('categorie_list')
        else:
            messages.error(request, 'Erreur dans le formulaire. Veuillez vérifier les champs.')
    else:
        form = CategorieForm()
    
    context = {'form': form, 'action': 'Ajouter'}
    return render(request, 'products/categorie_form.html', context)


def categorie_update(request, id):
    """Modifier une catégorie existante"""
    categorie = get_object_or_404(Categorie, id=id)
    
    if request.method == 'POST':
        form = CategorieForm(request.POST, instance=categorie)
        if form.is_valid():
            form.save()
            messages.success(request, f'La catégorie "{categorie.nom}" a été modifiée avec succès.')
            return redirect('categorie_list')
        else:
            messages.error(request, 'Erreur dans le formulaire. Veuillez vérifier les champs.')
    else:
        form = CategorieForm(instance=categorie)
    
    context = {
        'form': form,
        'action': 'Modifier',
        'categorie': categorie
    }
    return render(request, 'products/categorie_form.html', context)


def categorie_delete(request, id):
    """Supprimer une catégorie"""
    categorie = get_object_or_404(Categorie, id=id)
    
    if request.method == 'POST':
        nom = categorie.nom
        nb_produits = categorie.nombre_produits()
        categorie.delete()
        messages.success(
            request,
            f'La catégorie "{nom}" et ses {nb_produits} produit(s) ont été supprimés.'
        )
        return redirect('categorie_list')
    
    context = {'categorie': categorie}
    return render(request, 'products/categorie_confirm_delete.html', context)


# ============================================
# VUES POUR LES PRODUITS
# ============================================

def produit_list(request):
    """Liste tous les produits avec pagination et recherche"""
    query = request.GET.get('q', '')
    categorie_id = request.GET.get('categorie', '')
    
    produits = Produit.objects.select_related('categorie').all()
    
    # Recherche
    if query:
        produits = produits.filter(
            Q(nom__icontains=query) |
            Q(description__icontains=query) |
            Q(categorie__nom__icontains=query)
        )
    
    # Filtre par catégorie
    if categorie_id:
        produits = produits.filter(categorie_id=categorie_id)
    
    # Pagination - 5 produits par page
    paginator = Paginator(produits, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Liste des catégories pour le filtre
    categories = Categorie.objects.all()
    
    context = {
        'page_obj': page_obj,
        'query': query,
        'categories': categories,
        'categorie_id': categorie_id,
    }
    return render(request, 'products/produit_list.html', context)


def produit_create(request):
    """Ajouter un nouveau produit"""
    if request.method == 'POST':
        form = ProduitForm(request.POST)
        if form.is_valid():
            produit = form.save()
            messages.success(request, f'Le produit "{produit.nom}" a été créé avec succès.')
            return redirect('produit_list')
        else:
            messages.error(request, 'Erreur dans le formulaire. Veuillez vérifier les champs.')
    else:
        form = ProduitForm()
    
    context = {'form': form, 'action': 'Ajouter'}
    return render(request, 'products/produit_form.html', context)


def produit_update(request, id):
    """Modifier un produit existant"""
    produit = get_object_or_404(Produit, id=id)
    
    if request.method == 'POST':
        form = ProduitForm(request.POST, instance=produit)
        if form.is_valid():
            form.save()
            messages.success(request, f'Le produit "{produit.nom}" a été modifié avec succès.')
            return redirect('produit_list')
        else:
            messages.error(request, 'Erreur dans le formulaire. Veuillez vérifier les champs.')
    else:
        form = ProduitForm(instance=produit)
    
    context = {
        'form': form,
        'action': 'Modifier',
        'produit': produit
    }
    return render(request, 'products/produit_form.html', context)


def produit_delete(request, id):
    """Supprimer un produit"""
    produit = get_object_or_404(Produit, id=id)
    
    if request.method == 'POST':
        nom = produit.nom
        produit.delete()
        messages.success(request, f'Le produit "{nom}" a été supprimé avec succès.')
        return redirect('produit_list')
    
    context = {'produit': produit}
    return render(request, 'products/produit_confirm_delete.html', context)
