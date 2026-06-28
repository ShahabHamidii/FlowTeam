from django.db import models


class Project(models.Model):
    title = models.CharField(max_length=25, blank=True, null=True)
    description = models.CharField(max_length=50)
    address = models.CharField(max_length=120)
    image = models.ImageField(upload_to="project/", blank=True, null=True)

    def __str__(self):
        return self.title


class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.subject}"


class Skill(models.Model):
    name = models.CharField(max_length =100)
    level = models.IntegerField(help_text="مثلاً از ۱ تا ۱۰۰")

    def __str__(self):
        return self.name

class Certificate(models.Model):
    title = models.CharField(max_length=200)
    issuer = models.CharField(max_length=200)
    date_received = models.DateField()
    file = models.FileField(upload_to='certificates/', blank=True, null=True)

    def __str__(self):
        return self.title


class Teaches(models.Model):
    title = models.CharField(max_length=200)
    teacher = models.CharField(max_length=200)
    date_start = models.DateField()
    date_end = models.DateField()
    price = models.DecimalField(decimal_places=2, max_digits=10)

    def __str__(self):
        return self.title


