from django.contrib.auth.base_user import AbstractBaseUser
from authentication.models import CustomUser
from django.contrib.auth.backends import BaseBackend
from django.db.models import Q
from django.core.exceptions import ValidationError
from django.utils.timezone import datetime, get_current_timezone

class AuthBackend(BaseBackend):
    def authenticate(self, request, username=None, password=None, **kwargs):
        try:
            user = CustomUser.objects.get(Q(email=username) | Q(mobile=username))
            if password:
                password_check = user.check_password(password)
                if not password_check:
                    raise Exception("Password didn't match.")
            if not user.is_active:
                raise ValidationError("This account is marked not active, Please contact admin.")
            if user.is_blocked:
                raise ValidationError("This account has been blocked, Please contact admin.")
            # user.last_login = datetime.now(tz=get_current_timezone())
            user.last_login = datetime.now()
            user.save()
            return user
        except CustomUser.DoesNotExist as e:
            raise ValidationError("No User Found with the given email.")
        
    def get_user(self, user_id: int) -> AbstractBaseUser | None:
        try:
            return CustomUser.objects.get(id=user_id)
        except CustomUser.DoesNotExist as e:
            raise ValidationError("No User Found with the given email.")