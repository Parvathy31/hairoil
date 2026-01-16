from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from .models import *
from django.http import JsonResponse
from django.contrib.auth import logout

import razorpay
from django.conf import settings
from django.http import HttpResponse
from decimal import Decimal
from django.core.mail import send_mail


def signup(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        phone = request.POST.get('phone')
        age = request.POST.get('age')
        gender = request.POST.get('gender')

        # Store form data for re-display in case of errors
        form_data = {
            'username': username,
            'email': email,
            'first_name': first_name,
            'last_name': last_name,
            'phone': phone,
            'age': age,
            'gender': gender
        }

        # Validation
        if password1 != password2:
            messages.error(request, "Passwords do not match.")
            return render(request, 'signup.html', form_data)

        if User.objects.filter(username=username).exists():
            messages.error(
                request, "Username already exists. Please choose a different one.")
            return render(request, 'signup.html', form_data)

        if User.objects.filter(email=email).exists():
            messages.error(
                request, "Email already registered. Please use a different email or login.")
            return render(request, 'signup.html', form_data)

        try:
            # Create user
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password1,
                first_name=first_name,
                last_name=last_name
            )

            # Save additional information to UserProfile
            # The UserProfile is automatically created by the signal
            user.profile.phone = phone
            if age:
                user.profile.age = int(age)
            if gender:
                user.profile.gender = gender
            user.profile.save()

            login(request, user)
            messages.success(
                request, f"Welcome {first_name}! Your account has been created successfully.")
            return redirect('home')

        except Exception as e:
            messages.error(
                request, f"An error occurred during registration: {str(e)}")
            return render(request, 'signup.html', form_data)

    return render(request, 'signup.html')


def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(
                request, f'Welcome back, {user.first_name or user.username}!')
            next_url = request.GET.get('next', 'home')
            return redirect(next_url)
        else:
            messages.error(request, 'Invalid username or password.')

    return render(request, 'login.html')


def custom_logout(request):
    logout(request)
    messages.success(request, 'You have been successfully logged out.')
    return redirect('home')


@login_required
def admin_dashboard(request):
    if not request.user.is_superuser:
        messages.error(request, 'Access denied.')
        return redirect('home')

    total_bookings = Booking.objects.count()
    pending_bookings = Booking.objects.filter(status='pending').count()
    completed_bookings = Booking.objects.filter(status='completed').count()
    total_products = Product.objects.count()
    low_stock_products = Product.objects.filter(stock_quantity__lt=10).count()
    recent_bookings = Booking.objects.all().order_by('-booking_date')[:5]

    context = {
        'total_bookings': total_bookings,
        'pending_bookings': pending_bookings,
        'completed_bookings': completed_bookings,
        'total_products': total_products,
        'low_stock_products': low_stock_products,
        'recent_bookings': recent_bookings,
    }
    return render(request, 'admin_dashboard.html', context)


# Your existing views remain the same...


def home(request):
    products = Product.objects.all()[:6]
    benefits = Benefit.objects.all()[:4]
    testimonials = Testimonial.objects.filter(is_featured=True)[:6]

    return render(request, 'home.html', {
        'products': products,
        'benefits': benefits,
        'testimonials': testimonials
    })


def about(request):
    return render(request, 'about.html')


def benefits(request):
    benefits = Benefit.objects.all()
    return render(request, 'benefits.html', {'benefits': benefits})


