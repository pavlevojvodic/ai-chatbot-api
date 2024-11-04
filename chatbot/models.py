from django.db import models

class Prompt(models.Model):
    prompt_id = models.IntegerField(blank=True, null=True)
    prompt = models.TextField(blank=True, null=True)
    def __str__(self): return f"Prompt {self.prompt_id}"

class UserSession(models.Model):
    test_id = models.CharField(max_length=60)
    full_name = models.CharField(max_length=60)
    email = models.CharField(max_length=40, blank=True, null=True)
    city = models.TextField(max_length=20, blank=True, null=True)
    test_result = models.JSONField(blank=True, null=True)
    promo_code = models.CharField(max_length=20)
    paid = models.BooleanField(blank=True, null=True)
    def __str__(self): return f"{self.test_id} - {self.full_name}"
