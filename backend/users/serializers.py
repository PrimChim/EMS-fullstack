from .models import Users
from rest_framework import serializers


class UserSerializer(serializers.HyperlinkedModelSerializer):
    role = serializers.ChoiceField(choices=Users.Role.choices, required=False)

    class Meta:
        model = Users
        fields = [
            "url",
            "username",
            "first_name",
            "last_name",
            "email",
            "role",
            "is_active",
            "date_joined",
        ]
        read_only_fields = ["is_staff", "is_superuser", "date_joined"]