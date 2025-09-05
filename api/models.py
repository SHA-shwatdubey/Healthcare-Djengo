from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Patient(models.Model):
	name = models.CharField(max_length=100)
	age = models.IntegerField()
	disease = models.CharField(max_length=200)
	created_by = models.ForeignKey(User, on_delete=models.CASCADE)

	def __str__(self):
		return self.name

class Doctor(models.Model):
	name = models.CharField(max_length=100)
	specialization = models.CharField(max_length=100)

	def __str__(self):
		return self.name
