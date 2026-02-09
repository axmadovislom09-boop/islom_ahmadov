from django.shortcuts import render
from django.http import HttpResponse
from django.contrib.auth import authenticate, login
from .forms import LoginForm


# Create your views here.
def user_login(request):
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            print(data)
            user = authenticate(request, username=data['username'], password=data['password'])
            print(user)
            if user is not None:
                if user.is_active:
                    login(request, user)
                    return HttpResponse("Muvaffaqiyatli ro'yhatdan o'tdingiz!")
                else:
                    return HttpResponse("Sizning profilingiz faol holatda emas!")
            else:
                return HttpResponse("Login yoki parolda xatolik!")

    else:
        form = LoginForm()
        context = {
            'form': form
        }
        return render(request, 'registration/login.html', context)


def dashboard_view(request):
    user = request.user
    context = {
        'user':user
    }

    return render(request, 'pages/user_profil.html', context)