from rest_framework import serializers
from .models import Talaba, Aloqa, Teg

class TalabaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Talaba
        fields = '__all__'


class TegSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teg
        fields = '__all__'


class AloqaSerializer(serializers.ModelSerializer):
    teglar = TegSerializer(many=True, read_only=True)  # Teglar ko'rsatiladi
    teglar_ids = serializers.PrimaryKeyRelatedField(
        queryset=Teg.objects.all(), many=True, write_only=True, source='teglar'
    )

    class Meta:
        model = Aloqa
        fields = ['id', 'talaba', 'ism', 'telefon', 'email', 'username', 'manzil', 'pasport_seriyasi', 'external_id', 'teglar', 'teglar_ids']
