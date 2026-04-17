from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.db.models import Q
from django.core.paginator import Paginator
from store_app.models import Product, Categories, Brand, Colour, Filter_Price, Contact_us, Order, OrderItem, Feedback
from E_shop.forms import ProductForm, CategoryForm, BrandForm, ColourForm, FilterPriceForm, ContactUsForm, FeedbackForm


# Check if user is admin/staff
def is_admin(user):
    return user.is_staff or user.is_superuser


# ============== AUTHENTICATION ==============

def admin_login(request):
    """Admin login view"""
    if request.user.is_authenticated and is_admin(request.user):
        return redirect('admin_dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            if is_admin(user):
                login(request, user)
                messages.success(request, f'Welcome back, {user.first_name or user.username}!')
                return redirect('admin_dashboard')
            else:
                messages.error(request, 'You do not have admin privileges.')
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'admin_portal/login.html')


def admin_logout(request):
    """Admin logout view"""
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('admin_login')


# ============== DASHBOARD ==============
@login_required(login_url='admin_login')
def admin_dashboard(request):
    """Admin dashboard view"""
    if not is_admin(request.user):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('admin_login')
    
    products_count = Product.objects.count()
    orders_count = Order.objects.count()
    contacts_count = Contact_us.objects.count()
    users_count = User.objects.count()
    brands_count = Brand.objects.count()
    categories_count = Categories.objects.count()
    
    # Recent orders
    recent_orders = Order.objects.all().order_by('-date')[:5]
    
    # Recent products
    recent_products = Product.objects.all().order_by('-created_date')[:5]
    
    context = {
        'products_count': products_count,
        'orders_count': orders_count,
        'contacts_count': contacts_count,
        'users_count': users_count,
        'brands_count': brands_count,
        'categories_count': categories_count,
        'recent_orders': recent_orders,
        'recent_products': recent_products,
    }
    return render(request, 'admin_portal/dashboard.html', context)


# ============== PRODUCTS ==============

@login_required(login_url='admin_login')
def product_list(request):
    """List all products with search and pagination"""
    if not is_admin(request.user):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('admin_login')
    
    products = Product.objects.all().order_by('-created_date')
    search_query = request.GET.get('search', '')
    category_filter = request.GET.get('category', '')
    
    if search_query:
        products = products.filter(
            Q(name__icontains=search_query) | 
            Q(description__icontains=search_query)
        )
    
    if category_filter:
        products = products.filter(categories__id=category_filter)
    
    # Pagination
    paginator = Paginator(products, 10)
    page_number = request.GET.get('page')
    products = paginator.get_page(page_number)
    
    categories = Categories.objects.all()
    
    context = {
        'products': products,
        'search_query': search_query,
        'category_filter': category_filter,
        'categories': categories,
    }
    return render(request, 'admin_portal/product_list.html', context)


@login_required(login_url='admin_login')
def product_add(request):
    """Add new product"""
    if not is_admin(request.user):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('admin_login')
    
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save()
            messages.success(request, f'Product "{product.name}" added successfully!')
            return redirect('product_list')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = ProductForm()
    
    context = {'form': form, 'title': 'Add New Product'}
    return render(request, 'admin_portal/product_form.html', context)


@login_required(login_url='admin_login')
def product_edit(request, pk):
    """Edit product"""
    if not is_admin(request.user):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('admin_login')
    
    product = get_object_or_404(Product, pk=pk)
    
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, f'Product "{product.name}" updated successfully!')
            return redirect('product_list')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = ProductForm(instance=product)
    
    context = {'form': form, 'product': product, 'title': 'Edit Product'}
    return render(request, 'admin_portal/product_form.html', context)


@login_required(login_url='admin_login')
def product_delete(request, pk):
    """Delete product"""
    if not is_admin(request.user):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('admin_login')
    
    product = get_object_or_404(Product, pk=pk)
    
    if request.method == 'POST':
        product_name = product.name
        product.delete()
        messages.success(request, f'Product "{product_name}" deleted successfully!')
        return redirect('product_list')
    
    context = {'product': product}
    return render(request, 'admin_portal/product_confirm_delete.html', context)


# ============== CATEGORIES ==============

