from django.db import models

# Create your models here.
class Student(models.Model):
    LEVEL =[
        {'level-1', 'LEVEL-1'},
        {'level-2', 'LEVEL-2'},
        {'level-3', 'LEVEL-3'},
        {'level-4', 'LEVEL-4'},
        {'level-5', 'LEVEL-5'},

    ]
    name = models.CharField(max_length=255)
    email = models.EmailField(max_length=255)
    # type = models.CharField(max_length=255, default='student', choices=type)
    phone = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    level = models.CharField(max_length=255, default='level-1', choices=LEVEL)
    description = models.TextField(null=True, blank=True)

def __str__(self):
    return self.name


