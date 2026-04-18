from django.shortcuts import render, redirect, get_object_or_404
from .models import Client


def login_view(request):
    error = ''
    if request.method == 'POST':
        phone = request.POST.get('phone')
        password = request.POST.get('password')
        try:
            user = Client.objects.get(phone=phone, password=password)
            request.session['user_id'] = user.id
            return redirect('client_list')
        except Client.DoesNotExist:
            error = 'Неверный телефон или пароль'
    return render(request, 'login.html', {'error': error})


def register_view(request):
    error = ''
    if request.method == 'POST':
        try:
            Client.objects.create(
                last_name=request.POST['last_name'],
                first_name=request.POST['first_name'],
                middle_name=request.POST.get('middle_name', ''),
                phone=request.POST['phone'],
                password=request.POST['password'],
                birth_date=request.POST['birth_date'],
                gender=request.POST['gender'],
            )
            return redirect('login')
        except Exception as e:
            error = str(e)
    return render(request, 'register.html', {'error': error})


def logout_view(request):
    request.session.flush()
    return redirect('login')


def client_list(request):
    if not request.session.get('user_id'):
        return redirect('login')
    user = Client.objects.get(id=request.session['user_id'])
    clients = Client.objects.all()

    search = request.GET.get('search', '')
    gender_filter = request.GET.get('gender', '')
    sort = request.GET.get('sort', '')

    if search:
        clients = clients.filter(last_name__icontains=search)
    if gender_filter:
        clients = clients.filter(gender=gender_filter)
    if sort == 'name':
        clients = clients.order_by('first_name')

    return render(request, 'client_list.html', {
        'clients': clients,
        'user': user,
        'search': search,
        'gender_filter': gender_filter,
        'sort': sort,
    })


def add_client(request):
    if not request.session.get('user_id'):
        return redirect('login')
    user = Client.objects.get(id=request.session['user_id'])
    if not user.is_admin:
        return redirect('client_list')
    error = ''
    if request.method == 'POST':
        try:
            Client.objects.create(
                last_name=request.POST['last_name'],
                first_name=request.POST['first_name'],
                middle_name=request.POST.get('middle_name', ''),
                phone=request.POST['phone'],
                password=request.POST['password'],
                birth_date=request.POST['birth_date'],
                gender=request.POST['gender'],
                discount=request.POST.get('discount', 0),
                is_admin=bool(request.POST.get('is_admin')),
            )
            return redirect('client_list')
        except Exception as e:
            error = str(e)
    return render(request, 'add_client.html', {'error': error})


def delete_client(request, pk):
    if not request.session.get('user_id'):
        return redirect('login')
    user = Client.objects.get(id=request.session['user_id'])
    if not user.is_admin:
        return redirect('client_list')
    client = get_object_or_404(Client, pk=pk)
    client.delete()
    return redirect('client_list')
