from django.db import models

# Create your models here.

# create a model with fields and name

class set_task(models.Model):

  name = models.CharField(max_length=20)
  is_complete = models.BooleanField(default=False)

  # admin panel showing name
  def __str__(self):
    return self.name
