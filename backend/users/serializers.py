from rest_framework import serializers
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
import random
import string

User = get_user_model()

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "email", "username", "first_name", "last_name", "full_name", "is_active", "last_login"]

class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, validators=[validate_password])
    password_confirm = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ["email", "password", "password_confirm", "full_name"]

    def validate(self, attrs):
        if attrs['password'] != attrs['password_confirm']:
            raise serializers.ValidationError("Les mots de passe ne correspondent pas.")
        return attrs

    def generate_unique_username(self, full_name):
        # Nettoyer le full_name : enlever espaces, caractères spéciaux, mettre en minuscule
        base_username = ''.join(c.lower() for c in full_name if c.isalnum())
        
        # Si le nom est vide après nettoyage, utiliser 'user' par défaut
        if not base_username:
            base_username = 'user'
        
        # Générer un username unique
        username = base_username
        counter = 0
        
        while User.objects.filter(username=username).exists():
            # Générer 4 chiffres aléatoires
            random_digits = ''.join(random.choices(string.digits, k=4))
            username = f"{base_username}{random_digits}"
            counter += 1
            
            # Sécurité : éviter une boucle infinie
            if counter > 100:
                # Ajouter timestamp si trop de tentatives
                import time
                timestamp = str(int(time.time()))[-6:]
                username = f"{base_username}{timestamp}"
                break
        
        return username

    def create(self, validated_data):
        validated_data.pop('password_confirm')
        
        # Générer un username unique basé sur full_name
        full_name = validated_data.get('full_name', '')
        username = self.generate_unique_username(full_name)
        validated_data['username'] = username
        
        user = User.objects.create_user(**validated_data)
        return user
