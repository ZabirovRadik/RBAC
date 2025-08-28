from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .decorators import role_required

# Главная страница для неавторизованных пользователей
def home(request):
    if request.user.is_authenticated:
        # Если пользователь авторизован, перенаправляем в личный кабинет
        return redirect('accounts:index')
    return render(request, 'accounts/home.html')

# Личный кабинет (после авторизации)
@login_required
def index(request):
    return render(request, 'accounts/index.html')

# Страница только для врачей и администраторов
@login_required
@role_required(['Администратор', 'Врач'])
def doctor_admin_dashboard(request):
    context = {'message': 'Это панель для врачей и админов!'}
    return render(request, 'accounts/dashboard.html', context)

# Страница только для пациентов
@login_required
@role_required(['Пациент'])
def patient_dashboard(request):
    context = {'message': 'Это ваша личная медицинская карта!'}
    return render(request, 'accounts/dashboard.html', context)