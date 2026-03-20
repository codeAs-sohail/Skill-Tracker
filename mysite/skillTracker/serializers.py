from .models import Register,User,Skill,Goal,Practicelog
from rest_framework import serializers

class Registerserializer(serializers.ModelSerializer):
    class Meta:
        model=Register
        fields='__all__'
        
        
class Userserializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields='__all__'
        
class Skillserializer(serializers.ModelSerializer):
    class Meta:
        model=Skill
        fields='__all__'
class Goalserializer(serializers.ModelSerializer):
    class Meta:
        model=Goal
        fields='__all__'
class Practiceserializer(serializers.ModelSerializer):
    class Meta:
        model=Practicelog
        fields='__all__'

        
         