from datetime import timedelta
from django.utils import timezone
from django.contrib.auth.models import User
from main.models import Product, Benefit, Testimonial, Booking
import os
import django
import sys

# Add the project root to Python path
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.append(project_root)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hairoil.settings')
django.setup()


def create_sample_data():
    print("Creating sample data...")

    # Create superuser if not exists
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser('admin', 'admin@example.com', '123')
        print("✅ Superuser created: username='admin', password='123'")
    else:
        print("✅ Superuser already exists")

    # Create sample customer users
    customers_data = [
        {
            'username': 'priya_sharma',
            'email': 'priya.sharma@example.com',
            'password': '123',
            'first_name': 'Priya',
            'last_name': 'Sharma'
        },
        {
            'username': 'rajesh_kumar',
            'email': 'rajesh.kumar@example.com',
            'password': '123',
            'first_name': 'Rajesh',
            'last_name': 'Kumar'
        },
        {
            'username': 'anita_patel',
            'email': 'anita.patel@example.com',
            'password': '123',
            'first_name': 'Anita',
            'last_name': 'Patel'
        }
    ]

    for customer_data in customers_data:
        if not User.objects.filter(username=customer_data['username']).exists():
            customer = User.objects.create_user(
                username=customer_data['username'],
                email=customer_data['email'],
                password=customer_data['password']
            )
            customer.first_name = customer_data['first_name']
            customer.last_name = customer_data['last_name']
            customer.save()
            print(f"✅ Customer created: {customer_data['username']}")

    # Create sample products with real herbal oil images
    products_data = [
        {
            'name': 'Classic Herbal Hair Growth Oil',
            'description': 'Our signature Ayurvedic formulation with 21 powerful herbs specifically designed to stimulate hair growth and prevent hair fall. This oil penetrates deep into hair follicles to nourish from within and promote stronger, thicker hair growth. Regular use shows visible results in 2-3 months.',
            'price': '24.99',
            'stock_quantity': 50,
            'category': 'hair_oil',
            'image_url': 'https://images.unsplash.com/photo-1605721911519-3dfeb3be25e7?ixlib=rb-4.0.3&auto=format&fit=crop&w=500&q=80',
            'ingredients': 'Bhringraj, Amla, Brahmi, Jatamansi, Neem, Hibiscus, Coconut Oil, Almond Oil, Rosemary, Lavender, Fenugreek, Curry Leaves, Aloe Vera, Basil, Walnut, Jojoba Oil, Castor Oil, Olive Oil, Vitamin E, Sandalwood, Jasmine',
            'benefits': 'Stimulates hair growth, Reduces hair fall, Strengthens hair roots, Improves blood circulation, Prevents premature graying, Adds natural shine, Nourishes scalp, Promotes thicker hair'
        },
        {
            'name': 'Premium Anti-Dandruff Hair Oil',
            'description': 'Specialized therapeutic oil formulated with potent antifungal and antibacterial herbs to eliminate dandruff completely. Soothes itchy scalp, controls flaking, and maintains optimal scalp health for long-term relief. Perfect for those suffering from chronic dandruff and scalp irritation.',
            'price': '29.99',
            'stock_quantity': 35,
            'category': 'hair_oil',
            'image_url': 'https://images.unsplash.com/photo-1595341888016-a392ef81b7de?ixlib=rb-4.0.3&auto=format&fit=crop&w=500&q=80',
            'ingredients': 'Neem, Tea Tree, Eucalyptus, Lemon Grass, Aloe Vera, Basil, Turmeric, Camphor, Peppermint, Rosemary, Jojoba Oil, Coconut Oil, Olive Oil, Walnut Oil, Vitamin E, Lavender, Cedarwood, Thyme, Clove, Ginger',
            'benefits': 'Eliminates dandruff, Soothes itchy scalp, Controls oil production, Prevents fungal growth, Reduces inflammation, Promotes healing, Balances pH level, Prevents recurrence'
        },
        {
            'name': 'Overnight Hair Repair Oil',
            'description': 'Intensive overnight treatment that works while you sleep to repair damaged hair, reduce split ends, and restore natural moisture balance. Perfect for chemically treated, colored, or heat-damaged hair. Wake up to softer, smoother, and more manageable hair.',
            'price': '34.99',
            'stock_quantity': 25,
            'category': 'hair_oil',
            'image_url': 'https://images.unsplash.com/photo-1570194065650-369dbb0145c5?ixlib=rb-4.0.3&auto=format&fit=crop&w=500&q=80',
            'ingredients': 'Argan Oil, Coconut Milk, Bhringraj, Amla, Hibiscus, Brahmi, Olive Oil, Almond Oil, Jojoba Oil, Castor Oil, Vitamin E, Flaxseed, Henna, Aloe Vera, Rosemary, Chamomile, Lavender, Sandalwood, Rose, Jasmine',
            'benefits': 'Repairs split ends, Reduces frizz, Restores moisture, Adds shine, Strengthens hair, Prevents breakage, Improves elasticity, Enhances hair texture'
        },
        {
            'name': 'Advanced Hair Thickening Oil',
            'description': 'Advanced formula that increases hair density and volume by awakening dormant hair follicles. Enriches each hair strand with essential nutrients for visibly thicker and fuller hair. Specifically designed for thinning hair and hair loss concerns.',
            'price': '32.99',
            'stock_quantity': 40,
            'category': 'hair_oil',
            'image_url': 'https://images.unsplash.com/photo-1596464716127-f2a82984de30?ixlib=rb-4.0.3&auto=format&fit=crop&w=500&q=80',
            'ingredients': 'Castor Oil, Bhringraj, Onion Extract, Fenugreek, Rosemary, Peppermint, Jojoba Oil, Coconut Oil, Almond Oil, Vitamin B5, Biotin, Niacin, Saw Palmetto, Green Tea, Ginseng, Horsetail, Nettle, Burdock Root, Red Clover',
            'benefits': 'Increases hair density, Thickens hair strands, Awakens dormant follicles, Adds volume, Reduces thinning, Improves texture, Strengthens roots, Promotes growth'
        },
        {
            'name': 'Herbal Hair Strength Shampoo',
            'description': 'Gentle yet effective herbal shampoo that cleanses without stripping natural oils. Formulated with natural cleansers and herbal extracts to strengthen hair from root to tip while maintaining scalp health.',
            'price': '19.99',
            'stock_quantity': 60,
            'category': 'shampoo',
            'image_url': 'https://images.unsplash.com/photo-1560343090-f0409e92791a?ixlib=rb-4.0.3&auto=format&fit=crop&w=500&q=80',
            'ingredients': 'Shikakai, Reetha, Amla, Bhringraj, Aloe Vera, Hibiscus, Coconut Milk, Neem, Basil, Lemon, Honey, Vitamin B5, Natural Surfactants',
            'benefits': 'Gentle cleansing, Strengthens hair, Reduces hair fall, Adds shine, Maintains pH balance, Soothes scalp, Prevents dryness, Improves manageability'
        },
        {
            'name': 'Ayurvedic Hair Conditioner',
            'description': 'Deep conditioning treatment that detangles and nourishes hair with the goodness of Ayurvedic herbs. Leaves hair soft, smooth, and easy to manage without any chemical buildup.',
            'price': '22.99',
            'stock_quantity': 45,
            'category': 'conditioner',
            'image_url': 'https://images.unsplash.com/photo-1595428291615-25f4007666e1?ixlib=rb-4.0.3&auto=format&fit=crop&w=500&q=80',
            'ingredients': 'Amla, Bhringraj, Brahmi, Hibiscus, Aloe Vera, Jojoba Oil, Argan Oil, Shea Butter, Coconut Milk, Honey, Vitamin E, Natural Emollients',
            'benefits': 'Deep conditioning, Detangles hair, Reduces frizz, Adds softness, Improves shine, Strengthens strands, Prevents breakage, Nourishes scalp'
        }
    ]

    for product_data in products_data:
        product, created = Product.objects.get_or_create(
            name=product_data['name'],
            defaults=product_data
        )
        if created:
            print(f"✅ Product created: {product.name}")
        else:
            print(f"✅ Product already exists: {product.name}")

    # Create sample benefits
    benefits_data = [
        {
            'title': 'Promotes Hair Growth',
            'description': 'Stimulates hair follicles and encourages natural hair growth. Our herbal blend improves blood circulation to the scalp, awakening dormant follicles for thicker, longer hair.',
            'icon': 'fas fa-seedling'
        },
        {
            'title': 'Prevents Hair Fall',
            'description': 'Strengthens hair roots and reduces hair fall significantly. Natural ingredients nourish hair from roots to tips, reducing breakage and split ends.',
            'icon': 'fas fa-shield-alt'
        },
        {
            'title': 'Reduces Dandruff',
            'description': 'Natural antifungal properties eliminate dandruff completely. Soothes scalp irritation and prevents flaking for a healthy, clean scalp.',
            'icon': 'fas fa-times-circle'
        },
        {
            'title': 'Nourishes Scalp',
            'description': 'Provides essential nutrients for healthy scalp and hair. Vitamins and minerals promote overall hair health and vitality.',
            'icon': 'fas fa-heart'
        },
        {
            'title': 'Adds Natural Shine',
            'description': 'Natural oils add incredible shine and smoothness to hair. Makes hair look healthy, vibrant, and well-maintained.',
            'icon': 'fas fa-sun'
        },
        {
            'title': 'Prevents Split Ends',
            'description': 'Strengthens hair strands and prevents split ends. Regular use improves hair texture and manageability.',
            'icon': 'fas fa-cut'
        },
        {
            'title': 'Soothes Scalp',
            'description': 'Calms irritated scalp and reduces inflammation. Perfect for sensitive scalp conditions and seasonal allergies.',
            'icon': 'fas fa-spa'
        },
        {
            'title': 'Improves Blood Circulation',
            'description': 'Enhances blood flow to hair follicles, promoting better nutrient delivery and accelerated hair growth.',
            'icon': 'fas fa-tint'
        }
    ]

    for benefit_data in benefits_data:
        benefit, created = Benefit.objects.get_or_create(
            title=benefit_data['title'],
            defaults=benefit_data
        )
        if created:
            print(f"✅ Benefit created: {benefit.title}")
        else:
            print(f"✅ Benefit already exists: {benefit.title}")

    # Create sample testimonials
    testimonials_data = [
        {
            'customer_name': 'Priya Sharma',
            'location': 'Mumbai',
            'text': 'I had severe hair fall for 2 years. After using Classic Herbal Hair Growth Oil for just 3 months, my hair fall reduced by 80%! My hair feels stronger and looks shinier than ever before. This product truly changed my life.',
            'rating': 5,
            'image_url': 'https://images.unsplash.com/photo-1494790108755-2616b612786?ixlib=rb-4.0.3&auto=format&fit=crop&w=100&h=100&q=80',
            'is_featured': True
        },
        {
            'customer_name': 'Rajesh Kumar',
            'location': 'Delhi',
            'text': 'Amazing results! My bald patches started filling up after 4 months of regular use with Advanced Hair Thickening Oil. The oil has a pleasant herbal fragrance and is not sticky at all. Highly recommended for hair regrowth!',
            'rating': 5,
            'image_url': 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?ixlib=rb-4.0.3&auto=format&fit=crop&w=100&h=100&q=80',
            'is_featured': True
        },
        {
            'customer_name': 'Anita Patel',
            'location': 'Ahmedabad',
            'text': 'Finally found a solution for my dandruff problem. The Premium Anti-Dandruff Oil worked wonders where expensive treatments failed. My scalp feels clean and healthy now, and the itching has completely stopped.',
            'rating': 4,
            'image_url': 'https://images.unsplash.com/photo-1438761681033-6461ffad8d80?ixlib=rb-4.0.3&auto=format&fit=crop&w=100&h=100&q=80',
            'is_featured': True
        },
        {
            'customer_name': 'Suresh Nair',
            'location': 'Chennai',
            'text': 'Being in my 40s, I was worried about premature graying. The Classic Herbal Oil not only reduced my gray hairs but also improved my hair texture. My hair looks younger and healthier now. Thank you!',
            'rating': 5,
            'image_url': 'https://images.unsplash.com/photo-1472099645785-5658abf4ff4e?ixlib=rb-4.0.3&auto=format&fit=crop&w=100&h=100&q=80',
            'is_featured': True
        },
        {
            'customer_name': 'Meena Reddy',
            'location': 'Hyderabad',
            'text': 'My daughter had very thin hair since childhood. After 6 months of using the Hair Thickening Oil, her hair has become thick and voluminous. The results are beyond our expectations!',
            'rating': 5,
            'image_url': 'https://images.unsplash.com/photo-1544005313-94ddf0286df2?ixlib=rb-4.0.3&auto=format&fit=crop&w=100&h=100&q=80',
            'is_featured': True
        },
        {
            'customer_name': 'Amit Verma',
            'location': 'Kolkata',
            'text': 'The customer service is excellent and the products deliver what they promise. My hair growth has improved significantly in just 2 months with regular use. Will definitely purchase again!',
            'rating': 4,
            'image_url': 'https://images.unsplash.com/photo-1500648767791-00dcc994a43e?ixlib=rb-4.0.3&auto=format&fit=crop&w=100&h=100&q=80',
            'is_featured': True
        }
    ]

    for testimonial_data in testimonials_data:
        testimonial, created = Testimonial.objects.get_or_create(
            customer_name=testimonial_data['customer_name'],
            defaults=testimonial_data
        )
        if created:
            print(f"✅ Testimonial created: {testimonial.customer_name}")
        else:
            print(f"✅ Testimonial already exists: {testimonial.customer_name}")

    # Create sample bookings
    try:
        customers = User.objects.filter(is_superuser=False)
        products = Product.objects.all()

        booking_data = [
            {
                'customer': customers[0],
                'product': products[0],
                'full_name': 'Priya Sharma',
                'email': 'priya.sharma@example.com',
                'phone': '+91 9876543210',
                'address': '123 Marine Drive, Mumbai, Maharashtra 400001',
                'quantity': 2,
                'preferred_date': timezone.now().date() + timedelta(days=3),
                'message': 'Need urgent delivery for my hair fall treatment. Heard great reviews about your growth oil.',
                'status': 'confirmed'
            },
            {
                'customer': customers[1],
                'product': products[3],
                'full_name': 'Rajesh Kumar',
                'email': 'rajesh.kumar@example.com',
                'phone': '+91 8765432109',
                'address': '45 Connaught Place, Delhi 110001',
                'quantity': 1,
                'preferred_date': timezone.now().date() + timedelta(days=5),
                'message': 'Interested in hair thickening oil for bald patches. Please include usage instructions.',
                'status': 'pending'
            },
            {
                'customer': customers[2],
                'product': products[1],
                'full_name': 'Anita Patel',
                'email': 'anita.patel@example.com',
                'phone': '+91 7654321098',
                'address': '78 CG Road, Ahmedabad, Gujarat 380009',
                'quantity': 3,
                'preferred_date': timezone.now().date() + timedelta(days=7),
                'message': 'Suffering from severe dandruff for years. Hope this oil works for me.',
                'status': 'completed'
            }
        ]

        bookings_created = 0
        for booking_info in booking_data:
            if not Booking.objects.filter(customer=booking_info['customer'], product=booking_info['product']).exists():
                Booking.objects.create(**booking_info)
                bookings_created += 1

        if bookings_created > 0:
            print(f"✅ {bookings_created} sample bookings created")
        else:
            print("✅ Sample bookings already exist")

    except Exception as e:
        print(f"⚠️ Could not create sample bookings: {e}")

    # Print comprehensive summary
    print("\n" + "="*60)
    print("🎉 SAMPLE DATA CREATION COMPLETED SUCCESSFULLY!")
    print("="*60)
    print(f"📦 Products: {Product.objects.count()} items")
    print(f"⭐ Benefits: {Benefit.objects.count()} features")
    print(f"💬 Testimonials: {Testimonial.objects.count()} reviews")
    print(f"📅 Bookings: {Booking.objects.count()} orders")
    print(f"👥 Users: {User.objects.count()} accounts")
    print(f"👑 Admin Users: {User.objects.filter(is_superuser=True).count()}")
    print(
        f"👤 Customer Users: {User.objects.filter(is_superuser=False).count()}")

    print("\n🔑 LOGIN CREDENTIALS:")
    print("   👑 Admin:     username='admin'       password='123'")
    print("   👤 Customer1: username='priya_sharma' password='123'")
    print("   👤 Customer2: username='rajesh_kumar' password='123'")
    print("   👤 Customer3: username='anita_patel'  password='123'")

    print("\n📊 PRODUCT CATEGORIES:")
    categories = Product.objects.values_list('category', flat=True).distinct()
    for category in categories:
        count = Product.objects.filter(category=category).count()
        print(f"   {category.title()}: {count} products")

    print("\n🚀 NEXT STEPS:")
    print("   1. Start server: python manage.py runserver")
    print("   2. Visit: http://127.0.0.1:8000/")
    print("   3. Login as admin to access dashboard")
    print("   4. Explore product management features")
    print("="*60)


if __name__ == '__main__':
    create_sample_data()
