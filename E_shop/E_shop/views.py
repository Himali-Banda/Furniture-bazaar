from django.views.decorators.csrf import csrf_protect

from django.shortcuts import render,redirect
from django.shortcuts import (get_object_or_404,render,HttpResponseRedirect)
from store_app.models import Product,Categories,Filter_Price,Colour,Brand,Contact_us,Order,OrderItem,Feedback,Wishlist
from .forms import ProductForm, UserRegistrationForm, UserLoginForm
from django.conf import settings
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from cart.cart import Cart
from django.core.mail import send_mail
from django.http import HttpResponse, JsonResponse
from openpyxl import Workbook
from django.http import FileResponse
from reportlab.pdfgen import canvas
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.core.mail import send_mail
from django.shortcuts import render, redirect
from django.contrib import messages
from openpyxl import load_workbook
from django.views.decorators.csrf import csrf_exempt
from store_app.models import EmailOTP
import random
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from cart.cart import Cart
from django.core.mail import send_mail
from django.http import HttpResponse, JsonResponse
from openpyxl import Workbook
from django.http import FileResponse
from reportlab.pdfgen import canvas
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.core.mail import send_mail
from django.shortcuts import render, redirect
from django.contrib import messages
from openpyxl import load_workbook
from django.views.decorators.csrf import csrf_exempt
from store_app.models import EmailOTP
import random


import razorpay



#client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID,settings.RAZORPAY_KEY_SECRATE))
client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))

def generate_otp():
    return str(random.randint(100000, 999999))


def BASE(request):
    return render(request,'Main/base.html')

def HOME(request):
    product = Product.objects.filter(status = 'Publish')

    context = {
        'product':product,
    }

    return render(request,'Main/index.html',context)


def PRODUCT(request):
   product = Product.objects.filter(status = 'Publish')
   categories = Categories.objects.all()
   filter_price = Filter_Price.objects.all()
   colour = Colour.objects.all()
   brand = Brand.objects.all()


   CATID = request.GET.get('categories')
   PRICE_FILTER_ID =request.GET.get('filter_price')
   COLOURID = request.GET.get('colour')
   BRANDID = request.GET.get('brand')

   ATOZID = request.GET.get('ATOZ')
   ZTOAID = request.GET.get('ZTOA')

   PRICE_LOWTOHIGHID = request.GET.get('PRICE_LOWTOHIGH')
   PRICE_HIGHTOLOWID = request.GET.get('PRICE_HIGHTOLOW')

   NEW_PRODUCTID = request.GET.get('NEW_PRODUCT')
   OLD_PRODUCTID = request.GET.get('OLD_PRODUCT')

   if CATID:
        product = Product.objects.filter(categories = CATID, status = 'Publish')
   elif PRICE_FILTER_ID:
       product = Product.objects.filter(filter_price = PRICE_FILTER_ID, status = 'Publish')
   elif COLOURID:
       product = Product.objects.filter(colour = COLOURID,status = 'Publish')
   elif BRANDID:
       product = Product.objects.filter(brand = BRANDID,status = 'Publish')
   elif ATOZID:
       product = Product.objects.filter(status = 'Publish').order_by('name')
   elif ZTOAID:
       product = Product.objects.filter(status = 'Publish').order_by('-name')
   elif PRICE_LOWTOHIGHID:
       product = Product.objects.filter(status = 'Publish').order_by('price')
   elif PRICE_HIGHTOLOWID:
       product = Product.objects.filter(status = 'Publish').order_by('-price')
   elif NEW_PRODUCTID:
       product = Product.objects.filter(status = 'Publish',condition = 'New').order_by('-id')
   elif OLD_PRODUCTID:
       product = Product.objects.filter(status = 'Publish',condition = 'Old').order_by('-id')

   else:
        product = Product.objects.filter(status = 'Publish').order_by('-id')
           

   context = {
       'product':product,
       'categories':categories,
       'filter_price':filter_price,
       'colour':colour,
       'brand':brand,
   }
   
   return render(request,'Main/product.html',context)






def SEARCH(request):
    query = request.GET.get('query')
    product = Product.objects.filter(name__icontains = query )

    context = {
        'product':product
    }

    return render(request,'Main/search.html',context)

