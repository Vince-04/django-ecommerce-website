from django.core.management.base import BaseCommand
from store.models import Category, Product

class Command(BaseCommand):
    help = 'Populate the database with sample categories and products'

    def handle(self, *args, **options):
        # Create categories
        categories_data = [
            {'name': 'Korean Foods'},
            {'name': 'Mexican Foods'},
            {'name': 'Italian Foods'},
            {'name': 'Indian Foods'},
            {'name': 'Filipino Foods'},
        ]

        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(name=cat_data['name'])
            if created:
                self.stdout.write(f'Created category: {category.name}')

        # Create products
        products_data = [
            {
                'name': 'Mexican Street Corn Flatbread',
                'price': 12.99,
                'category': 'Mexican Foods',
                'description': 'Delicious Mexican street corn on flatbread, topped with cheese and spices.'
            },
            {
                'name': 'Chicken Taco Torta',
                'price': 9.99,
                'category': 'Mexican Foods',
                'description': 'Savory chicken taco torta with fresh ingredients and bold flavors.'
            },
            {
                'name': 'Pozole',
                'price': 14.99,
                'category': 'Mexican Foods',
                'description': 'Traditional Mexican stew with hominy and tender meat.'
            },
            {
                'name': 'Osso Buco alla Milanese',
                'price': 24.99,
                'category': 'Italian Foods',
                'description': 'Classic Italian dish of braised veal shanks with vegetables and herbs.'
            },
            {
                'name': 'Polenta',
                'price': 8.99,
                'category': 'Italian Foods',
                'description': 'Creamy Italian cornmeal dish, perfect as a side or main course.'
            },
            {
                'name': 'Pizza Napoletana',
                'price': 16.99,
                'category': 'Italian Foods',
                'description': 'Authentic Neapolitan pizza with fresh mozzarella and basil.'
            },
            {
                'name': 'Samosa',
                'price': 5.99,
                'category': 'Indian Foods',
                'description': 'Crispy fried pastry filled with spiced potatoes and peas.'
            },
            {
                'name': 'Tikka Masala Chicken',
                'price': 13.99,
                'category': 'Indian Foods',
                'description': 'Tender chicken in a creamy tomato-based curry sauce.'
            },
            {
                'name': 'Biriyani',
                'price': 15.99,
                'category': 'Indian Foods',
                'description': 'Fragrant rice dish with spices, meat, and nuts.'
            },
            {
                'name': 'Kare Kare',
                'price': 18.99,
                'category': 'Filipino Foods',
                'description': 'Filipino stew with oxtail, vegetables, and bagoong alamang.'
            },
            {
                'name': 'Sinigang',
                'price': 11.99,
                'category': 'Filipino Foods',
                'description': 'Sour soup with tamarind, pork, and vegetables.'
            },
            {
                'name': 'Adobo',
                'price': 10.99,
                'category': 'Filipino Foods',
                'description': 'Marinated pork or chicken cooked in soy sauce and vinegar.'
            },
        ]

        for prod_data in products_data:
            category = Category.objects.get(name=prod_data['category'])
            product, created = Product.objects.get_or_create(
                name=prod_data['name'],
                defaults={
                    'price': prod_data['price'],
                    'category': category,
                    'description': prod_data['description']
                }
            )
            if created:
                self.stdout.write(f'Created product: {product.name} - ${product.price}')

        self.stdout.write(self.style.SUCCESS('Successfully populated database with sample data!'))
