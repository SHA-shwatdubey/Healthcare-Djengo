from rest_framework import generics, permissions
from .models import Mapping
from .serializers import MappingSerializer

class MappingListCreate(generics.ListCreateAPIView):
	queryset = Mapping.objects.all()
	serializer_class = MappingSerializer
	permission_classes = [permissions.IsAuthenticated]

class MappingDetail(generics.RetrieveDestroyAPIView):
	queryset = Mapping.objects.all()
	serializer_class = MappingSerializer
	permission_classes = [permissions.IsAuthenticated]
