from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

from app.views import (
    IndexView,
    UserLoginView,    # Изменено с LoginView на UserLoginView
    RegisterView,
    VerifyEmailView,
    UserLogoutView,
    ForgotPasswordView,
    ResetPasswordView,
    ConfirmPasswordView,
    BlogView,
    BlogDetailView,
    CheckoutView,
    SavatchaView,
    MahsulotlarView,
    MahsulotDetailView,
    BizHaqimizdaView,
    AloqaView,
)

urlpatterns = [
    path('admin/', admin.site.urls),

    # Главная и Аутентификация
    path('', IndexView.as_view(), name='index'),
    path('login/', UserLoginView.as_view(), name='login'),
    path('register/', RegisterView.as_view(), name='register'),
    path('verify-email/', VerifyEmailView.as_view(), name='verify-email'),
    path('logout/', UserLogoutView.as_view(), name='logout'),

    # Пароль
    path('forgot-password/', ForgotPasswordView.as_view(), name='forgot_password'),
    path('reset-password/', ResetPasswordView.as_view(), name='reset_password'),
    path('confirm-password/', ConfirmPasswordView.as_view(), name='confirm_password'),

    # Контент и Магазин
    path('blog/', BlogView.as_view(), name='blog'),
    path('blog-detail/', BlogDetailView.as_view(), name='blog_detail'),
    path('checkout/', CheckoutView.as_view(), name='checkout'),
    path('savatcha/', SavatchaView.as_view(), name='savatcha'),
    path('mahsulotlar/', MahsulotlarView.as_view(), name='mahsulotlar'),
    path('mahsulot-detail/', MahsulotDetailView.as_view(), name='mahsulot_detail'),

    # Инфо
    path('biz-haqimizda/', BizHaqimizdaView.as_view(), name='biz_haqimizda'),
    path('aloqa/', AloqaView.as_view(), name='aloqa'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
