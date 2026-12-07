

import re

from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password

from rest_framework import serializers

from rest_framework_simplejwt.serializers import TokenObtainPairSerializer


Usuario = get_user_model()


class RegistroSerializer(serializers.ModelSerializer):

    password = serializers.CharField(
        write_only=True,
        validators=[validate_password]
    )

    username = serializers.CharField(read_only=True)

    class Meta:
        model = Usuario
        fields = [
            'id',
            'username',
            'email',
            'password',
            'first_name',
            'last_name'
        ]
        read_only_fields = ['id', 'username']

    def create(self, validated_data):

        # Generar el nombre de usuario a partir del correo
        correo = validated_data['email']
        nombre_base = correo.split('@')[0].lower()

        # Reemplazar caracteres no permitidos
        nombre_base = re.sub(r'[^\w.@+-]', '_', nombre_base)

        if not nombre_base:
            nombre_base = 'usuario'

        # Evitar nombres de usuario repetidos
        username = nombre_base
        contador = 1

        while Usuario.objects.filter(username=username).exists():
            username = f'{nombre_base}{contador}'
            contador += 1

        usuario = Usuario.objects.create_user(
            username=username,
            email=validated_data['email'],
            password=validated_data['password'],
            first_name=validated_data.get('first_name', ''),
            last_name=validated_data.get('last_name', ''),
            rol=Usuario.Rol.USUARIO
        )

        return usuario


class LoginSerializer(TokenObtainPairSerializer):

    username = serializers.CharField(required=False)
    email = serializers.EmailField()

    def validate(self, attrs):

        correo = attrs.pop('email')

        try:
            usuario = Usuario.objects.get(email__iexact=correo)
        except Usuario.DoesNotExist:
            raise serializers.ValidationError(
                'Correo electrónico o contraseña incorrectos.'
            )

        attrs['username'] = usuario.username

        return super().validate(attrs)


class PerfilSerializer(serializers.ModelSerializer):

    class Meta:
        model = Usuario
        fields = [
            'id',
            'username',
            'email',
            'first_name',
            'last_name',
            'rol'
        ]
        read_only_fields = [
            'id',
            'username',
            'rol'
        ]


class AdminUsuarioSerializer(serializers.ModelSerializer):

    class Meta:
        model = Usuario
        fields = [
            'id',
            'username',
            'email',
            'first_name',
            'last_name',
            'rol',
            'is_active'
        ]
