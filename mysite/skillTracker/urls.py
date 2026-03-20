from django.urls import path,include
from . import views

urlpatterns = [
    #---------------------AUTH----------------------#
    path('register/',views.Registerview.as_view(),name="Register"),
    path('login/',views.Loginview.as_view(),name='logoin'),
    path('logout/',views.Logoutview.as_view(),name='logout'),
    #SKILLS
    path('usercreate/',views.Usercreate.as_view(), name='usercreate'),
    path('createskill/', views.Createskill.as_view(),name='skills'),
    path('skills/<int:pk>/',views.Userskills.as_view(), name="skills"),
    #GOAL
    path('creategoal/<int:pk>/',views.createGoal.as_view(),name="creategoal"),
    path('goal/<int:pk>/',views.Goalalls.as_view(), name="goalalls"),
    #Practice log
    path('createlog/',views.createPracticelog.as_view(),name="createlog"),
    path('practicelog/<int:pk>/',views.Practicelog_user.as_view(),name="practicelog"),
    
    
]

