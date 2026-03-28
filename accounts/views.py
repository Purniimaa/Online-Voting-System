import random
import string
import bcrypt
from datetime import date

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken

from .models import Citizen, Voter
from .serializers import RegisterSerializer, LoginSerializer


def generate_voter_id() -> str:
    """Generates a 7-character alphanumeric Voter ID — same logic as server.ts"""
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=7))


class RegisterView(APIView):
    """
    POST /api/voting/register/
    Mirrors the /api/voting/register/ route in server.ts
    """

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        data             = serializer.validated_data
        citizenship_num  = data["citizenshipNumber"]
        first_name       = data["firstName"]
        last_name        = data["lastName"]
        district         = data["district"]
        municipality     = data["municipality"]
        ward             = str(data["ward"]).zfill(2)   # padStart(2, '0')
        password         = data["password"]

        # ── Step 1: Check if already registered ──────────────────────────────
        if Voter.objects.filter(citizenship_id=citizenship_num).exists():
            return Response(
                {"message": "This Citizenship Number is already registered."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # ── Step 2: Verify against Citizen database ───────────────────────────
        full_name = f"{first_name} {last_name}"
        address   = f"{district}, {municipality}, Ward {ward}"

        try:
            citizen = Citizen.objects.get(
                citizenship_number=citizenship_num,
                full_name__iexact=full_name,
                address__iexact=address,
            )
        except Citizen.DoesNotExist:
            return Response(
                {"message": "Incorrect details or citizen not found in database."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # ── Step 3: Age eligibility check (18+) ──────────────────────────────
        today = date.today()
        dob   = citizen.date_of_birth
        age   = today.year - dob.year - (
            (today.month, today.day) < (dob.month, dob.day)
        )

        if age < 18:
            return Response(
                {"message": "Citizen is not eligible to vote (under 18)."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # ── Step 4: Hash password & create voter ──────────────────────────────
        hashed_pw = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
        voter_id  = generate_voter_id()

        voter = Voter.objects.create(
            voter_id=voter_id,
            citizenship=citizen,
            first_name=first_name,
            last_name=last_name,
            password=hashed_pw,
        )

        print(f"User registered successfully: {voter}")

        return Response({
            "message": "Registration successful!",
            "voterId": voter_id,
        })


class LoginView(APIView):
    """
    POST /api/voting/login/
    Mirrors the /api/voting/login/ route in server.ts
    """

    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        identifier = serializer.validated_data["identifier"]   # Voter ID
        password   = serializer.validated_data["password"]

        # ── Demo shortcut (matches server.ts mock login) ──────────────────────
        if identifier in ("VOTE-ADMIN", "VOTE-DEMO") and not Voter.objects.exists():
            return Response({"token": "mock-jwt-token"})

        # ── Normal login ──────────────────────────────────────────────────────
        try:
            voter = Voter.objects.get(voter_id=identifier)
        except Voter.DoesNotExist:
            return Response(
                {"message": "Invalid credentials. Please check your Voter ID and Password."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        if not bcrypt.checkpw(password.encode(), voter.password.encode()):
            return Response(
                {"message": "Invalid credentials. Please check your Voter ID and Password."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # ── Generate real JWT token ───────────────────────────────────────────
        refresh = RefreshToken()
        refresh["voter_id"]   = voter.voter_id
        refresh["first_name"] = voter.first_name

        return Response({
            "token": str(refresh.access_token),
            "user": {
                "firstName": voter.first_name,
                "lastName":  voter.last_name,
                "voterId":   voter.voter_id,
            },
        })