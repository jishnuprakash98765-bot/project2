from django.db import models

# Create your models here.
class Items(models.Model):
    id=models.AutoField(primary_key=True)
    name=models.CharField(max_length=50)
    brand=models.CharField(max_length=50)
    price=models.IntegerField()
    descriptions=models.CharField(max_length=500)
    image=models.ImageField(upload_to='catalog/',null=True,blank=True)
    stock=models.IntegerField(default=1)

    class Meta :
        db_table='collection'

class Registeration(models.Model):
    userid=models.AutoField(primary_key=True)
    username=models.CharField(max_length=100)
    password=models.CharField(max_length=100)
    email=models.CharField(max_length=100)


    class Meta :
        db_table='register'