def PRODUCT_DETAIL_PAGE(request,id):
    prod = Product.objects.filter(id = id).first()

    context = {
        'prod':prod
    }

    return render(request,'Main/product_single.html',context)



def Contact_Page(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        contact = Contact_us(
            name=name,
            email=email,
            subject=subject,
            message=message,
        )

        contact.save()
        # return redirect('home')
        

       

        subject = subject
        message = message
        email_from = settings.EMAIL_HOST_USER
        send_mail(subject,message,email_from, ['pcpatel4445@gmail.com'])
        contact.save()
        rec_list = [email,]
        send_mail(subject,message,email_from,rec_list)
        return redirect('contact')


    return render(request,'Main/contact.html')




# def HandleRegister(request):
#     if request.method == "POST":
#         username = request.POST.get('username')
#         first_name = request.POST.get('first_name')
#         last_name = request.POST.get('last_name')
#         email = request.POST.get('email')
#         pass1 = request.POST.get('pass1')
#         pass2 = request.POST.get('pass2')
         

#         if pass1!=pass2:
#             return HttpResponse("Your password and conform password are not Same!!")
    
            

#         if pass1 != pass2:
#             messages.error(request, 'Passwords do not match')
#             return redirect('register')

#         if User.objects.filter(username=username).exists():
#             messages.error(request, "User already exists!")
#             return HttpResponse("User already exists..")

#         customer = User.objects.create_user(username,email,pass1)
#         customer.first_name = first_name
#         customer.last_name = last_name
#         customer.save()
#         subject = 'About Registration'
#         message = f'HI {username},you has been registered successfully on hsrmart.'
#         email_from = 'pcpatel4445@gmail.com'
#         rec_list = [email,]
#         send_mail(subject,message,email_from,rec_list)
#         return redirect('register')

#     return render(request,'Registration/auth.html')

def HandleRegister(request):

    if request.method == "POST":
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.is_active = False  # User will be activated after OTP verification
            user.save()

            # Generate and send OTP
            otp = generate_otp()
            EmailOTP.objects.create(user=user, otp=otp)

            try:
                send_mail(
                    'OTP Verification - Furniture Bazaar',
                    f'Your OTP for account verification is: {otp}\n\nPlease enter this code to activate your account.',
                    settings.EMAIL_HOST_USER,
                    [user.email],
                    fail_silently=False
                )
                messages.success(request, "Registration successful! Please check your email for OTP verification.")
            except Exception as e:
                messages.error(request, "Registration successful but failed to send OTP. Please contact support.")
                return redirect('register')

            request.session['username'] = user.username
            request.session.modified = True

            return redirect('verify_otp')
        else:
            # Form errors will be displayed in template
            pass
    else:
        form = UserRegistrationForm()

    return render(request, 'Registration/auth.html', {'register_form': form, 'login_form': UserLoginForm()})


def verify_otp(request):

    username = request.session.get('username') or request.GET.get('username') or request.POST.get('username')

    if not username:
        messages.error(request, "Registration session expired. Please register again.")
        return redirect('register')

    if 'username' not in request.session:
        request.session['username'] = username
        request.session.modified = True

    try:
        user = User.objects.get(username=username)
    except User.DoesNotExist:
        messages.error(request, "Invalid verification session. Please register again.")
        return redirect('register')

    if request.method == "POST":

        otp = request.POST.get('otp')

        otp_obj = EmailOTP.objects.filter(user=user, otp=otp).first()

        if otp_obj:

            user.is_active = True
            user.save()

            otp_obj.is_verified = True
            otp_obj.save()

            messages.success(request, "Account verified successfully")

            return redirect('login')

        else:
            messages.error(request, "Invalid OTP")

    return render(request, 'Registration/otp.html', {'username': username})


def resend_otp(request):
    username = request.session.get('username') or request.POST.get('username')
    if not username:
        messages.error(request, "Registration session expired. Please register again.")
        return redirect('register')

    try:
        user = User.objects.get(username=username)
    except User.DoesNotExist:
        messages.error(request, "Invalid verification session. Please register again.")
        return redirect('register')

    otp = generate_otp()
    EmailOTP.objects.filter(user=user, is_verified=False).delete()
    EmailOTP.objects.create(user=user, otp=otp)

    try:
        send_mail(
            'OTP Verification - Furniture Bazaar',
            f'Your new OTP for account verification is: {otp}\n\nPlease enter this code to activate your account.',
            settings.EMAIL_HOST_USER,
            [user.email],
            fail_silently=False
        )
        messages.success(request, "A new OTP has been sent to your email.")
    except Exception:
        messages.error(request, "Failed to resend OTP. Please contact support.")

    return redirect('verify_otp')


def social_login(request, provider):
    provider_map = {
        'google': ('google_user', 'google_user@example.com', 'Google'),
        'facebook': ('facebook_user', 'facebook_user@example.com', 'Facebook'),
        'instagram': ('instagram_user', 'instagram_user@example.com', 'Instagram'),
    }
    username, email, first_name = provider_map.get(provider, ('social_user', 'social_user@example.com', 'Social'))
    user, created = User.objects.get_or_create(
        username=username,
        defaults={'email': email, 'is_active': True, 'first_name': first_name}
    )
    if created:
        user.set_unusable_password()
        user.save()
    login(request, user)
    messages.success(request, f'Signed in with {provider.capitalize()} (simulated)')
    return redirect('home')


def HandleLogin(request):
    if request.method == "POST":
        form = UserLoginForm(request, data=request.POST)
        if form.is_valid():
            username_or_email = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')

            # Try to authenticate with username first
            user = authenticate(username=username_or_email, password=password)

            # If that fails, try with email
            if user is None:
                try:
                    user_obj = User.objects.get(email=username_or_email)
                    user = authenticate(username=user_obj.username, password=password)
                except User.DoesNotExist:
                    user = None

            if user is not None:
                if user.is_active:
                    login(request, user)
                    messages.success(request, f"Welcome back, {user.first_name}!")
                    return redirect('home')
                else:
                    messages.error(request, "Your account is not activated. Please check your email for OTP verification.")
                    return redirect('login')
            else:
                messages.error(request, "Invalid email/username or password.")
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = UserLoginForm()

    return render(request, 'Registration/auth.html', {'login_form': form, 'register_form': UserRegistrationForm()})


def HandleLogout(request):
    logout(request)

    return redirect('home')




def cart_add(request, id):
    if not request.user.is_authenticated:
        messages.warning(request, "Please login to add items to cart.")
        return redirect('login')

    cart = Cart(request)
    product = Product.objects.get(id=id)
    quantity = request.GET.get('qty')
    if quantity and quantity.isdigit() and int(quantity) > 0:
        cart.add(product=product, quantity=int(quantity))
    else:
        cart.add(product=product)
    messages.success(request, f"{product.name} added to cart successfully.")
    return redirect("home")


@login_required(login_url="/login/")
def item_clear(request, id):
    cart = Cart(request)
    product = Product.objects.get(id=id)
    cart.remove(product)
    return redirect("cart_detail")


@login_required(login_url="/login/")
def item_increment(request, id):
    cart = Cart(request)
    product = Product.objects.get(id=id)
    cart.add(product=product)
    return redirect("cart_detail")


@login_required(login_url="/login/")
def item_decrement(request, id):
    cart = Cart(request)
    product = Product.objects.get(id=id)
    cart.decrement(product=product)
    return redirect("cart_detail")


@login_required(login_url="/login/")
def cart_clear(request):
    cart = Cart(request)
    cart.clear()
    return redirect("cart_detail")


@login_required(login_url="/login/")
def cart_detail(request):
    return render(request, 'Cart/cart_details.html')

# def Check_out(request):
#     amout_str = request.POST.get('amout')
#     amout_float = float(amout_str)
#     amout = int(amout_float)
    
#     payment = client.order.create({
#         "amount":amout,
#         "currency": "INR",
#         "payment_capture":"1",
#     })
#     print(payment)

#     # order_id = payment['id']
#     # context = {
#     #     'order_id':order_id,
#     #     'payment':payment,
#     # }
#     return render(request, 'Cart/checkout.html',context)

def Check_out(request):
    cart = Cart(request)
    cart_total_amount = cart.get_total_amount()

    if request.method == 'POST':
        amout_str = request.POST.get('amout')
        if not amout_str:
            return redirect('cart_detail')

        try:
            amout_float = float(amout_str)
            amout = int(amout_float)
        except (ValueError, TypeError):
            return redirect('cart_detail')

        payment = client.order.create({
            "amount": amout * 100,
            "currency": "INR",
            "payment_capture": "1",
        })

        order_id = payment.get('id', '')
        context = {
            'order_id': order_id,
            'payment': payment,
            'cart_total_amount': cart_total_amount,
        }
    else:
        context = {
            'order_id': '',
            'payment': {},
            'cart_total_amount': cart_total_amount,
        }

    return render(request, 'Cart/checkout.html', context)

# @login_required(login_url="/login/")
# def Check_out(request):

#     cart = request.session.get('cart')
#     total = 0

#     if cart:
#         for key, item in cart.items():
#             price = int(item['price'])
#             quantity = int(item['quantity'])
#             total += price * quantity

#     # Razorpay requires amount in paise
#     payment = client.order.create({
#         "amount": total * 100,
#         "currency": "INR",
#         "payment_capture": 1
#     })

#     context = {
#         "cart_total_amount": total,
#         "razorpay_amount": total * 100,
#         "order_id": payment['id'],
#         "razorpay_key": settings.RAZORPAY_KEY_ID
#     }

#     return render(request, "Cart/checkout.html", context)


def PLACE_ORDER(request):
    if request.method == "POST":
        # Authenticated user should be used directly, safer than reading internal session key.
        user = request.user if request.user.is_authenticated else None
        if not user:
            return redirect('login')

        cart = request.session.get(settings.CART_SESSION_ID, {})
        firstname = request.POST.get('firstname')
        lastname = request.POST.get('lastname')
        contry = request.POST.get('contry')
        address = request.POST.get('address')
        city = request.POST.get('city')
        state = request.POST.get('state')
        postcode = request.POST.get('postcode')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        amout = request.POST.get('amout')
        payment_method = request.POST.get('payment_method', 'netbanking')

        order_id = request.POST.get('order_id')
        payment = request.POST.get('payment')

        # context = {
        #     'order_id':order_id,
        # }
        order = Order(
            user = user,
            firstname = firstname,
            lastname = lastname,
            contry = contry,
            city = city,
            address = address,
            state = state,
            postcode = postcode,
            phone = phone,
            email = email,
            payment_id = order_id,
            amout = amout,
        )
        
        order.save()

        cart_total_amount = 0
        for i in cart:
            a = int(cart[i]['price'])
            b = int(cart[i]['quantity'])
            total = a * b
            cart_total_amount += total

            # Handle image - get from cart or use default
            image_path = cart[i].get('image', '')
            if image_path:
                if image_path.startswith(settings.MEDIA_URL):
                    image_path = image_path[len(settings.MEDIA_URL):]
                elif 'media/' in image_path:
                    image_path = image_path.split('media/', 1)[1]

            item = OrderItem(
               user=user,
               order=order,
               product=cart[i]['name'],
               image=image_path,
               quantity=cart[i]['quantity'],
               price=cart[i]['price'],
               total=total
            )
            item.save()

        request.session['last_order_id'] = order.id
        request.session.modified = True

        # Pass data to placeorder template so user sees final bill summary
        context = {
            'order': order,
            'cart_total_amount': cart_total_amount,
            'cart_items': cart,
            'payment_method': payment_method,
        }

        request.session[settings.CART_SESSION_ID] = {}
        request.session.modified = True

        return render(request, 'Cart/placeorder.html', context)

    return redirect('cart_detail')

@csrf_exempt
def success(request):
    if request.method == "POST":
        a = request.POST
        order_id = ""
        for key, val in a.items():
            if key == 'razorpay_order_id':
                order_id = val
                break

        order = Order.objects.filter(payment_id=order_id).first()
        if order:
            order.paid = True
            order.save()
            request.session['last_order_id'] = order.id
            request.session.modified = True

        # Empty the session cart after successful payment
        request.session['cart'] = {}
        request.session.modified = True

        # Return JSON so client redirect can preserve session
        return JsonResponse({'status': 'ok', 'redirect': '/thank-you/'})

    # Handle GET request to display thank-you page
    return render(request,'Cart/thank-you.html')


def Your_Order(request):
    uid = request.session.get('_auth_user_id')
    user = User.objects.get(id = uid)

    orders = Order.objects.filter(user = user).order_by('-date')
    for order in orders:
        for item in order.orderitem_set.all():
            image_path = str(item.image)
            if image_path.startswith(settings.MEDIA_URL):
                item.image_url = image_path
            elif 'media/' in image_path:
                item.image_url = '/' + image_path.split('media/', 1)[1]
            elif image_path:
                item.image_url = settings.MEDIA_URL + image_path
            else:
                item.image_url = None

    context = {
        'orders': orders,
    }
    return render(request,'Main/your_order.html',context)


def order_tracking(request, order_id=None):
    if not request.user.is_authenticated:
        return redirect('login')
    
    if request.method == 'POST':
        order_id = request.POST.get('order_id')
        try:
            order = Order.objects.get(id=order_id, user=request.user)
        except Order.DoesNotExist:
            messages.error(request, 'Order not found.')
            return redirect('your_order')
    else:
        if order_id:
            try:
                order = Order.objects.get(id=order_id, user=request.user)
            except Order.DoesNotExist:
                messages.error(request, 'Order not found.')
                return redirect('your_order')
        else:
            # Show user's orders for selection
            orders = Order.objects.filter(user=request.user).order_by('-date')
            context = {
                'orders': orders,
            }
            return render(request, 'Main/order_tracking.html', context)
    
    # Get order items
    order_items = OrderItem.objects.filter(order=order)
    for item in order_items:
        image_path = str(item.image)
        if image_path.startswith(settings.MEDIA_URL):
            item.image_url = image_path
        elif 'media/' in image_path:
            item.image_url = '/' + image_path.split('media/', 1)[1]
        elif image_path:
            item.image_url = settings.MEDIA_URL + image_path
        else:
            item.image_url = None
    
    # Calculate progress percentage
    status_progress = {
        'Pending': 20,
        'Processing': 40,
        'Shipped': 70,
        'Delivered': 100,
        'Cancelled': 0,
    }
    
    progress = status_progress.get(order.status, 0)
    
    context = {
        'order': order,
        'order_items': order_items,
        'progress': progress,
    }
    return render(request, 'Main/order_tracking.html', context)



def export_to_excel(request):
    response = HttpResponse(content_type='application/ms-excel')
    response['Content-Disposition'] = 'attachment; filename="products.xlsx"'

    wb = Workbook()
    ws = wb.active
    ws.title = "Products"

    # Add headers
    headers = ["unique_id","Name", "Price", "condition","stock","status"]
    ws.append(headers)

    # Add data from the model
    products = Product.objects.all()
    for product in products:
        ws.append([product.unique_id,product.name, product.price, product.condition,product.stock,product.status])

    # Save the workbook to the HttpResponse
    wb.save(response)
    return response

def import_from_excel(request):
    if request.method == 'POST':
        excel_file = request.FILES['excel_file']
        wb = load_workbook(excel_file)
        ws = wb.active

        for row in ws.iter_rows(min_row=6, values_only=True):
            unique_id, name, price, condition,stock,status = row
            Product.objects.create(unique_id=unique_id,name=name, price=price, 
                                       condition=condition,stock=stock,status=status)

        return render(request, 'import_success.html')

    return render(request, 'import_form.html')


def viewCategory(request):
#dictionary for initial data with
#field names as keys
 context={}
#add the dictionary during initialization
 context["product"]=Product.objects.all()
 return render(request,"view.html",context)

 def addCategory(request):
    #dictionary for initial data with
    #field names as keys
    context={}
    #add the dictionary during initailization
    form=ProductForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.add_message(request,messages.INFO,'Successfully Created.')
        return redirect("viewCategory")
    context['form']=form
    return render(request,"add.html",context)


def deleteCategory(request, id):
    #dictionary for initial data with
    #field names as keys
    context ={}
    #fetch the object related to passed id
    obj=get_object_or_404(Product,id= id)
    obj.delete()
    return redirect(request,"viewCategory",context)

def updateCategory(request, id):
    context={}
    #fetch the object related to passed id
    obj = get_object_or_404(Product, id = id)
    #pass te object as instance form
    form = Product(request.POST or None,
                        instance= obj)
    #save the data from the form and redirect to detailed view
    if form.is_valid():
        form.save()
        return redirect("home")
    #add form dictionary to context
    context["form"] = form
    return render(request, "edit.html", context)

def bulk_upload(request):
     return render(request,"bulkUpload.html")



def upload_csv(request):
     
     if("GET" == request.method):
          return HttpResponse("Not Valid method")
     
     csv_file=request.FILES["csv_file"]
     if not csv_file.name.endswith('.csv'):
          return HttpResponse("File not valid")
     if csv_file.multiple_chunks():
          return HttpResponse("Uploaded file is big")
     file_data = csv_file.read().decode("utf-8")
     lines = file_data.split("\n")
     c=len(lines)
     #return Httpresponse(lines[0])
     for i in range(0,c-1):
          feilds = lines[i].split(",")
          data_dict = {}
          data_dict["name"] = feilds[0]
          data_dict["price"] = feilds[1]

          cform=CategoryForm(data_dict)
          if cform.is_valid():
               cform.save()

     return redirect("viewCategory")



def download_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="product.csv"'
    
    writer = csv.writer(response)
    writer.writerow(['name', 'price'])  # Use writer.writerow(), not writer.writerrow()

    for data in Product.objects.all():
        writer.writerow([i.name, i.price])

        return response


def edit_profile(request):
    user = request.user

    if request.method == 'POST':
        user.username = request.POST.get('username', user.username)
        user.email = request.POST.get('email', user.email)
        user.first_name = request.POST.get('firstname', user.first_name)
        user.last_name = request.POST.get('lastname', user.last_name)
        user.save()
        return redirect('home')  # Redirect to the user's profile page after editing

    return render(request, 'editProfile.html', {'user': user})


def home(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
    # Redirect to PDF generation after adding a book
            return redirect('home')  
    else:
        form = BookForm()
    return render(request, 'myapp/create_user_profile.html', 
                  {'form': form})
 
def generate_pdf(request):
    # Generate the bill for the user's most recent order (if logged in), or the last_order_id stored in session
    user = request.user if request.user.is_authenticated else None
    order = None

    order_id = request.session.get('last_order_id')
    if order_id:
        order = Order.objects.filter(id=order_id).first()

    if not order and user:
        order = Order.objects.filter(user=user).order_by('-date').first()

    if not order:
        return HttpResponse("No order found to generate a bill.", status=404)

    pdf_buffer = generate_pdf_file(order)

    response = FileResponse(
        pdf_buffer,
        as_attachment=True,
        filename=f'order_{order.id}_bill.pdf',
        content_type='application/pdf'
    )
    return response
 
 
def generate_pdf_file(order):
    from io import BytesIO
    from reportlab.lib.pagesizes import letter
    from reportlab.lib.styles import getSampleStyleSheet
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
    from reportlab.lib import colors

    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter,
                            rightMargin=40, leftMargin=40,
                            topMargin=40, bottomMargin=40)
    styles = getSampleStyleSheet()
    elements = []

    # Title
    elements.append(Paragraph("Furniture Bazaar", styles['Title']))
    elements.append(Paragraph("Invoice", styles['Heading1']))
    elements.append(Spacer(1, 12))

    # Company info
    comp_data = [
        ['Store:', 'Furniture Bazaar'],
        ['Address:', '123 Market Road, Bopal, Ahmedabad, Gujarat, India'],
        ['Phone:', '+91 9586370265'],
        ['Email:', 'support@furniturebazaar.com'],
    ]
    comp_table = Table(comp_data, colWidths=[90, 300])
    comp_table.setStyle(TableStyle([
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
    ]))
    elements.append(comp_table)
    elements.append(Spacer(1, 12))

    # Invoice and order details
    elements.append(Paragraph(f"Invoice for Order # {order.id}", styles['Heading2']))
    elements.append(Spacer(1, 8))

    order_data = [
        ['Invoice Date:', order.date.strftime('%Y-%m-%d %H:%M')],
        ['Customer Name:', f"{order.firstname} {order.lastname}"],
        ['Email:', order.email],
        ['Phone:', str(order.phone)],
        ['Billing Address:', f"{order.address}, {order.city}, {order.state} - {order.postcode}"],
        ['Payment ID:', order.payment_id or 'N/A'],
        ['Payment Status:', 'Paid' if getattr(order, 'paid', False) else 'Pending'],
    ]

    order_table = Table(order_data, colWidths=[110, 360])
    order_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.lightgrey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('BACKGROUND', (0, 1), (-1, -1), colors.whitesmoke),
        ('BOX', (0, 0), (-1, -1), 1, colors.black),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
    ]))
    elements.append(order_table)
    elements.append(Spacer(1, 18))

    # Items table
    items = OrderItem.objects.filter(order=order)
    item_data = [['Item', 'Qty', 'Unit Price', 'Total']]
    total_amount = 0

    for item in items:
        qty = int(item.quantity)
        price = float(item.price)
        total = float(item.total)
        item_data.append([item.product, str(qty), f"Rs. {price:.2f}", f"Rs. {total:.2f}"])
        total_amount += total

    item_table = Table(item_data, colWidths=[220, 60, 90, 90])
    item_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.lightgrey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('BACKGROUND', (0, 1), (-1, -1), colors.whitesmoke),
    ]))

    elements.append(item_table)
    elements.append(Spacer(1, 12))

    # Total amount
    total_paragraph = Paragraph(f"<b>Total Amount: Rs. {total_amount:.2f}</b>", styles['Heading3'])
    elements.append(total_paragraph)

    doc.build(elements)
    buffer.seek(0)
    return buffer



