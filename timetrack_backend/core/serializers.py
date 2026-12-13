from rest_framework import serializers
from .models import Erabiltzailea, Fitxaketa, Txostena
from django.contrib.auth.hashers import make_password

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = Erabiltzailea
        fields = ['id', 'izena', 'abizena', 'emaila', 'rola']

class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = Erabiltzailea
        fields = ['izena', 'abizena', 'emaila', 'password', 'rola']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        validated_data['password'] = make_password(validated_data['password'])
        return Erabiltzailea.objects.create(**validated_data)


class FitxaketaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Fitxaketa
        fields = ['id', 'erabiltzailea', 'mota', 'kokapena_lat', 'kokapena_lon', 'noiz']
        read_only_fields = ['erabiltzailea']

    def validate_kokapena_lat(self, value):
        if not -90 <= value <= 90:
            raise serializers.ValidationError("La latitud debe estar entre -90 y 90 grados.")
        return value

    def validate_kokapena_lon(self, value):
        if not -180 <= value <= 180:
            raise serializers.ValidationError("La longitud debe estar entre -180 y 180 grados.")
        return value

class TxostenaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Txostena
        fields = '__all__'