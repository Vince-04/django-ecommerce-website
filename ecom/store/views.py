from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Category, Customer, Product, Order
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm
from django import forms
from .forms import ProductImageForm
import json

def home(request):
    products = Product.objects.all()
    categories = Category.objects.all()
    return render(request, 'home.html', {
        'products': products,
        'categories': categories
    })

def about(request):
    return render(request, 'about.html', {})

def login_user(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, ("You Have Been Logged In!"))
            return redirect('home')
        else:
            messages.success(request, ("There was an error logging in, please try again..."))
            return redirect('login')
    else:
        return render(request, 'login.html', {})

def logout_user(request):
    logout(request)
    messages.success(request, ("You have been logged out..."))
    return redirect('home')

def register_user(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data['username']
            password = form.cleaned_data['password1']
            user = authenticate(username=username, password=password)
            login(request, user)
            messages.success(request, ("Registration Successful!"))
            return redirect('home')
        else:
            # Form is invalid, render the template with the form and errors
            return render(request, 'register.html', {'form': form})
    else:
        form = UserCreationForm()
        return render(request, 'register.html', {'form': form})

def product(request, pk):
    product = get_object_or_404(Product, id=pk)
    return render(request, 'product.html', {'product': product})

def category(request, foo):
    # Map URL slugs to actual category names
    category_mapping = {
        'electronics': 'Electronics',
        'clothing': 'Clothing',
        'books': 'Books',
        'home-garden': 'Home & Garden',
        'sports-outdoors': 'Sports & Outdoors',
    }
    
    category_name = category_mapping.get(foo)
    if category_name:
        try:
            category = Category.objects.get(name=category_name)
            products = Product.objects.filter(category=category)
            return render(request, 'category.html', {'products': products, 'category': category})
        except Category.DoesNotExist:
            messages.success(request, ("That Category Doesn't Exist..."))
            return redirect('home')
    else:
        messages.success(request, ("That Category Doesn't Exist..."))
        return redirect('home')

def category_summary(request):
    categories = Category.objects.all()
    return render(request, 'category_summary.html', {'categories': categories})

def search(request):
    if request.method == "POST":
        searched = request.POST['searched']
        products = Product.objects.filter(name__contains=searched)
        return render(request, 'search.html', {'searched': searched, 'products': products})
    else:
        return render(request, 'search.html', {})

def update_user(request):
    if request.user.is_authenticated:
        current_user = User.objects.get(id=request.user.id)
        user_form = UserCreationForm(request.POST or None, instance=current_user)
        if user_form.is_valid():
            user_form.save()
            login(request, current_user)
            messages.success(request, "User Has Been Updated!!")
            return redirect('home')
        return render(request, 'update_user.html', {'user_form': user_form})
    else:
        messages.success(request, "You Must Be Logged In To Access That Page!!")
        return redirect('home')

def product_individual(request, pk):
    product = get_object_or_404(Product, id=pk)
    return render(request, 'product_individual.html', {'product': product})

def cart(request):
    if request.user.is_authenticated:
        try:
            customer = Customer.objects.get(user=request.user)
        except Customer.DoesNotExist:
            # Check if a customer with this email already exists
            email = request.user.email or f"{request.user.username}@example.com"
            try:
                customer = Customer.objects.get(email=email)
                # Update the existing customer to link to this user
                customer.user = request.user
                customer.save()
            except Customer.DoesNotExist:
                # Create a new customer
                customer = Customer.objects.create(
                    user=request.user,
                    first_name=request.user.first_name or request.user.username,
                    last_name=request.user.last_name or '',
                    email=email
                )
        
        if request.method == "POST":
            product_id = request.POST.get('product_id')
            quantity = int(request.POST.get('quantity', 1))
            
            if product_id:
                product = Product.objects.get(id=product_id)
                order, created = Order.objects.get_or_create(
                    customer=customer,
                    product=product,
                    status=False,
                    defaults={'price': product.price, 'quantity': quantity}
                )
                if not created:
                    order.quantity += quantity
                    order.save()
                
                messages.success(request, f"{product.name} added to cart!")
                return redirect('cart')
        
        orders = Order.objects.filter(customer=customer, status=False)
        # Calculate total and add item totals
        total = 0
        for order in orders:
            order.item_total = order.price * order.quantity
            total += order.item_total
        return render(request, 'cart.html', {'orders': orders, 'total': total})
    else:
        messages.success(request, "You Must Be Logged In To Access That Page!!")
        return redirect('home')

def checkout(request):
    if request.user.is_authenticated:
        try:
            customer = Customer.objects.get(user=request.user)
        except Customer.DoesNotExist:
            # Check if a customer with this email already exists
            email = request.user.email or f"{request.user.username}@example.com"
            try:
                customer = Customer.objects.get(email=email)
                # Update the existing customer to link to this user
                customer.user = request.user
                customer.save()
            except Customer.DoesNotExist:
                # Create a new customer
                customer = Customer.objects.create(
                    user=request.user,
                    first_name=request.user.first_name or request.user.username,
                    last_name=request.user.last_name or '',
                    email=email
                )
        orders = Order.objects.filter(customer=customer, status=False)
        # Calculate total
        total = sum(order.price * order.quantity for order in orders)
        return render(request, 'checkout.html', {'orders': orders, 'total': total})
    else:
        messages.success(request, "You Must Be Logged In To Access That Page!!")
        return redirect('home')

def remove_from_cart(request, order_id):
    if request.user.is_authenticated:
        try:
            customer = Customer.objects.get(user=request.user)
            order = Order.objects.get(id=order_id, customer=customer, status=False)
            product_name = order.product.name
            order.delete()
            messages.success(request, f"{product_name} removed from cart!")
        except (Customer.DoesNotExist, Order.DoesNotExist):
            messages.error(request, "Item not found in cart!")
        return redirect('cart')
    else:
        messages.success(request, "You Must Be Logged In To Access That Page!!")
        return redirect('home')

def update_cart_quantity(request, order_id):
    if request.user.is_authenticated:
        if request.method == "POST":
            try:
                customer = Customer.objects.get(user=request.user)
                order = Order.objects.get(id=order_id, customer=customer, status=False)
                quantity = int(request.POST.get('quantity', 1))
                
                if quantity > 0:
                    order.quantity = quantity
                    order.save()
                    messages.success(request, f"Quantity updated for {order.product.name}!")
                else:
                    # If quantity is 0 or negative, remove the item
                    product_name = order.product.name
                    order.delete()
                    messages.success(request, f"{product_name} removed from cart!")
            except (Customer.DoesNotExist, Order.DoesNotExist):
                messages.error(request, "Item not found in cart!")
            except ValueError:
                messages.error(request, "Invalid quantity!")
        return redirect('cart')
    else:
        messages.success(request, "You Must Be Logged In To Access That Page!!")
        return redirect('home')

def process_order(request):
    if request.user.is_authenticated:
        try:
            customer = Customer.objects.get(user=request.user)
        except Customer.DoesNotExist:
            # Check if a customer with this email already exists
            email = request.user.email or f"{request.user.username}@example.com"
            try:
                customer = Customer.objects.get(email=email)
                # Update the existing customer to link to this user
                customer.user = request.user
                customer.save()
            except Customer.DoesNotExist:
                # Create a new customer
                customer = Customer.objects.create(
                    user=request.user,
                    first_name=request.user.first_name or request.user.username,
                    last_name=request.user.last_name or '',
                    email=email
                )
        orders = Order.objects.filter(customer=customer, status=False)
        
        if request.method == "POST":
            address = request.POST['address']
            phone = request.POST['phone']
            
            for order in orders:
                order.address = address
                order.phone = phone
                order.status = True
                order.save()
            
            messages.success(request, "Order Complete!")
            return redirect('home')
        else:
            return render(request, 'process_order.html', {'orders': orders})
    else:
        messages.success(request, "You Must Be Logged In To Access That Page!!")
        return redirect('home')

def upload_product_image(request, product_id):
    if request.user.is_authenticated and request.user.is_staff:
        product = get_object_or_404(Product, id=product_id)
        
        if request.method == 'POST':
            form = ProductImageForm(request.POST, request.FILES, instance=product)
            if form.is_valid():
                form.save()
                messages.success(request, f"Image uploaded successfully for {product.name}!")
                return redirect('product', pk=product_id)
        else:
            form = ProductImageForm(instance=product)
        
        return render(request, 'upload_product_image.html', {
            'form': form,
            'product': product
        })
    else:
        messages.error(request, "You don't have permission to upload images!")
        return redirect('home') 
