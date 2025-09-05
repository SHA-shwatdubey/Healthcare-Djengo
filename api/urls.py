from django.urls import path
from .views import PatientListCreate, PatientDetail, DoctorListCreate, DoctorDetail

urlpatterns = [
	path("", PatientListCreate.as_view(), name="patient_list_create"),
	path("<int:pk>/", PatientDetail.as_view(), name="patient_detail"),
	path("doctors/", DoctorListCreate.as_view(), name="doctor_list_create"),
	path("doctors/<int:pk>/", DoctorDetail.as_view(), name="doctor_detail"),
]
