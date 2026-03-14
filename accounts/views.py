from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate

from .serializers import RegisterSerializer, LoginSerializer


# ─── Register View ──────────────────────────────────────
# URL: POST /api/auth/register/
class RegisterView(APIView):
    permission_classes = [AllowAny]  # no login required

    def post(self, request):

        # step 1: check if data is valid
        serializer = RegisterSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=400)
            # example error: { "email": ["Email already registered"] }

        # step 2: save user to database
        serializer.save()

        # step 3: return success message
        return Response(
            {'message': 'Account created! Please login.'},
            status=201   # 201 = something was created
        )


# ─── Login View ─────────────────────────────────────────
# URL: POST /api/auth/login/
class LoginView(APIView):
    permission_classes = [AllowAny]  # no login required

    def post(self, request):

        # step 1: check if data is valid
        serializer = LoginSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=400)

        email    = serializer.validated_data['email']
        password = serializer.validated_data['password']

        # step 2: check email and password in database
        user = authenticate(request, username=email, password=password)

        # step 3: if wrong email or password
        if user is None:
            return Response(
                {'error': 'Wrong email or password'},
                status=401   # 401 = not authorized
            )

        # step 4: generate JWT token for this user
        refresh = RefreshToken.for_user(user)

        # step 5: return token + user info to React
        return Response({
            'access'  : str(refresh.access_token),  # use this for API calls
            'refresh' : str(refresh),               # use this to refresh token
            'user': {
                'email'   : user.email,
                'fullName': user.full_name,
                'role'    : user.role,
            }
        }, status=200)