from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin


class UserManager(BaseUserManager):

    def create_user(self, email, password, full_name):
        email = self.normalize_email(email)   # makes email lowercase
        user  = self.model(email=email, full_name=full_name)
        user.set_password(password)           # encrypts password
        user.save()
        return user

    def create_superuser(self, email, password, full_name):
        user             = self.create_user(email, password, full_name)
        user.is_staff    = True   # can access admin panel
        user.is_superuser = True  # has all permissions
        user.role        = 'admin'
        user.save()
        return user

class User(AbstractBaseUser, PermissionsMixin):

    # user can be either admin or voter
    ROLES = [
        ('admin', 'Admin'),
        ('voter', 'Voter'),
    ]

    email     = models.EmailField(unique=True)        # login with email
    full_name = models.CharField(max_length=150)      # display name
    role      = models.CharField(max_length=10, choices=ROLES, default='voter')
    is_active = models.BooleanField(default=True)     # can login or not
    is_staff  = models.BooleanField(default=False)    # admin panel access

    USERNAME_FIELD  = 'email'        # use email instead of username
    REQUIRED_FIELDS = ['full_name']  # required when creating superuser
    objects         = UserManager()  # use our custom manager

    def __str__(self):
        return self.email            # shows email in admin panel