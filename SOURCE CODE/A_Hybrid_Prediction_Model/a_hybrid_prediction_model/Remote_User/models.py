from django.db import models

# Create your models here.
from django.db.models import CASCADE


class ClientRegister_Model(models.Model):

    username = models.CharField(max_length=30)
    email = models.EmailField(max_length=30)
    password = models.CharField(max_length=10)
    phoneno = models.CharField(max_length=10)
    country = models.CharField(max_length=30)
    state = models.CharField(max_length=30)
    city = models.CharField(max_length=30)
    gender= models.CharField(max_length=30)
    address= models.CharField(max_length=30)


class detect_geospatial_analysis_for_disaster(models.Model):

    Fid= models.CharField(max_length=3000)
    EDate= models.CharField(max_length=300)
    ETime= models.CharField(max_length=300)
    Latitude= models.CharField(max_length=300)
    Longitude= models.CharField(max_length=300)
    Type= models.CharField(max_length=300)
    Depth= models.CharField(max_length=300)
    Depth_Error= models.CharField(max_length=300)
    Depth_Seismic_Stations= models.CharField(max_length=300)
    Magnitude= models.CharField(max_length=300)
    Magnitude_Type= models.CharField(max_length=300)
    Azimuthal_Gap= models.CharField(max_length=300)
    Root_Mean_Square= models.CharField(max_length=300)
    EID= models.CharField(max_length=300)
    Source= models.CharField(max_length=300)
    Location_Source= models.CharField(max_length=300)
    Magnitude_Source= models.CharField(max_length=300)
    Prediction= models.CharField(max_length=3000)



class detection_accuracy(models.Model):

    names = models.CharField(max_length=300)
    ratio = models.CharField(max_length=300)

class detection_ratio(models.Model):

    names = models.CharField(max_length=300)
    ratio = models.CharField(max_length=300)