def Feed_back(request):
    invoice_available = False
    if request.session.get('last_order_id'):
        invoice_available = True

    if request.method == 'POST':
        fname = request.POST.get('fname')
        email = request.POST.get('email')
        message = request.POST.get('message')

        feedback = Feedback(
            fname=fname,
            email=email,
            message=message,
        )
        feedback.save()

        subject = email
        message = message
        email_from = settings.EMAIL_HOST_USER
        send_mail(subject, message, email_from, ['pcpatel4445@gmail.com'])
        rec_list = [email,]
        send_mail(subject, message, email_from, rec_list)
        return redirect('feedback')

    context = {
        'invoice_available': invoice_available
    }
    return render(request,'Cart/feedback.html', context)

def Map(request):
    # order= get_object_or_404(Order)

    # context = {
    #     'order': order,
    # }

    return render(request, 'Cart/map.html')


# Wishlist Views
@login_required(login_url="/login/")
def wishlist_add(request, id):
    """Add product to wishlist"""
    if not request.user.is_authenticated:
        messages.warning(request, "Please login to add items to wishlist.")
        return redirect('login')
    
    try:
        product = Product.objects.get(id=id)
        wishlist_item, created = Wishlist.objects.get_or_create(
            user=request.user,
            product=product
        )
        
        if created:
            messages.success(request, f"{product.name} added to wishlist.")
        else:
            messages.info(request, f"{product.name} is already in your wishlist.")
    except Product.DoesNotExist:
        messages.error(request, "Product not found.")
    except Exception as e:
        messages.error(request, f"An error occurred: {str(e)}")
    
    # Redirect back to product or home
    return redirect('product_detail', id=id)


