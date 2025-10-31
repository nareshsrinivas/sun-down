from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.shortcuts import redirect, render, get_object_or_404
from .models import *
from .forms import *
def register_view(request):
    if request.method=='POST':
        form=UserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/login/')
    else:
        form=UserForm()
    return render(request,'user/register.html',{'form':form})
def login_view(request):
    if request.method=="POST":
        form=login_form(request.POST)
        if form.is_valid():
            form.cleaned_data['username']
            request.session['user']=form.cleaned_data.get('username')
            request.session['is_log_in']=True
            return redirect('/show_prod/')
    else:
        form=login_form()
    return render(request,'user/login.html',{'form':form})
def profile_view(request):
    if request.session['user']:
        user=User.objects.get(username=request.session['user'])
        return render(request,'user/profile.html',{'user':user})
    else:
        return redirect('/login/')
def logout_view(request):
    request.session['is_log_in']=False
    del request.session['user']
    return redirect('/login/')
@login_required(login_url='/login/')
def add_address(request):
    if request.method=="POST":
        form=Address_Form(request.POST)
        if form.is_valid():
            add=form.save(commit=False)
            user=User.objects.get(username=request.session['user'])
            add.user=user
            add.save()
            return redirect('/show_add/')
    else:
        form=Address_Form()
    return render(request,'user/add.html',{'form':form})
def read_address(request):
    c_user=request.session['user']
    obj=address.objects.filter(pk=1)
    return render(request,'user/read_add.html',{'obj':obj})
def update_add(request,pk):
    obj=address.objects.get(pk=pk)
    if request.method=="POST":
        form=Address_Form(request.POST,instance=obj)
        if form.is_valid():
            form.save()
            return redirect('/show_add/')
    else:
        form=Address_Form(instance=obj)
    return render(request,'user/update.html',{'form':form})
def delete_add(request,pk):
    add=address.objects.get(pk=pk)
    add.delete()
    return HttpResponse('<h3>address deleted </h3>')
def add_product(request):
    if request.method=='POST':
        form=Product_Form(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('/show_prod/')
    else:
        form=Product_Form()
    return render(request,'product/add_product.html',{'form':form})
def product_detail(request,pk):
    obj=Product.objects.get(pk=pk)
    return render(request,'product/product_detail.html',{'data':obj})
def show_product(request):
    obj=Product.objects.all()
    return render(request,'product/show.html',{'data':obj})

def add_to_cart(request, pk):
    product = Product.objects.get(pk=pk)
    user=User.objects.get(username=request.session['user'])
    cart, created = Cart.objects.get_or_create(user=user)
    cart_item, created = CartItem.objects.get_or_create(cart=cart, product=product)

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    messages.success(request, f"Added {product.title} to your cart.")
    return redirect('/show_cart/')

# View to display the cart

def cart_view(request):
    global item_price
    usr=request.session['user']
    user=User.objects.get(username=usr)
    cart = Cart.objects.get(user=user)
    item_price = [item.product.discounted_price * item.quantity for item in cart.items.all()]
    total_price = sum(item.product.discounted_price * item.quantity for item in cart.items.all())
    return render(request, 'product/show_cart.html', {'cart': cart, 'total_price': total_price,'price':item_price})

# View to place an order

def place_order(request):
    user=User.objects.get(username=request.session['user'])
    cart = Cart.objects.get(user=user)
    if cart.items.count() == 0:
        messages.error(request, "Your cart is empty!")
        return redirect('/show_cart/')

    order = Order.objects.create(user=user, total_price=0)
    total_price = 0

    for item in cart.items.all():
        order.items.add(item)
        total_price += item.product.discounted_price * item.quantity

    order.total_price = total_price
    order.save()

    #cart.items.all().delete()  # Clear the cart after order is placed
    #messages.success(request, "Your order has been placed successfully!")
    return redirect('app:order_detail', order_id= order.id)

def order_detail(request, order_id):
    user = User.objects.get(username=request.session['user'])
    order = get_object_or_404(Order, id=order_id, user=user)
    return render(request, 'product/order_detail.html', {'order': order})
def confirm_order(request,order_id):
    user = User.objects.get(username=request.session['user'])
    order = get_object_or_404(Order, id=order_id, user=user)
    if request.method=='POST':
        order.status='orderd'
        order.save()
        return render(request,'product/success.html')
    else:
        return redirect('app:order_detail',order_id=order.id)

def show_order(request):
    user=User.objects.get(username=request.session['user'])
    orders=Order.objects.filter(user=user)
    return render(request,'product/show_order.html',{'orders':orders})
