import time
from django.shortcuts import render, redirect
from django.views import View
from app.models import User
from app.utils import generate_code, send_register_email

class ForgotPasswordView(View):
    template_name = "forgot-password.html"

    def get(self, request):
        return render(request, self.template_name)

    def post(self, request):
        email = request.POST.get("email")
        user = User.objects.filter(email=email).first()

        if not user:
            return render(request, self.template_name, {"error": "Bunday foydalanuvchi topilmadi"})

        code = generate_code()
        request.session["reset_code"] = str(code)
        request.session["reset_user_id"] = user.id
        request.session["reset_time"] = time.time()

        send_register_email(user.email, code)
        return redirect("confirm_password")

# ПЕРЕИМЕНОВАНО: Теперь совпадает с urls.py
class ConfirmPasswordView(View):
    template_name = "confirm-password.html"

    def get(self, request):
        return render(request, self.template_name)

    def post(self, request):
        code = request.POST.get("code")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        # Проверка времени действия кода (5 минут)
        reset_time = request.session.get("reset_time", 0)
        if time.time() - reset_time > 300:
            return render(request, self.template_name, {"error": "Kod eskirgan"})

        if code != request.session.get("reset_code"):
            return render(request, self.template_name, {"error": "Kod noto‘g‘ri"})

        if password != confirm_password:
            return render(request, self.template_name, {"error": "Parollar mos emas"})

        user = User.objects.filter(id=request.session.get("reset_user_id")).first()
        if not user:
            return redirect("forgot_password")

        user.set_password(password)
        user.save()
        request.session.flush() # Полная очистка сессии после успеха
        return redirect("login")
