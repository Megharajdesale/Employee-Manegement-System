from django.db import models

# Create your models here.
class UserINfo(models.Model):
    emp_id = models.IntegerField(primary_key=True)   
    emp_name = models.CharField(max_length=100)
    emp_email = models.EmailField(unique=True)
    emp_salary = models.BigIntegerField()
    city = models.CharField(max_length=100)
    createdate = models.DateTimeField(auto_now_add=True)
    update_at = models. DateTimeField(auto_now=True)

    class Meta:
        db_table = "employee_info_db"
 
 
        
