from .auth import UserLoginView, RegisterView, UserLogoutView, VerifyEmailView
from .others import *
# Изменено: ResetPasswordView заменен на ConfirmPasswordView
from .auto_forgot import ForgotPasswordView, ConfirmPasswordView