@login_required(login_url='admin_login')
def category_list(request):
    """List all categories with search"""
    if not is_admin(request.user):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('admin_login')
    
    categories = Categories.objects.all().order_by('name')
    search_query = request.GET.get('search', '')
    
    if search_query:
        categories = categories.filter(name__icontains=search_query)
    
    # Pagination
    paginator = Paginator(categories, 15)
    page_number = request.GET.get('page')
    categories = paginator.get_page(page_number)
    
    context = {
        'categories': categories,
        'search_query': search_query,
        'title': 'Categories'
    }
    return render(request, 'admin_portal/category_list.html', context)


@login_required(login_url='admin_login')
def category_add(request):
    """Add new category"""
    if not is_admin(request.user):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('admin_login')
    
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            category = form.save()
            messages.success(request, f'Category "{category.name}" added successfully!')
            return redirect('category_list')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = CategoryForm()
    
    context = {'form': form, 'title': 'Add New Category'}
    return render(request, 'admin_portal/category_form.html', context)


@login_required(login_url='admin_login')
def category_edit(request, pk):
    """Edit category"""
    if not is_admin(request.user):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('admin_login')
    
    category = get_object_or_404(Categories, pk=pk)
    
    if request.method == 'POST':
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            messages.success(request, f'Category "{category.name}" updated successfully!')
            return redirect('category_list')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = CategoryForm(instance=category)
    
    context = {'form': form, 'category': category, 'title': 'Edit Category'}
    return render(request, 'admin_portal/category_form.html', context)


@login_required(login_url='admin_login')
def category_delete(request, pk):
    """Delete category"""
    if not is_admin(request.user):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('admin_login')
    
    category = get_object_or_404(Categories, pk=pk)
    
    if request.method == 'POST':
        category_name = category.name
        category.delete()
        messages.success(request, f'Category "{category_name}" deleted successfully!')
        return redirect('category_list')
    
    context = {'category': category}
    return render(request, 'admin_portal/category_confirm_delete.html', context)


# ============== BRANDS ==============

@login_required(login_url='admin_login')
def brand_list(request):
    """List all brands"""
    if not is_admin(request.user):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('admin_login')
    
    brands = Brand.objects.all().order_by('name')
    search_query = request.GET.get('search', '')
    
    if search_query:
        brands = brands.filter(name__icontains=search_query)
    
    paginator = Paginator(brands, 15)
    page_number = request.GET.get('page')
    brands = paginator.get_page(page_number)
    
    context = {
        'brands': brands,
        'search_query': search_query,
        'title': 'Brands'
    }
    return render(request, 'admin_portal/brand_list.html', context)


@login_required(login_url='admin_login')
def brand_add(request):
    """Add new brand"""
    if not is_admin(request.user):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('admin_login')
    
    if request.method == 'POST':
        form = BrandForm(request.POST)
        if form.is_valid():
            brand = form.save()
            messages.success(request, f'Brand "{brand.name}" added successfully!')
            return redirect('brand_list')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = BrandForm()
    
    context = {'form': form, 'title': 'Add New Brand'}
    return render(request, 'admin_portal/brand_form.html', context)


@login_required(login_url='admin_login')
def brand_edit(request, pk):
    """Edit brand"""
    if not is_admin(request.user):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('admin_login')
    
    brand = get_object_or_404(Brand, pk=pk)
    
    if request.method == 'POST':
        form = BrandForm(request.POST, instance=brand)
        if form.is_valid():
            form.save()
            messages.success(request, f'Brand "{brand.name}" updated successfully!')
            return redirect('brand_list')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = BrandForm(instance=brand)
    
    context = {'form': form, 'brand': brand, 'title': 'Edit Brand'}
    return render(request, 'admin_portal/brand_form.html', context)


@login_required(login_url='admin_login')
def brand_delete(request, pk):
    """Delete brand"""
    if not is_admin(request.user):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('admin_login')
    
    brand = get_object_or_404(Brand, pk=pk)
    
    if request.method == 'POST':
        brand_name = brand.name
        brand.delete()
        messages.success(request, f'Brand "{brand_name}" deleted successfully!')
        return redirect('brand_list')
    
    context = {'brand': brand}
    return render(request, 'admin_portal/brand_confirm_delete.html', context)


# ============== COLOURS ==============

@login_required(login_url='admin_login')
def colour_list(request):
    """List all colours"""
    if not is_admin(request.user):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('admin_login')
    
    colours = Colour.objects.all().order_by('name')
    search_query = request.GET.get('search', '')
    
    if search_query:
        colours = colours.filter(name__icontains=search_query)
    
    paginator = Paginator(colours, 15)
    page_number = request.GET.get('page')
    colours = paginator.get_page(page_number)
    
    context = {
        'colours': colours,
        'search_query': search_query,
        'title': 'Colours'
    }
    return render(request, 'admin_portal/colour_list.html', context)


