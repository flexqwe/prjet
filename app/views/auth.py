from django.contrib.auth import logout
from django.contrib.auth.views import LoginView
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import CreateView

from app.form import RegisterForm, EmailLoginForm
from app.models import User
from app.utils import generate_code, send_register_email


class RegisterView(CreateView):
    form_class = RegisterForm
    template_name = "register.html"
    success_url = reverse_lazy("verify-email")

    def form_valid(self, form):
        # Сохраняем пользователя, но ставим is_active=False
        user = form.save(commit=False)
        user.is_active = False
        user.save()

        code = generate_code()
        self.request.session["verify_user_id"] = user.id
        self.request.session["verify_code"] = str(code)

        send_register_email(user.email, code)
        return redirect("verify-email")


class VerifyEmailView(View):
    template_name = "verify_email.html"  # Исправлено: должен быть шаблон верификации

    def get(self, request):
        return render(request, self.template_name)

    def post(self, request):
        code = request.POST.get("code")

        if code != request.session.get("verify_code"):
            return render(request, self.template_name, {"error": "Kod noto‘g‘ri"})

        user_id = request.session.get("verify_user_id")
        user = User.objects.get(id=user_id)
        user.is_active = True
        user.save()

        request.session.pop("verify_code", None)
        request.session.pop("verify_user_id", None)

        return redirect("login")


class UserLoginView(LoginView):
    authentication_form = EmailLoginForm
    template_name = "login.html"
    redirect_authenticated_user = True


class UserLogoutView(View):
    def get(self, request):
        logout(request)
        return redirect("login")

    def post(self, request):
        logout(request)
        return redirect("login")
