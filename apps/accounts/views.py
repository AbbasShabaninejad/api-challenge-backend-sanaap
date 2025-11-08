from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.exceptions import PermissionDenied
from django.contrib.auth import login, logout, get_user_model
from rest_framework.views import APIView

from .serializers import RegisterSerializer, LoginSerializer, AdminSetRoleSerializer

User = get_user_model()


class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(
            {
                "message": "ثبت‌نام با موفقیت انجام شد.",
                "user": {
                    "id": user.id,
                    "username": user.username,
                    "email": user.email,
                    "role": user.role,
                    # 'data' : serializer.data
                },
            },
            status=status.HTTP_201_CREATED,
        )


class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data["user"]
        login(request, user)
        return Response(
            {
                "message": "ورود موفقیت‌آمیز بود.",
                "user": {
                    "id": user.id,
                    "username": user.username,
                    "email": user.email,
                    "role": user.role,
                },
            },
            status=status.HTTP_200_OK,
        )


class LogoutView(APIView):
    def post(self, request):
        logout(request)
        return Response({"message": "خروج موفقیت‌آمیز بود."}, status=status.HTTP_200_OK)


class AdminSetRoleView(generics.UpdateAPIView):
    queryset = User.objects.all()
    serializer_class = AdminSetRoleSerializer
    permission_classes = [IsAuthenticated]
    lookup_url_kwarg = "user_id"

    def update(self, request, *args, **kwargs):
        if request.user.role != "admin":
            raise PermissionDenied("فقط مدیر مجاز است نقش کاربران را تغییر دهد.")
        return super().dispatch(request, *args, **kwargs)
