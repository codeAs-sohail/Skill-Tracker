from django.db import models


class Register(models.Model):
    Name=models.CharField(max_length=100)
    Age=models.CharField(max_length=3)
    Country=models.CharField(max_length=100)
    Email=models.EmailField(max_length=50,unique=True)
    Password=models.CharField(unique=True)
    
    def __str__(self):
        return self.Name
    
class User(models.Model):
    Name=models.CharField(max_length=75)     
    Email=models.EmailField(unique=True)
    Password=models.CharField(unique=True)     
    created_at=models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.Name
    
     
class Skill(models.Model):
    Level_choices=[
        ("beginner",'BEGINNER'),
        ('intermediate','INTERMEDIATE'),
        ('advanced','ADVANCED'),
    ]
    
    user=models.ForeignKey(Register,on_delete=models.CASCADE)
    skill_name=models.CharField(max_length=50)
    level=models.CharField(max_length=50, choices=Level_choices)
    created_at=models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ["user", "skill_name"]
    def __str__(self):
        return self.skill_name
    
class Practicelog(models.Model):
    user=models.ForeignKey(Register,on_delete=models.CASCADE)
    skill=models.ForeignKey(Skill,on_delete=models.CASCADE)
    time_spent=models.CharField()
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.user

class Goal(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    skill=models.ForeignKey(Skill,on_delete=models.CASCADE)
    target=models.CharField()
    deadline=models.DateField()
    status=models.CharField()
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.Name