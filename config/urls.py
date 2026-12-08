from django.contrib import admin
from django.urls import path
from login.views import login_view
from django.contrib.auth import views as auth_views
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from trips.views import RegisterUserView
from dashboard.views import dashboard_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/', login_view, name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('', dashboard_view, name='dashboard'),

    path('api/auth/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/auth/register/', RegisterUserView.as_view(), name='register_user'),
    path('api/auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]