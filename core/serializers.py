from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Client, Project

class UserSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username"]

# Project Serializer for listing
class ProjectSerializer(serializers.ModelSerializer):
    client = serializers.CharField(source="client.client_name", read_only=True)
    users = UserSimpleSerializer(many=True, read_only=True)
    created_by = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Project
        fields = ["id", "project_name", "client", "users", "created_at", "created_by"]

# Create Project with single user input
class ProjectCreateSerializer(serializers.ModelSerializer):
    user = serializers.PrimaryKeyRelatedField(queryset=User.objects.all(), write_only=True)
    users = UserSimpleSerializer(many=True, read_only=True)
    client = serializers.CharField(source="client.client_name", read_only=True)
    created_by = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Project
        fields = ["id", "project_name", "client", "users", "created_at", "created_by", "user"]
        extra_kwargs = {"user": {"write_only": True}}

    def create(self, validated_data):
        user = validated_data.pop("user")
        request = self.context["request"]
        client_id = self.context["view"].kwargs["client_id"]

        project = Project.objects.create(
            client_id=client_id,
            created_by=request.user,
            **validated_data
        )
        project.users.add(user)
        return project
    

class ProjectNestedSerializer(serializers.ModelSerializer):
    name = serializers.CharField(source='project_name')  # rename project_name to name

    class Meta:
        model = Project
        fields = ['id', 'name']


# Client serializers
class ClientListSerializer(serializers.ModelSerializer):
    created_by = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Client
        fields = ["id", "client_name", "created_at", "created_by"]

class ClientDetailSerializer(serializers.ModelSerializer):
    created_by = serializers.StringRelatedField(read_only=True)
    projects = ProjectNestedSerializer(many=True, read_only=True)

    class Meta:
        model = Client
        fields = ["id", "client_name", "projects", "created_at", "created_by", "updated_at"]

class ClientCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Client
        fields = ["id", "client_name"]

    def create(self, validated_data):
        user = self.context["request"].user
        return Client.objects.create(created_by=user, **validated_data)
