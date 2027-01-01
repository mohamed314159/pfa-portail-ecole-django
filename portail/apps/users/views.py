from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.utils.translation import gettext_lazy as _
from django.views.decorators.http import require_http_methods
from .forms import EMSILoginForm

@require_http_methods(["GET", "POST"])
def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = EMSILoginForm(request, data=request.POST)
        if form.is_valid():
            matricule = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=matricule, password=password)
            if user is not None:
                login(request, user)
                return redirect('dashboard')
    else:
        form = EMSILoginForm()
    
    return render(request, 'users/login.html', {'form': form})

@login_required
def dashboard_view(request):
    # Redirection basée sur le rôle
    role_redirects = {
        'student': 'student_dashboard',
        'professor': 'professor_dashboard',
        'admin': 'admin_dashboard',
        'staff': 'staff_dashboard'
    }
    return redirect(role_redirects.get(request.user.role, 'login'))

@login_required
def logout_view(request):
    from django.contrib.auth import logout
    logout(request)
    return redirect('login')