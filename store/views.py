from django.shortcuts import render, redirect,get_object_or_404
from django.contrib import messages
from .models import *
from django.views.decorators.http import require_POST


from django.shortcuts import render, redirect
from django.contrib import messages
from .models import ContactMessage

def contact_form(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        subject = request.POST.get("subject")
        message_content = request.POST.get("message")

        # Save to database
        ContactMessage.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message_content
        )

        messages.success(request, "Your message has been sent successfully!")
        return redirect("ContactUs")  # change to your URL name

    return render(request, "store/contact.html")


def checkout(request):
    cart = request.session.get("cart", {})

    if not cart:
        messages.error(request, "Your cart is empty.")
        return redirect("cart")

    cart_items = []
    total_price = 0

    for product_id, quantity in cart.items():
        product = Product.objects.get(id=product_id)
        subtotal = product.price * quantity

        cart_items.append({
            "product": product,
            "quantity": quantity,
            "subtotal": subtotal,
        })

        total_price += subtotal

    return render(request, "store/checkout.html", {
        "cart_items": cart_items,
        "total_price": total_price,
    })


def place_order(request):
    if request.method == "POST":

        cart = request.session.get("cart", {})

        if not cart:
            messages.error(request, "Your cart is empty.")
            return redirect("cart")

        cart_items = []
        total_price = 0

        for product_id, quantity in cart.items():
            product = Product.objects.get(id=product_id)
            subtotal = product.price * quantity

            cart_items.append({
                "product": product,
                "quantity": quantity,
                "subtotal": subtotal,
            })

            total_price += subtotal

    
        order = Order(
            full_name=request.POST.get("full_name"),
            email=request.POST.get("email"),
            phone=request.POST.get("phone"),
            address=request.POST.get("address"),
            city=request.POST.get("city"),
            postal_code=request.POST.get("postal_code"),
            country=request.POST.get("country"),
            notes=request.POST.get("notes"),
            subtotal=total_price,
            shipping_cost=100,
            total=total_price,
            items=cart_items,
        )

        order.save()

        # clear cart
        request.session['cart'] = {}
        messages.success(request, "Your order has been placed successfully!")
        return redirect("Cart")


    return redirect("Cart")

def admin_orders(request):
    orders = Order.objects.order_by('-created_at')
    return render(request, "admin/orders.html", {"orders": orders})

def change_order_status(request, order_id):
    if request.method == "POST":
        status = request.POST.get("status")
        order = Order.objects.get(id=order_id)
        order.status = status
        order.save()
        return redirect("admin_orders")
   
def add_to_cart(request, product_id, quantity):
    product = get_object_or_404(Product, id=product_id)

    cart = request.session.get('cart', {})

    cart[str(product_id)] = cart.get(str(product_id), 0) + int(quantity)

    request.session['cart'] = cart

    return redirect('Cart')


def Cart(request):
    cart = request.session.get('cart', {})
    products = []
    total = 0

    for product_id, qty in cart.items():
        product = Product.objects.get(id=product_id)
        product.total_price = product.price * qty
        product.qty = qty
        total += product.total_price
        products.append(product)

    return render(request, 'store/cart.html', {
        'products': products,
        'total': total
    })

def update_cart(request, product_id, action):
    cart = request.session.get('cart', {})

    if action == "increase":
        cart[str(product_id)] += 1
    elif action == "decrease":
        if cart[str(product_id)] > 1:
            cart[str(product_id)] -= 1

    request.session['cart'] = cart
    return redirect('Cart')


def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})

    cart.pop(str(product_id), None)

    request.session['cart'] = cart
    return redirect('Cart')


def home(request):
    featured_products = Product.objects.filter(is_featured=True, active=True)
    if featured_products.exists():
        print("\n--- DEBUGGING FEATURED PRODUCTS IMAGES ---")
        for product in featured_products:
            print(product.image)
                
    return render(request, 'store/home.html', {'featured_products': featured_products})


def about(request):
    return render(request, 'store/about.html')
    
def privacy(request):
    return render(request, 'store/privacy.html') 

def TermsAndConditions(request):
    return render(request, 'store/TermsAndConditions.html') 

def ContactUs(request):
    return render(request, 'store/ContactUs.html') 

def Shop(request):
    products = Product.objects.all()   # Fetch all products from DB
    return render(request, 'store/Shop.html', {'products': products})

def admin_panel(request):
    return render(request, 'store/admin-panel.html') 

def list_product(request):
    return render(request, 'store/list-product.html') 

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'store/product_view.html', {"product": product})