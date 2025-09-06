from rest_framework import generics, viewsets, permissions
from .models import Client, Project
from .serializers import (
    ClientListSerializer, ClientDetailSerializer, ClientCreateSerializer,
    ProjectSerializer, ProjectCreateSerializer
)

class ClientViewSet(viewsets.ModelViewSet):
    queryset = Client.objects.all()
    permission_classes = [permissions.IsAuthenticated]

    def get_serializer_class(self):
        if self.action == "list":
            return ClientListSerializer
        elif self.action == "retrieve":
            return ClientDetailSerializer
        elif self.action == "create":
            return ClientCreateSerializer
        return ClientCreateSerializer 

class ProjectCreateView(generics.CreateAPIView):
    serializer_class = ProjectCreateSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_serializer_context(self):
        context = super().get_serializer_context()
        context["client_id"] = self.kwargs["client_id"]
        return context

class UserProjectsView(generics.ListAPIView):
    serializer_class = ProjectSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Project.objects.filter(users=self.request.user)