@login_required
def add_product(request):
    if not request.user.is_superuser:
        messages.error(request, 'Access denied. Admin privileges required.')
        return redirect('home')

    if request.method == 'POST':
        try:
            # Get form data
            name = request.POST.get('name', '').strip()
            description = request.POST.get('description', '').strip()
            price_str = request.POST.get('price', '0').strip()
            stock_str = request.POST.get('stock_quantity', '0').strip()
            category = request.POST.get('category', '').strip()
            ingredients = request.POST.get('ingredients', '').strip()
            benefits = request.POST.get('benefits', '').strip()
            image_url = request.POST.get('image_url', '').strip()

            # Validate required fields
            if not name or not description or not category:
                messages.error(request, 'Please fill in all required fields.')
                return render(request, 'add_product.html')

            # Convert numeric fields
            try:
                price = float(price_str)
                if price < 0:
                    messages.error(request, 'Price cannot be negative.')
                    return render(request, 'add_product.html')
            except ValueError:
                messages.error(request, 'Please enter a valid price.')
                return render(request, 'add_product.html')

            try:
                stock_quantity = int(stock_str)
                if stock_quantity < 0:
                    messages.error(
                        request, 'Stock quantity cannot be negative.')
                    return render(request, 'add_product.html')
            except ValueError:
                messages.error(request, 'Please enter a valid stock quantity.')
                return render(request, 'add_product.html')

            # Create product
            product = Product.objects.create(
                name=name,
                description=description,
                price=price,
                stock_quantity=stock_quantity,
                category=category,
                ingredients=ingredients,
                benefits=benefits,
                image_url=image_url
            )

            messages.success(request, f'Product "{name}" added successfully!')
            return redirect('product_management')

        except Exception as e:
            messages.error(request, f'Error adding product: {str(e)}')

    return render(request, 'add_product.html')


@login_required
def edit_product(request, product_id):
    if not request.user.is_superuser:
        messages.error(request, 'Access denied. Admin privileges required.')
        return redirect('home')

    product = get_object_or_404(Product, id=product_id)

    if request.method == 'POST':
        try:
            # Update product data
            product.name = request.POST.get('name')
            product.description = request.POST.get('description')
            price_str = request.POST.get('price')
            product.price = float(price_str) if price_str else 0.0
            stock_str = request.POST.get('stock_quantity')
            product.stock_quantity = int(stock_str) if stock_str else 0
            product.category = request.POST.get('category')
            product.ingredients = request.POST.get('ingredients')
            product.benefits = request.POST.get('benefits')
            product.image_url = request.POST.get('image_url')
            product.is_available = request.POST.get('is_available') == 'on'

            product.save()
            messages.success(
                request, f'Product "{product.name}" updated successfully!')
            return redirect('product_management')

        except ValueError as e:
            messages.error(request, f'Invalid number format: {str(e)}')
        except Exception as e:
            messages.error(request, f'Error updating product: {str(e)}')

    context = {
        'product': product,
    }
    return render(request, 'edit_product.html', context)


@login_required
def delete_product(request, product_id):
    if not request.user.is_superuser:
        return JsonResponse({'success': False, 'error': 'Access denied'})

    if request.method == 'POST':
        try:
            product = get_object_or_404(Product, id=product_id)
            product_name = product.name
            product.delete()
            return JsonResponse({'success': True, 'message': f'Product "{product_name}" deleted successfully!'})
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})

    return JsonResponse({'success': False, 'error': 'Invalid request method'})


@login_required
def product_management(request):
    if not request.user.is_superuser:
        messages.error(request, 'Access denied. Admin privileges required.')
        return redirect('home')

    products = Product.objects.all().order_by('-created_at')
    available_count = products.filter(is_available=True).count()
    low_stock_count = products.filter(
        stock_quantity__lt=10, stock_quantity__gt=0).count()
    out_of_stock_count = products.filter(stock_quantity=0).count()

    context = {
        'products': products,
        'available_count': available_count,
        'low_stock_count': low_stock_count,
        'out_of_stock_count': out_of_stock_count,
    }
    return render(request, 'product_management.html', context)


def products(request):
    products = Product.objects.filter(is_available=True)
    return render(request, 'products.html', {'products': products})


def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    # Get related products (optional)
    related_products = Product.objects.filter(
        category=product.category
    ).exclude(id=product.id)[:3]

    context = {
        'product': product,
        'related_products': related_products,
    }
    # Make sure template name matches
    return render(request, 'product_details.html', context)


