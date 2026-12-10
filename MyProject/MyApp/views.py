from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from .models import Equipment, EquipmentRequest

def index(request):
    equipment = Equipment.objects.filter(available=True).select_related('owner').order_by('-created_at')
    return render(request, 'index.html', {'equipment': equipment})

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Your account was created.')
            return redirect('index')
    else:
        form = UserCreationForm()
    return render(request, 'form.html', {'form': form, 'title': 'Create account', 'button': 'Register'})

def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect('index')
        messages.error(request, 'Username or password is incorrect.')
    else:
        form = AuthenticationForm(request)
    return render(request, 'form.html', {'form': form, 'title': 'Login', 'button': 'Login'})

def user_logout(request):
    if request.method == 'POST':
        logout(request)
    return redirect('index')

@login_required
def add_equipment(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        price = request.POST.get('price', '').strip()
        rent = request.POST.get('rent_per_day', '0').strip() or '0'
        if not name or not price:
            messages.error(request, 'Equipment name and sale price are required.')
        else:
            try:
                from decimal import Decimal, InvalidOperation
                price_value, rent_value = Decimal(price), Decimal(rent)
                if price_value < 0 or rent_value < 0:
                    raise InvalidOperation
                Equipment.objects.create(
                    owner=request.user, name=name,
                    category=request.POST.get('category', '').strip(),
                    description=request.POST.get('description', '').strip(),
                    price=price_value, rent_per_day=rent_value,
                    listing_type=request.POST.get('listing_type', 'both'),
                    location=request.POST.get('location', '').strip(),
                    owner_phone=request.POST.get('owner_phone', '').strip(),
                    photo=request.FILES.get('photo')
                )
                messages.success(request, 'Equipment listed successfully.')
                return redirect('index')
            except (InvalidOperation, ValueError):
                messages.error(request, 'Enter valid prices.')
    return render(request, 'equipment_form.html')

@login_required
@require_POST
def request_equipment(request, equipment_id, request_type):
    equipment = get_object_or_404(Equipment, pk=equipment_id, available=True)
    if equipment.owner_id == request.user.id:
        messages.error(request, "You cannot request your own equipment.")
    elif request_type not in ('buy', 'rent'):
        messages.error(request, 'Invalid request type.')
    elif request_type == 'buy' and equipment.listing_type not in ('sale', 'both'):
        messages.error(request, 'This equipment is not listed for sale.')
    elif request_type == 'rent' and equipment.listing_type not in ('rent', 'both'):
        messages.error(request, 'This equipment is not listed for rent.')
    else:
        obj, created = EquipmentRequest.objects.get_or_create(
            equipment=equipment, requester=request.user, request_type=request_type,
            defaults={'message': request.POST.get('message', '').strip()}
        )
        if created:
            messages.success(request, f'{request_type.title()} request sent to the owner.')
        else:
            messages.info(request, f'You have already sent a {request_type} request for this equipment.')
    return redirect('index')

@login_required
def my_requests(request):
    requests = EquipmentRequest.objects.filter(requester=request.user).select_related('equipment', 'equipment__owner').order_by('-created_at')
    return render(request, 'my_requests.html', {'requests': requests, 'owner_view': False})

@login_required
def owner_requests(request):
    requests = EquipmentRequest.objects.filter(equipment__owner=request.user).select_related('equipment', 'requester').order_by('-created_at')
    return render(request, 'owner_requests.html', {'requests': requests})

@login_required
@require_POST
def update_request(request, request_id, status):
    item = get_object_or_404(EquipmentRequest, pk=request_id, equipment__owner=request.user)
    if status in ('accepted', 'rejected') and item.status == 'pending':
        item.status = status
        item.save(update_fields=['status'])
        if status == 'accepted' and item.request_type == 'buy':
            item.equipment.available = False
            item.equipment.save(update_fields=['available'])
        messages.success(request, f'Request {status}.')
    return redirect('owner_requests')

@login_required
def my_listings(request):
    equipment = Equipment.objects.filter(owner=request.user).order_by('-created_at')
    return render(request, 'my_listings.html', {'equipment': equipment})
