from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from .views import user_login, dashboard_view

urlpatterns = [
    #path('login/', user_login, name='login'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(http_method_names=['get', 'post', 'options']), name='logout'),
    path('profil/', dashboard_view, name='user_profil'),
]