def book_now(request, product_id):

    # Get all available products
    pdt = Product.objects.get(id=product_id)
    user = User.objects.get(id=request.user.id)
    request.session["product"] = product_id

    if request.method == 'POST':
        full_name = request.POST.get("full_name")
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        alt_phone = request.POST.get('alt_phone')
        quantity = int(request.POST.get("quantity", 1))
        address = request.POST.get('address')
        preferred_date = request.POST.get('preferred_date')
        message = request.POST.get('message')
        total_amount = Decimal(quantity) * pdt.price

        request.session["booking_data"] = {
            'product_id': product_id,
            'full_name': full_name,
            'email': email,
            'phone': phone,
            'alt_phone': alt_phone,
            'quantity': quantity,
            'address': address,
            'preferred_date': preferred_date,
            'message': message,
            'total_amount': str(total_amount)

        }

        return redirect('booking_preview')

    try:

        product = Product.objects.get(id=request.session['product'])

        user = User.objects.get(id=request.user.id)

        booking_data = request.session.get('booking_data')

        context = {

            'products': pdt,

            'user': user,

            'booking_data': booking_data


        }

        return render(request, 'book_now.html', context)

    except Exception as e:

        return render(request, 'book_now.html')


def booking_details_save(request, booking_data):
    # customer = UserProfile.objects.get(user_id=request.user.id)
    customer = User.objects.get(id=request.user.id)
    product = Product.objects.get(id=request.session['product'])

    # Create booking entry
    booking = Booking.objects.create(
        customer=customer,
        product=product,
        full_name=booking_data['full_name'],
        email=booking_data['email'],
        phone=booking_data['phone'],
        alt_phone=booking_data['alt_phone'],
        address=booking_data['address'],
        preferred_date=booking_data['preferred_date'],
        # total_amount=booking_data['total_amount'],
        quantity=booking_data['quantity'],
        message=booking_data['message'],
        status="Success",


    )
    send_mail(
        subject="Booking Confirmation – Thank You!",
        message=f"""
            Dear {customer.first_name},

            Thank you for your booking with us!

            Your order has been successfully confirmed.  
            Below are your booking details:

            • Total Quantity   : {booking_data['quantity']}
            • Total Amount     : ₹{booking_data['total_amount']}
            • Payment Status   : Success  
            • Order Status     : Confirmed  

            We truly appreciate your trust in us.  
            If you have any questions or need support, please feel free to contact us.

            Warm regards,  
        Himalaya herbal oil
            """,
        from_email=settings.EMAIL_HOST_USER,
        recipient_list=[booking_data['email']],
        fail_silently=False,
    )

    # Remove session data
    if 'booking_data' in request.session:
        del request.session['booking_data']

    messages.success(request, "Payment successfully processed!")
    return redirect('my_bookings')


def booking_preview(request):

    booking_data = request.session.get("booking_data")
    product_sess = request. session.get("product")
    if request.method == "POST":

        return booking_details_save(request, booking_data)
    context = {
        "booking_data": booking_data,
        "product_sess": product_sess
    }
    return render(request, 'booking_preview.html', context)


def booking_razorpay_payment(request):

    booking_data = request.session.get('booking_data')

    if not booking_data:

        return redirect('customer_dashboard')

    client = razorpay.Client(
        auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))

    amount = int(float(booking_data['total_amount']) * 100)

    order = client.order.create(
        dict(amount=amount, currency="INR", payment_capture=1))

    return render(request, "razorpay.html", {

        'order_id': order['id'],

        'amount': booking_data['total_amount'],

        'razorpay_key': settings.RAZORPAY_KEY_ID,

        'booking_data': booking_data,

        'payment_method': 'card'

    })


def my_bookings(request):

    customer = UserProfile.objects.get(user_id=request.user.id)
    customer = User.objects.get(user_id=request.user.id)

    # my_bookings = Booking.objects.filter(
    #     customer=customer).order_by('-booked_at')

    return render(request, 'my_bookings.html', {"my_bookings": my_bookings})


def booking_product_view(request, pk):

    product = Product.objects.get(id=pk)

    return render(request, 'booking_product_view.html', {"product": product})
