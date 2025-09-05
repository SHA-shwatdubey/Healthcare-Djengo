from django.urls import path
from .views import MappingListCreate, MappingDetail

urlpatterns = [
	path("", MappingListCreate.as_view(), name="mapping_list_create"),
	path("<int:pk>/", MappingDetail.as_view(), name="mapping_detail"),
]
