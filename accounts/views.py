from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .forms import RegisterForm,ProfileForm
from .models import Profile
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages


def register(request):

    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():

            user = User.objects.create_user(
                username=form.cleaned_data['username'],
                email=form.cleaned_data['email'],
                password=form.cleaned_data['password']
            )

            Profile.objects.create(
                user=user,
                role=form.cleaned_data['role']
            )
            
            messages.success(
    request,
    'Your account has been created successfully. Please login.'
)

            return redirect('login')

    else:
        form = RegisterForm()

    return render(
        request,
        'accounts/register.html',
        {'form': form}
    )


def user_login(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)
            
            messages.success(
    request,
    f'Welcome back, {user.username}!'
)


            return redirect('dashboard')

        else:

            return render(
                request,
                'accounts/login.html',
                {
                    'error': 'Invalid username or password.'
                }
            )

    return render(
        request,
        'accounts/login.html'
    )


def user_logout(request):

    logout(request)
    
    messages.success(
        request,
        'You have been logged out successfully.'
    )

    return redirect('home')

def dashboard(request):

    if not request.user.is_authenticated:
        return redirect('login')

    profile = request.user.profile

    if profile.role == 'jobseeker':
        return redirect('jobseeker_dashboard')

    if profile.role == 'employer':
        return redirect('employer_dashboard')

    return redirect('home')


def jobseeker_dashboard(request):

    if not request.user.is_authenticated:
        return redirect('login')

    profile = request.user.profile

    if profile.role != 'jobseeker':
        return redirect('home')

    return render(
        request,
        'accounts/jobseeker_dashboard.html'
    )


def employer_dashboard(request):

    if not request.user.is_authenticated:
        return redirect('login')

    profile = request.user.profile

    if profile.role != 'employer':
        return redirect('home')

    return render(
        request,
        'accounts/employer_dashboard.html'
    )
def profile(request):

    if not request.user.is_authenticated:
        return redirect('login')

    user_profile = request.user.profile

    return render(
        request,
        'accounts/profile.html',
        {
            'profile': user_profile
        }
    )    
def edit_profile(request):

    if not request.user.is_authenticated:
        return redirect('login')

    profile = request.user.profile

    if request.method == 'POST':

        form = ProfileForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if form.is_valid():

            form.save()

            return redirect('profile')

    else:

        form = ProfileForm(
            instance=profile
        )

    return render(
        request,
        'accounts/edit_profile.html',
        {'form': form}
    )    