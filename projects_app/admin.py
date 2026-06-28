from django.contrib import admin
from .models import Project, Contact, Skill, Certificate, Teaches

admin.site.register(Project)
admin.site.register(Contact)
admin.site.register(Skill)
admin.site.register(Certificate)
admin.site.register(Teaches)