@login_required(login_url='admin_login')
def colour_add(request):
    """Add new colour"""
    if not is_admin(request.user):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('admin_login')
    
    if request.method == 'POST':
        form = ColourForm(request.POST)
        if form.is_valid():
            colour = form.save()
            messages.success(request, f'Colour "{colour.name}" added successfully!')
            return redirect('colour_list')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = ColourForm()
    
    context = {'form': form, 'title': 'Add New Colour'}
    return render(request, 'admin_portal/colour_form.html', context)


@login_required(login_url='admin_login')
def colour_edit(request, pk):
    """Edit colour"""
    if not is_admin(request.user):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('admin_login')
    
    colour = get_object_or_404(Colour, pk=pk)
    
    if request.method == 'POST':
        form = ColourForm(request.POST, instance=colour)
        if form.is_valid():
            form.save()
            messages.success(request, f'Colour "{colour.name}" updated successfully!')
            return redirect('colour_list')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = ColourForm(instance=colour)
    
    context = {'form': form, 'colour': colour, 'title': 'Edit Colour'}
    return render(request, 'admin_portal/colour_form.html', context)


@login_required(login_url='admin_login')
def colour_delete(request, pk):
    """Delete colour"""
    if not is_admin(request.user):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('admin_login')
    
    colour = get_object_or_404(Colour, pk=pk)
    
    if request.method == 'POST':
        colour_name = colour.name
        colour.delete()
        messages.success(request, f'Colour "{colour_name}" deleted successfully!')
        return redirect('colour_list')
    
    context = {'colour': colour}
    return render(request, 'admin_portal/colour_confirm_delete.html', context)


# ============== FILTER PRICES ==============

@login_required(login_url='admin_login')
def filter_price_list(request):
    """List all price filters"""
    if not is_admin(request.user):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('admin_login')
    
    prices = Filter_Price.objects.all().order_by('price')
    
    paginator = Paginator(prices, 15)
    page_number = request.GET.get('page')
    prices = paginator.get_page(page_number)
    
    context = {
        'prices': prices,
        'title': 'Price Filters'
    }
    return render(request, 'admin_portal/filter_price_list.html', context)


@login_required(login_url='admin_login')
def filter_price_add(request):
    """Add new price filter"""
    if not is_admin(request.user):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('admin_login')
    
    if request.method == 'POST':
        form = FilterPriceForm(request.POST)
        if form.is_valid():
            filter_price = form.save()
            messages.success(request, f'Price filter "{filter_price.price}" added successfully!')
            return redirect('filter_price_list')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = FilterPriceForm()
    
    context = {'form': form, 'title': 'Add New Price Filter'}
    return render(request, 'admin_portal/filter_price_form.html', context)


@login_required(login_url='admin_login')
def filter_price_delete(request, pk):
    """Delete price filter"""
    if not is_admin(request.user):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('admin_login')
    
    filter_price = get_object_or_404(Filter_Price, pk=pk)
    
    if request.method == 'POST':
        price_range = filter_price.price
        filter_price.delete()
        messages.success(request, f'Price filter "{price_range}" deleted successfully!')
        return redirect('filter_price_list')
    
    context = {'filter_price': filter_price}
    return render(request, 'admin_portal/filter_price_confirm_delete.html', context)


# ============== ORDERS ==============

@login_required(login_url='admin_login')
def order_list(request):
    """List all orders with search and filter"""
    if not is_admin(request.user):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('admin_login')
    
    orders = Order.objects.all().order_by('-date')
    search_query = request.GET.get('search', '')
    paid_filter = request.GET.get('paid', '')
    
    if search_query:
        orders = orders.filter(
            Q(firstname__icontains=search_query) |
            Q(lastname__icontains=search_query) |
            Q(email__icontains=search_query)
        )
    
    if paid_filter:
        orders = orders.filter(paid=paid_filter == 'true')
    
    paginator = Paginator(orders, 10)
    page_number = request.GET.get('page')
    orders = paginator.get_page(page_number)
    
    context = {
        'orders': orders,
        'search_query': search_query,
        'paid_filter': paid_filter,
    }
    return render(request, 'admin_portal/order_list.html', context)


