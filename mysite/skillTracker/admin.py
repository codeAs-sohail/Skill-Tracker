from django.contrib import admin
from .models import Register,User,Goal,Practicelog,Skill


@admin.register(Skill)
class Goaladmin(admin.ModelAdmin):
    list_display=('user','skill_name','level')
    list_filter=('user','skill_name')
    
@admin.register(Register)
class Registeradmin(admin.ModelAdmin):
    list_display=("Name","Age","Country","Email")
    list_filter=("Name","Country")
    
    
@admin.register(User)
class Useradmin(admin.ModelAdmin):
    list_display=('Name','Email','created_at')
    list_filter=('Name','Email')
    
@admin.register(Goal)
class Practicelogadmin(admin.ModelAdmin):
    list_display=('user','skill','created_at')
    list_filter=('user','skill')    
    
    
    
    