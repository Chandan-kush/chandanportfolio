from django.db import models

# Create your models here.
class About(models.Model):
    name=models.CharField(max_length=45,verbose_name="Enter your name")
    age=models.IntegerField(verbose_name="Enter your age")
    dob=models.DateField(verbose_name="Enter date of brith")
    mobile = models.CharField(max_length=10, verbose_name='enter your mobile number')
    email=models.EmailField(max_length=50,verbose_name='enter your email')
    city=models.CharField(max_length=20,verbose_name='enter city name')
    degree=models.CharField(max_length=30,verbose_name="enter your degree")
    profile=models.TextField(verbose_name="enter your profile")
    pimg2 = models.ImageField(verbose_name="Enter your second image", null=True, blank=True,upload_to='about/',default='about/default.jpg',)
    website3 = models.CharField(max_length=50, verbose_name="Enter your second website", null=True, blank=True)
    pimg3 = models.ImageField(verbose_name="Enter your second image", null=True, blank=True,upload_to='about/',default='about/default.jpg',)
    dev = models.CharField(max_length=100, default="Developer") 
    aboutdsc=models.TextField(verbose_name='enter your desciption',default='full')
    skilldesc=models.TextField(max_length=300,verbose_name="enter you descripseion",default='ddff')
    mapurl = models.URLField(max_length=400, blank=True, null=True)
    reseumdsc1=models.TextField(verbose_name='enter your resumne description',default='dfkfkdjkf')
    reseumdsc2=models.TextField(verbose_name='enter your resume second description',default='dfdkjfkd')
    class Meta:
        db_table='about'

class Skills(models.Model):
    tech=models.CharField(max_length=40,verbose_name='enter your skills;')
    rate=models.IntegerField(verbose_name="enter your rate of skills in persantage")
    

    class Meta:
        db_table='skills'

class Eduction(models.Model):
    degree=models.CharField(max_length=30, verbose_name='enter your degree ')
    year=models.CharField(max_length=20,verbose_name="enter years")
    clgname=models.CharField(max_length=50,verbose_name='enter your clg name')
    desc=models.TextField(max_length=300,verbose_name='enter your decs')

    class Meta:
        db_table='eduction'
class Experince(models.Model):
     profile=models.CharField(max_length=300, verbose_name='enter your profile ')
     year=models.CharField(max_length=50,verbose_name="enter years")
     company=models.CharField(max_length=30,verbose_name='enter your company name')
     desc1=models.TextField(max_length=300,verbose_name='enter your decs',default='dfdfd')
     desc2=models.TextField(max_length=300,verbose_name='enter your decs',default='dfdfd')
     desc3=models.TextField(max_length=300,verbose_name='enter your decs',default='dfdfd')
     postion=models.CharField(max_length=40,verbose_name='enter your postion',default='dfdfd')
     city=models.CharField(max_length=150,verbose_name='enter your city',default='dfdfd')
     class Meta:
         db_table='experince'
class Contect(models.Model):
    name=models.CharField(max_length=40,verbose_name='enter your name')
    email=models.EmailField(max_length=40,verbose_name='enter your email')
    subject=models.CharField(max_length=90,verbose_name='enter your subject')
    message=models.TextField(verbose_name='enter your message')
    
    class Meta:
        db_table='formk'