from django.core.management.base import BaseCommand
from products.models import Category, Product
from django.utils.text import slugify

class Command(BaseCommand):
    help = 'Seed the database with sample categories and products'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding data...')

        categories_data = [
            {'name': 'Electronics', 'description': 'Gadgets, devices, and tech accessories'},
            {'name': 'Fashion', 'description': 'Clothing, shoes, and accessories'},
            {'name': 'Books', 'description': 'Fiction, non-fiction, and educational books'},
            {'name': 'Home', 'description': 'Home decor, furniture, and kitchen essentials'},
            {'name': 'Sports', 'description': 'Sporting goods, equipment, and activewear'},
        ]

        categories = {}
        for cat_data in categories_data:
            cat, created = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults={
                    'slug': slugify(cat_data['name']),
                    'description': cat_data['description'],
                }
            )
            categories[cat_data['name']] = cat
            if created:
                self.stdout.write(f'  Created category: {cat.name}')

        products_data = [
            # Electronics
            {'name': 'Wireless Noise-Cancelling Headphones', 'category': 'Electronics', 'price': 299.99, 'discount_price': 249.99, 'stock': 50, 'description': 'Premium over-ear headphones with active noise cancellation, 30-hour battery life, and studio-quality sound.', 'image_n': 1},
            {'name': 'Mechanical Gaming Keyboard', 'category': 'Electronics', 'price': 129.99, 'stock': 35, 'description': 'RGB backlit mechanical keyboard with blue switches, N-key rollover, and programmable macros for serious gamers.', 'image_n': 2},
            {'name': '4K Smart TV 55"', 'category': 'Electronics', 'price': 699.99, 'discount_price': 599.99, 'stock': 15, 'description': 'Crystal clear 4K UHD display with built-in streaming apps, Dolby Vision, and voice remote control.', 'image_n': 3},
            {'name': 'Portable Bluetooth Speaker', 'category': 'Electronics', 'price': 79.99, 'stock': 80, 'description': 'Waterproof portable speaker with 360° sound, 20-hour playtime, and built-in microphone for calls.', 'image_n': 4},
            # Fashion
            {'name': 'Classic Leather Jacket', 'category': 'Fashion', 'price': 199.99, 'discount_price': 159.99, 'stock': 25, 'description': 'Genuine leather biker jacket with quilted lining, multiple pockets, and YKK zippers. Timeless style.', 'image_n': 5},
            {'name': 'Running Sneakers', 'category': 'Fashion', 'price': 89.99, 'stock': 60, 'description': 'Lightweight breathable mesh sneakers with responsive foam midsole and durable rubber outsole.', 'image_n': 6},
            {'name': 'Slim Fit Chinos', 'category': 'Fashion', 'price': 59.99, 'stock': 45, 'description': 'Stretch cotton slim fit chino trousers available in multiple colors. Perfect for casual and semi-formal occasions.', 'image_n': 7},
            {'name': 'Floral Summer Dress', 'category': 'Fashion', 'price': 49.99, 'discount_price': 39.99, 'stock': 30, 'description': 'Lightweight floral print sundress with adjustable straps and tiered skirt. Perfect for warm weather.', 'image_n': 8},
            # Books
            {'name': 'The Art of Clean Code', 'category': 'Books', 'price': 34.99, 'stock': 100, 'description': 'A practical guide to writing maintainable, readable, and efficient code with real-world examples and best practices.', 'image_n': 9},
            {'name': 'Deep Work: Rules for Focused Success', 'category': 'Books', 'price': 18.99, 'stock': 75, 'description': 'Cal Newport\'s groundbreaking guide to cultivating deep focus in a world of endless distractions.', 'image_n': 10},
            {'name': 'Atomic Habits', 'category': 'Books', 'price': 16.99, 'discount_price': 13.99, 'stock': 120, 'description': 'James Clear\'s #1 bestseller on building good habits and breaking bad ones with tiny, incremental changes.', 'image_n': 11},
            {'name': 'The Pragmatic Programmer', 'category': 'Books', 'price': 44.99, 'stock': 55, 'description': 'Anniversary edition of the classic software engineering guide with updated advice and new tips for modern development.', 'image_n': 12},
            # Home
            {'name': 'Ergonomic Office Chair', 'category': 'Home', 'price': 349.99, 'discount_price': 299.99, 'stock': 20, 'description': 'Fully adjustable mesh office chair with lumbar support, headrest, and armrests. Certified for 8-hour comfort.', 'image_n': 13},
            {'name': 'Bamboo Kitchen Organizer Set', 'category': 'Home', 'price': 39.99, 'stock': 65, 'description': 'Eco-friendly bamboo drawer organizer set, includes 6 pieces for utensils, spices, and pantry organization.', 'image_n': 14},
            {'name': 'LED Desk Lamp with USB Charging', 'category': 'Home', 'price': 44.99, 'stock': 90, 'description': 'Touch-sensitive LED desk lamp with 5 brightness levels, color temperature adjustment, and built-in USB-C port.', 'image_n': 15},
            {'name': 'Scented Soy Candle Collection', 'category': 'Home', 'price': 29.99, 'discount_price': 24.99, 'stock': 110, 'description': 'Set of 3 hand-poured soy wax candles in lavender, vanilla, and eucalyptus scents. 40-hour burn time each.', 'image_n': 16},
            # Sports
            {'name': 'Yoga Mat Premium', 'category': 'Sports', 'price': 59.99, 'stock': 70, 'description': 'Extra thick 6mm non-slip yoga mat with alignment lines, carrying strap, and eco-friendly TPE material.', 'image_n': 17},
            {'name': 'Adjustable Dumbbell Set', 'category': 'Sports', 'price': 249.99, 'discount_price': 199.99, 'stock': 18, 'description': 'Space-saving adjustable dumbbells from 5 to 52.5 lbs, replaces 15 sets of weights with quick-change dial.', 'image_n': 18},
            {'name': 'Cycling Helmet', 'category': 'Sports', 'price': 74.99, 'stock': 40, 'description': 'Lightweight MIPS-certified cycling helmet with 18 vents, adjustable fit system, and removable visor.', 'image_n': 19},
            {'name': 'Tennis Racket Pro', 'category': 'Sports', 'price': 119.99, 'discount_price': 99.99, 'stock': 22, 'description': 'Graphite frame tennis racket with pre-strung strings, overgrip tape, and protective cover included.', 'image_n': 20},
        ]

        for p_data in products_data:
            cat = categories[p_data['category']]
            n = p_data['image_n']
            product, created = Product.objects.get_or_create(
                name=p_data['name'],
                defaults={
                    'slug': slugify(p_data['name']),
                    'category': cat,
                    'description': p_data['description'],
                    'price': p_data['price'],
                    'discount_price': p_data.get('discount_price'),
                    'stock': p_data['stock'],
                    'available': True,
                }
            )
            if created:
                self.stdout.write(f'  Created product: {product.name}')

        self.stdout.write(self.style.SUCCESS('Done! Database seeded successfully.'))
