from django.db import models

# Create your models here.
CHOICES_IN_EXPENSES=[('seeds','Seeds'),
                     ('irrigation','Irrigation'),
                     ('Labour','Labour'),
                     ('Electricity','Electricity'),
                     ('pesticides','Pesticides'),
                     ('others','Others')]
class CreateModel(models.Model):
    title=models.CharField(max_length=150)
    amount=models.IntegerField()
    category=models.CharField(choices=CHOICES_IN_EXPENSES,default="Labour")
    upload_file=models.FileField(upload_to='userdata',default="")
    date=models.DateField()
    description=models.TextField(blank=True)