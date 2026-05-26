from rest_framework import serializers
from .models import User

class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User
        fields = ['id', 'nome', 'email', 'password', 'tipo_usuario', 'telefone', 'foto_perfil']
        read_only_fields = ['id']

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)