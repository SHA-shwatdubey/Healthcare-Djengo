from rest_framework import generics, permissions
from .models import Patient, Doctor
from .serializers import PatientSerializer, DoctorSerializer

# Patient APIs
class PatientListCreate(generics.ListCreateAPIView):
	serializer_class = PatientSerializer
	permission_classes = [permissions.IsAuthenticated]

	def get_queryset(self):
		return Patient.objects.filter(created_by=self.request.user)

	def perform_create(self, serializer):
		serializer.save(created_by=self.request.user)

class PatientDetail(generics.RetrieveUpdateDestroyAPIView):
	serializer_class = PatientSerializer
	permission_classes = [permissions.IsAuthenticated]

	def get_queryset(self):
		return Patient.objects.filter(created_by=self.request.user)

# Doctor APIs
class DoctorListCreate(generics.ListCreateAPIView):
	queryset = Doctor.objects.all()
	serializer_class = DoctorSerializer
	permission_classes = [permissions.IsAuthenticated]

class DoctorDetail(generics.RetrieveUpdateDestroyAPIView):
	queryset = Doctor.objects.all()
	serializer_class = DoctorSerializer
	permission_classes = [permissions.IsAuthenticated]
