#  Système de Gestion de Produits - Django

Application web moderne pour gérer des produits et des catégories avec interface e-commerce premium.

##  Fonctionnalités

### Gestion des Catégories
-  Créer, lire, modifier et supprimer des catégories
-  Afficher le nombre de produits par catégorie
-  Interface intuitive avec cartes visuelles

### Gestion des Produits
-  CRUD complet pour les produits
-  Sélection de catégorie lors de la création
-  **Pagination obligatoire (5 produits par page)**
-  **Recherche par nom, description ou catégorie**
-  **Filtre par catégorie**
-  Affichage en grille moderne type e-commerce

### Interface Moderne
-  Design vibrant et premium
-  Typographie distinctive (Poppins + DM Sans)
-  Palette de couleurs dynamique (bleu, violet, orange)
-  Animations et transitions fluides
-  Cartes produits interactives
-  Responsive design

### Tableau de Bord
-  Statistiques en temps réel
-  Produits récents sur la page d'accueil
-  Actions rapides

##  Modèles de Données

### Categorie
```python
- id : Clé primaire (auto-générée)
- nom : CharField(max_length=100, unique=True)
- description : TextField (optionnel)
- created_at : DateTimeField
- updated_at : DateTimeField
```

**Méthodes :**
- `nombre_produits()` : Retourne le nombre de produits

### Produit
```python
- id : Clé primaire (auto-générée)
- nom : CharField(max_length=100)
- description : TextField (optionnel)
- prix : DecimalField(max_digits=10, decimal_places=2)
- categorie : ForeignKey(Categorie)
- created_at : DateTimeField
- updated_at : DateTimeField
```

##  Installation

### Prérequis
- Python 3.8+
- Django 4.2+

### Installation Rapide

python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install django
python manage.py makemigrations
python manage.py migrate
python manage.py load_test_data
python manage.py runserver
```


Puis ouvrez : **http://127.0.0.1:8000/**

##  Routes (URLs)

### Catégories
- `/categories/` - Liste toutes les catégories
- `/categories/ajouter/` - Ajouter une nouvelle catégorie
- `/categories/modifier/<int:id>/` - Modifier une catégorie
- `/categories/supprimer/<int:id>/` - Supprimer une catégorie

### Produits
- `/produits/` - Liste tous les produits (avec pagination)
- `/produits/ajouter/` - Ajouter un nouveau produit
- `/produits/modifier/<int:id>/` - Modifier un produit
- `/produits/supprimer/<int:id>/` - Supprimer un produit

### Autres
- `/` - Page d'accueil
- `/admin/` - Interface d'administration Django

##  Structure du Projet

```
gestion_produits/
├── gestion_produits/          # Configuration Django
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── products/                   # Application principale
│   ├── migrations/
│   ├── static/css/
│   │   └── style.css          # CSS moderne et vibrant
│   ├── templates/products/
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── categorie_*.html
│   │   └── produit_*.html
│   ├── management/commands/
│   │   └── load_test_data.py  # Données de test
│   ├── models.py              # Modèles Categorie et Produit
│   ├── views.py               # Vues avec CRUD et pagination
│   ├── forms.py               # Formulaires Django
│   ├── urls.py
│   └── admin.py
├── manage.py
├── requirements.txt
├── README.md
└── setup_windows.ps1           # Script Windows
```

##  Caractéristiques du Design

### Palette de Couleurs
- **Primary** : `#0066FF` (bleu électrique)
- **Secondary** : `#6366F1` (violet indigo)
- **Accent** : `#FF6B35` (orange vif)
- **Success** : `#10B981` (vert émeraude)
- **Background** : `#F8FAFC` (gris clair)

### Typographie
- **Titres** : Poppins (sans-serif, bold)
- **Corps** : DM Sans (sans-serif, moderne)

### Animations
- Cartes produits avec effet de survol
- Transitions fluides (250ms cubic-bezier)
- Messages animés avec slide-in
- Dégradés dynamiques

##  Utilisation

### Ajouter une catégorie
1. Cliquer sur "Catégories" dans la navigation
2. Cliquer sur "Nouvelle catégorie"
3. Remplir le formulaire (nom obligatoire)
4. Enregistrer

### Ajouter un produit
1. Cliquer sur "Produits" → "Nouveau produit"
2. Remplir le formulaire :
   - Nom (obligatoire)
   - Description (optionnel)
   - Prix (obligatoire)
   - Catégorie (sélection obligatoire)
3. Enregistrer

### Rechercher des produits
1. Utiliser la barre de recherche en haut de la liste
2. Taper le nom du produit, description ou catégorie
3. Les résultats s'affichent avec pagination

### Filtrer par catégorie
1. Utiliser le menu déroulant "Catégorie"
2. Sélectionner une catégorie
3. La liste se met à jour automatiquement

##  Personnalisation

### Modifier la pagination
Dans `products/views.py` :
```python
# Ligne 91
paginator = Paginator(produits, 5)  # Modifier le 5
```

### Modifier les couleurs
Dans `products/static/css/style.css` :
```css
:root {
    --color-primary: #0066FF;
    --color-secondary: #6366F1;
    /* etc... */
}
```

##  Administration Django

1. Créer un superutilisateur :
```bash
python manage.py createsuperuser
```

2. Accéder à l'admin :
```
http://127.0.0.1:8000/admin/
```

L'interface admin offre :
- Gestion avancée des produits et catégories
- Filtres et recherche
- Actions en masse
- Export de données

##  Données de Test

Pour charger des données de test :
```bash
python manage.py load_test_data
```

Cela créera :
- 6 catégories variées
- 20 produits dans différentes catégories
- Prix réalistes

##  Fonctionnalités Bonus Implémentées

- [x] Recherche de produits par nom ou catégorie
- [x] Filtre par catégorie
- [x] Interface utilisateur moderne et attractive
- [x] Formulaires Django avec validation
- [x] Messages de succès/erreur
- [x] Statistiques sur la page d'accueil
- [x] Admin Django configuré


##  Technologies Utilisées

- **Backend** : Django 4.2+
- **Frontend** : HTML5, CSS3 (variables CSS, flexbox, grid)
- **Base de données** : SQLite
- **Typographie** : Google Fonts (Poppins, DM Sans)
- **Architecture** : MVT (Model-View-Template)

