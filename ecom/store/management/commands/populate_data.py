from django.core.management.base import BaseCommand
from store.models import Category, Product

class Command(BaseCommand):
    help = 'Populate the database with sample categories and products'

    def handle(self, *args, **options):
        # Create categories
        categories_data = [
            {'name': 'Electronics'},
            {'name': 'Clothing'},
            {'name': 'Books'},
            {'name': 'Home & Garden'},
            {'name': 'Sports & Outdoors'},
        ]

        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(name=cat_data['name'])
            if created:
                self.stdout.write(f'Created category: {category.name}')

        # Create products
        products_data = [
            {
                'name': 'Wireless Bluetooth Headphones',
                'price': 79.99,
                'category': 'Electronics',
                'description': 'High-quality wireless headphones with noise cancellation and long battery life.'
            },
            {
                'name': 'Smartphone Case',
                'price': 19.99,
                'category': 'Electronics',
                'description': 'Durable protective case for smartphones with shock absorption.'
            },
            {
                'name': 'Cotton T-Shirt',
                'price': 24.99,
                'category': 'Clothing',
                'description': 'Comfortable cotton t-shirt available in multiple colors and sizes.'
            },
            {
                'name': 'Denim Jeans',
                'price': 59.99,
                'category': 'Clothing',
                'description': 'Classic denim jeans with perfect fit and durability.'
            },
            {
                'name': 'Python Programming Book',
                'price': 39.99,
                'category': 'Books',
                'description': 'Comprehensive guide to Python programming for beginners and advanced users.'
            },
            {
                'name': 'Garden Tool Set',
                'price': 89.99,
                'category': 'Home & Garden',
                'description': 'Complete set of essential garden tools for all your gardening needs.'
            },
            {
                'name': 'Yoga Mat',
                'price': 29.99,
                'category': 'Sports & Outdoors',
                'description': 'Non-slip yoga mat perfect for home workouts and yoga sessions.'
            },
            {
                'name': 'Running Shoes',
                'price': 119.99,
                'category': 'Sports & Outdoors',
                'description': 'Professional running shoes with excellent cushioning and support.'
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
