from django.db import models
from django.contrib.auth.models import User

class Resume(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True, null=True)
    summary = models.TextField(blank=True, null=True)

    education = models.TextField()
    experience = models.TextField()
    skills = models.TextField()

    template_choice = models.CharField(
        max_length=20,
        choices=[(f"template{i}", f"Template {i}") for i in range(1, 11)],
        default="template1"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} ({self.user.username})"
