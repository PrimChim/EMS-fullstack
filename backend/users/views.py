from .serializers import UserSerializer
from .models import Users
from .permissions import IsAdmin
from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response

# Create your views here.


class UserViewSet(viewsets.ModelViewSet):
    queryset = Users.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.is_authenticated and (user.is_admin or user.is_superuser):
            return Users.objects.all().order_by("-date_joined")
        # Non-admins only ever see themselves.
        return Users.objects.filter(id=self.request.user.id)

    def get_permissions(self):
        # User management (list/create/update/destroy) is admin-only.
        # Registration still happens publicly via djoser /auth/users/.
        if self.action in ["list", "create", "update", "partial_update", "destroy"]:
            return [IsAdmin()]
        return [permissions.IsAuthenticated()]

    @action(detail=False, methods=["get"], permission_classes=[permissions.IsAuthenticated])
    def me(self, request):
        serializer = self.get_serializer(request.user)
        return Response(serializer.data)
