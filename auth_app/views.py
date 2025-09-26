from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

from auth_app.forms import RegisterForm


from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Order, MenuItem, OrderItem
import json

@csrf_exempt  # (Only for testing, better to use CSRF token in production)
def confirm_order(request):
    if request.method == "POST":
        data = json.loads(request.body)

        item_ids = data.get("items", [])
        total_price = data.get("total_price", 0)

        order = Order.objects.create(
            customer=request.user if request.user.is_authenticated else None,
            total_price=total_price
        )
        order.items.set(MenuItem.objects.filter(id__in=item_ids))
        order.save()

        return JsonResponse({"status": "success", "order_id": order.id})

    return JsonResponse({"status": "error", "message": "Invalid request"}, status=400)


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')  # ✅ lowercase
        password = request.POST.get('password')  # ✅ lowercase

        user = authenticate(request, username=username, password=password)  # ✅ lowercase variables
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            return render(request, "auth_app/login.html", {'error': 'Invalid credentials'})

    return render(request, "auth_app/login.html")


from django.shortcuts import render, redirect
from .forms import RegisterForm


def home_view(request):
    return render(request, "auth_app/index.html")


def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('ogin')   # after successful registration
    else:
        form = RegisterForm()          # for GET request, show empty form

    # ✅ Always return something (form page)
    return render(request, "auth_app/register.html", {'form': form})
 


@login_required(login_url='login')
def dashboard_view(request):
    return render(request, "auth_app/dashboard.html")

@login_required
def logout_view(request):
    logout(request)
    return redirect ('login')       



# Create your views here.




def menu_view(request):
    items = MenuItem.objects.all().order_by('id')
    return render(request, "auth_app/menu.html", {"items": items})

def save_order(request):
    if request.method != "POST":
        return JsonResponse({"success": False, "error": "POST only"}, status=405)

    try:
        data = json.loads(request.body)
        items = data.get("items", [])  # list of dicts: {"id": "...", "price": ..., "name": ...}

        total = sum(float(i["price"]) for i in items)
        order = Order.objects.create(total_price=total)

        for i in items:
            menu_item = MenuItem.objects.get(id=i["id"])
            OrderItem.objects.create(order=order, menu_item=menu_item, quantity=1)

        return JsonResponse({"success": True, "order_id": order.id})
    except Exception as e:
        return JsonResponse({"success": False, "error": str(e)}, status=400)