@login_required(login_url='admin_login')
def order_view(request, pk):
    """View order details"""
    if not is_admin(request.user):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('admin_login')
    
    order = get_object_or_404(Order, pk=pk)
    order_items = OrderItem.objects.filter(order=order)
    
    context = {
        'order': order,
        'order_items': order_items
    }
    return render(request, 'admin_portal/order_detail.html', context)


@login_required(login_url='admin_login')
def order_update(request, pk):
    """Update order status"""
    if not is_admin(request.user):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('admin_login')
    
    order = get_object_or_404(Order, pk=pk)
    
    if request.method == 'POST':
        paid = request.POST.get('paid')
        order.paid = paid == 'on'
        order.save()
        messages.success(request, 'Order updated successfully!')
        return redirect('order_list')
    
    context = {'order': order}
    return render(request, 'admin_portal/order_update.html', context)


# ============== USERS ==============

@login_required(login_url='admin_login')
def user_list(request):
    """List all users"""
    if not is_admin(request.user):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('admin_login')
    
    users = User.objects.all().order_by('-date_joined')
    search_query = request.GET.get('search', '')
    
    if search_query:
        users = users.filter(
            Q(username__icontains=search_query) |
            Q(email__icontains=search_query) |
            Q(first_name__icontains=search_query)
        )
    
    paginator = Paginator(users, 15)
    page_number = request.GET.get('page')
    users = paginator.get_page(page_number)
    
    context = {
        'users': users,
        'search_query': search_query,
    }
    return render(request, 'admin_portal/user_list.html', context)


# ============== CONTACT US ==============

@login_required(login_url='admin_login')
def contact_list(request):
    """List all contact messages"""
    if not is_admin(request.user):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('admin_login')
    
    contacts = Contact_us.objects.all().order_by('-date')
    search_query = request.GET.get('search', '')
    
    if search_query:
        contacts = contacts.filter(
            Q(name__icontains=search_query) |
            Q(email__icontains=search_query)
        )
    
    paginator = Paginator(contacts, 15)
    page_number = request.GET.get('page')
    contacts = paginator.get_page(page_number)
    
    context = {
        'contacts': contacts,
        'search_query': search_query,
    }
    return render(request, 'admin_portal/contact_list.html', context)


@login_required(login_url='admin_login')
def contact_view(request, pk):
    """View contact message details"""
    if not is_admin(request.user):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('admin_login')
    
    contact = get_object_or_404(Contact_us, pk=pk)
    context = {'contact': contact}
    return render(request, 'admin_portal/contact_detail.html', context)


@login_required(login_url='admin_login')
def contact_delete(request, pk):
    """Delete contact message"""
    if not is_admin(request.user):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('admin_login')
    
    contact = get_object_or_404(Contact_us, pk=pk)
    
    if request.method == 'POST':
        contact.delete()
        messages.success(request, 'Contact message deleted successfully!')
        return redirect('contact_list')
    
    context = {'contact': contact}
    return render(request, 'admin_portal/contact_confirm_delete.html', context)


# ============== FEEDBACK ==============

@login_required(login_url='admin_login')
def feedback_list(request):
    """List all feedback"""
    if not is_admin(request.user):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('admin_login')
    
    feedbacks = Feedback.objects.all().order_by('-date')
    search_query = request.GET.get('search', '')
    
    if search_query:
        feedbacks = feedbacks.filter(
            Q(fname__icontains=search_query) |
            Q(email__icontains=search_query)
        )
    
    paginator = Paginator(feedbacks, 15)
    page_number = request.GET.get('page')
    feedbacks = paginator.get_page(page_number)
    
    context = {
        'feedbacks': feedbacks,
        'search_query': search_query,
    }
    return render(request, 'admin_portal/feedback_list.html', context)


@login_required(login_url='admin_login')
def feedback_view(request, pk):
    """View feedback details"""
    if not is_admin(request.user):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('admin_login')
    
    feedback = get_object_or_404(Feedback, pk=pk)
    context = {'feedback': feedback}
    return render(request, 'admin_portal/feedback_detail.html', context)


@login_required(login_url='admin_login')
def feedback_delete(request, pk):
    """Delete feedback"""
    if not is_admin(request.user):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('admin_login')
    
    feedback = get_object_or_404(Feedback, pk=pk)
    
    if request.method == 'POST':
        feedback.delete()
        messages.success(request, 'Feedback deleted successfully!')
        return redirect('feedback_list')
    
    context = {'feedback': feedback}
    return render(request, 'admin_portal/feedback_confirm_delete.html', context)
