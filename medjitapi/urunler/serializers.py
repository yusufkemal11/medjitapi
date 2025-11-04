from rest_framework import serializers
from .models import Urun


class UrunSerializer(serializers.ModelSerializer):
    class Meta:
        model = Urun
        fields = ['id', 'ad', 'miktar', 'fiyat', 'tedarikci', 'olusturma_tarihi', 'guncelleme_tarihi']
        read_only_fields = ['id', 'olusturma_tarihi', 'guncelleme_tarihi']
