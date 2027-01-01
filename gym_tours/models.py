from django.db import models

# Create your models here.
class GymTour(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    preferred_date = models.DateField()
    message = models.TextField(blank=True)
    status = models.CharField(
        max_length=20,
        default='Pending'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name