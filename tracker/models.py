from django.db import models
from django.conf import settings

# Create your models here.
class Application(models.Model):#creates a model named Application. Inheriting from models.Model is what makes Django treat it as a database table.
        class Status(models.TextChoices):
            APPLIED ='applied','Applied'#Here we have two values applied and Applied. The applied is what gest stored in the database while the Applied is what user sees in the  User interface form.
            INTERVIEW ='interview','Interview'
            OFFER ='offer','Offer'
            REJECTED ='rejected','Rejected'
    
    
    
        owner = models. ForeignKey(
              settings.AUTH_USER_MODEL,
              on_delete=models.CASCADE, #This means that if a user user is deleted, their applications get deleted too.
              related_name='applications',
        )
        company = models.CharField(max_length=100)#creates a column named company, CharField means short text
        role = models.CharField(max_length=100)#creates a column named role(job title)
        status = models. CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.APPLIED
        )
        date_applied =models.DateField()
        job_link = models.URLField(blank=True)
        notes = models.TextField(blank=True)# blank=True means the field is optional in forms.


        class Meta:
              ordering = ['-date_applied'] # class meta holds settings about the model itself, not the column. ordering sorts the applications based on the date applied. the  minus sign means that the order starts with the newest.

        
        def __str__(self):
              #controls how an application is displayed as text. Without it, the admin shows "Application object (1)"
              # self means this particular object/ for our case it refers to one job application
              return f'{self.role}, {self.company}'




