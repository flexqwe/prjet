from django.views.generic import TemplateView


class IndexView(TemplateView):
    template_name = 'index.html'


class LoginView(TemplateView):
    template_name = 'login.html'


class RegisterView(TemplateView):
    template_name = '../templates/register.html'


class ForgotPasswordView(TemplateView):
    template_name = 'forgot-password.html'


class ResetPasswordView(TemplateView):
    template_name = 'reset-password.html'


class ConfirmPasswordView(TemplateView):
    template_name = 'confirm-password.html'


class BlogView(TemplateView):
    template_name = 'blog.html'


class BlogDetailView(TemplateView):
    template_name = 'blog-detail.html'


class CheckoutView(TemplateView):
    template_name = 'checkout.html'


class SavatchaView(TemplateView):
    template_name = 'savatcha.html'


class MahsulotlarView(TemplateView):
    template_name = 'mahsulotlar.html'


class MahsulotDetailView(TemplateView):
    template_name = 'mahsulot-detail.html'


class BizHaqimizdaView(TemplateView):
    template_name = 'biz-haqimizda.html'


class AloqaView(TemplateView):
    template_name = 'aloqa.html'