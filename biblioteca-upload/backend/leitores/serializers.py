from django.contrib.auth.hashers import make_password
from rest_framework import serializers

from .models import Leitor


class LeitorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Leitor
        fields = ("id", "nome", "email", "senha", "data_cadastro")
        read_only_fields = ("id", "data_cadastro")
        extra_kwargs = {
            "senha": {"write_only": True},
        }

    def create(self, validated_data):
        validated_data["senha"] = make_password(validated_data["senha"])
        return super().create(validated_data)

    def update(self, instance, validated_data):
        if "senha" in validated_data:
            validated_data["senha"] = make_password(validated_data["senha"])
        return super().update(instance, validated_data)

