from django.db import models

# Create your models here.
class PersonalTraining(models.Model):
    member = models.ForeignKey(
        'members.Member',
        on_delete=models.CASCADE
    )
    trainer = models.ForeignKey(
        'trainers.Trainer',
        on_delete=models.CASCADE
    )
    session_date = models.DateField()
    session_time = models.TimeField()
    duration = models.PositiveIntegerField(default=60)
    goals = models.TextField(blank=True)
    status = models.CharField(max_length=20, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.member.name} - {self.trainer.name}"