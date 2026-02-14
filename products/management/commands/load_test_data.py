from django.core.management.base import BaseCommand
from products.models import Categorie, Produit
from decimal import Decimal


class Command(BaseCommand):
    help = 'Charge des données de test dans la base de données'

    def handle(self, *args, **kwargs):
        self.stdout.write('Chargement des données de test...')

        # Supprimer les données existantes
        Produit.objects.all().delete()
        Categorie.objects.all().delete()

        # Créer des catégories
        categories_data = [
            {'nom': 'Électronique', 'description': 'Appareils électroniques et gadgets technologiques'},
            {'nom': 'Vêtements', 'description': 'Mode et accessoires vestimentaires'},
            {'nom': 'Alimentation', 'description': 'Produits alimentaires et boissons'},
            {'nom': 'Livres', 'description': 'Littérature, romans et ouvrages éducatifs'},
            {'nom': 'Maison & Jardin', 'description': 'Décoration, meubles et équipements de jardin'},
            {'nom': 'Sports & Loisirs', 'description': 'Équipements sportifs et articles de loisirs'},
        ]

        categories = []
        for cat_data in categories_data:
            cat = Categorie.objects.create(**cat_data)
            categories.append(cat)
            self.stdout.write(self.style.SUCCESS(f'✓ Catégorie créée : {cat.nom}'))

        # Créer des produits
        produits_data = [
            # Électronique
            {'nom': 'Smartphone Galaxy X', 'description': 'Dernier modèle avec écran AMOLED 6.5"', 'prix': Decimal('799.99'), 'categorie': categories[0]},
            {'nom': 'Casque Audio Pro', 'description': 'Réduction de bruit active, son haute fidélité', 'prix': Decimal('249.99'), 'categorie': categories[0]},
            {'nom': 'Tablette Ultra', 'description': 'Écran 11 pouces, 128 Go de stockage', 'prix': Decimal('599.00'), 'categorie': categories[0]},
            {'nom': 'Montre Connectée Fit', 'description': 'Suivi santé et notifications', 'prix': Decimal('199.99'), 'categorie': categories[0]},
            {'nom': 'Ordinateur Portable Pro', 'description': '16 Go RAM, SSD 512 Go, i7', 'prix': Decimal('1299.00'), 'categorie': categories[0]},
            
            # Vêtements
            {'nom': 'T-shirt Premium', 'description': '100% coton bio, plusieurs couleurs', 'prix': Decimal('29.99'), 'categorie': categories[1]},
            {'nom': 'Jean Slim Fit', 'description': 'Coupe moderne, denim stretch', 'prix': Decimal('79.99'), 'categorie': categories[1]},
            {'nom': 'Veste en Cuir', 'description': 'Cuir véritable, style motard', 'prix': Decimal('299.00'), 'categorie': categories[1]},
            {'nom': 'Baskets Sport', 'description': 'Confort optimal, design moderne', 'prix': Decimal('89.99'), 'categorie': categories[1]},
            
            # Alimentation
            {'nom': 'Café Arabica Bio', 'description': 'Grains entiers, 1 kg', 'prix': Decimal('24.99'), 'categorie': categories[2]},
            {'nom': 'Chocolat Noir 85%', 'description': 'Tablette premium, 200g', 'prix': Decimal('5.99'), 'categorie': categories[2]},
            {'nom': 'Thé Vert Matcha', 'description': 'Poudre japonaise premium', 'prix': Decimal('19.99'), 'categorie': categories[2]},
            
            # Livres
            {'nom': 'Python pour Débutants', 'description': 'Guide complet de programmation', 'prix': Decimal('39.99'), 'categorie': categories[3]},
            {'nom': 'Roman Best-seller', 'description': 'Thriller captivant, 450 pages', 'prix': Decimal('22.50'), 'categorie': categories[3]},
            {'nom': 'Manuel de Cuisine', 'description': '500 recettes illustrées', 'prix': Decimal('34.99'), 'categorie': categories[3]},
            
            # Maison & Jardin
            {'nom': 'Lampe LED Designer', 'description': 'Design moderne, économie d\'énergie', 'prix': Decimal('89.00'), 'categorie': categories[4]},
            {'nom': 'Set de Jardinage', 'description': '7 outils professionnels', 'prix': Decimal('49.99'), 'categorie': categories[4]},
            {'nom': 'Plante d\'Intérieur', 'description': 'Monstera, pot inclus', 'prix': Decimal('35.00'), 'categorie': categories[4]},
            
            # Sports & Loisirs
            {'nom': 'Vélo de Montagne', 'description': '21 vitesses, cadre aluminium', 'prix': Decimal('599.00'), 'categorie': categories[5]},
            {'nom': 'Tapis de Yoga', 'description': 'Antidérapant, 6mm d\'épaisseur', 'prix': Decimal('39.99'), 'categorie': categories[5]},
        ]

        for prod_data in produits_data:
            produit = Produit.objects.create(**prod_data)
            self.stdout.write(self.style.SUCCESS(f'✓ Produit créé : {produit.nom} - {produit.prix}€'))

        self.stdout.write(self.style.SUCCESS(f'\n✅ Chargement terminé !'))
        self.stdout.write(self.style.SUCCESS(f'  - {len(categories)} catégories créées'))
        self.stdout.write(self.style.SUCCESS(f'  - {len(produits_data)} produits créés'))