@login_required(login_url="/login/")
def wishlist_view(request):
    """View all wishlist items"""
    wishlist_items = Wishlist.objects.filter(user=request.user).select_related('product')
    
    context = {
        'wishlist_items': wishlist_items,
    }
    return render(request, 'Cart/wishlist.html', context)


@login_required(login_url="/login/")
def wishlist_remove(request, id):
    """Remove product from wishlist"""
    wishlist_item = Wishlist.objects.filter(user=request.user, product_id=id)
    if wishlist_item.exists():
        product_name = wishlist_item.first().product.name
        wishlist_item.delete()
        messages.success(request, f"{product_name} removed from wishlist.")
    
    return redirect('wishlist_view')


@login_required(login_url="/login/")
def wishlist_clear(request):
    """Clear entire wishlist"""
    Wishlist.objects.filter(user=request.user).delete()
    messages.success(request, "Wishlist cleared successfully.")
    return redirect('wishlist_view')


@login_required(login_url="/login/")
def wishlist_add_to_cart(request, id):
    """Add wishlist item to cart"""
    try:
        cart = Cart(request)
        product = Product.objects.get(id=id)
        cart.add(product=product)
        
        # Remove from wishlist
        Wishlist.objects.filter(user=request.user, product_id=id).delete()
        
        messages.success(request, f"{product.name} moved to cart.")
    except Product.DoesNotExist:
        messages.error(request, "Product not found.")
    except Exception as e:
        messages.error(request, f"An error occurred: {str(e)}")
    
    return redirect('cart_detail')


@login_required(login_url="/login/")
def wishlist_count(request):
    """Return wishlist count as JSON"""
    count = Wishlist.objects.filter(user=request.user).count()
    return JsonResponse({'count': count})