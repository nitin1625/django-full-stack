from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Note


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model=User  # model we want to serialize
        fields=['id','username','password']  # data required to create new user object
        extra_kwargs ={"password" : {"write_only":True}} # a new password is accepted but existing password is not open to read 

    def create(self,validated_data):
        user=User.objects.create_user(**validated_data)
        return user
    

class NoteSerializer(serializers.ModelSerializer):
    class Meta:
        model=Note
        fields=['id','title','content','created_at','author']
        extra_kwargs ={"author" : {"read_only":True}}  # only able to read author not update

    