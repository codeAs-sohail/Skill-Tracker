from django.shortcuts import render,get_object_or_404
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from .serializers import Registerserializer,Userserializer,Skillserializer,Goalserializer,Practiceserializer
from decimal import Decimal
from .models import Register,User,Goal,Skill,Practicelog
from rest_framework import generics
from django.http import Http404
from rest_framework.exceptions import ValidationError

#-----AUTH-------#
class Registerview(APIView):
    
    def post(self,request):
        user=Registerserializer(data=request.data)
        if user.is_valid():
            age=request.data.get('Age')
            
            #checking if age is none 
            if age is None:
                return Response({"message":"Age is None"})
            
            Age=Decimal(str(age))         
            if Age<5:
                return Response('Too Young', status=status.HTTP_400_BAD_REQUEST)
            user.save()
            return Response(user.data,status=status.HTTP_201_CREATED)
        else:
            return Response(user.errors,status=status.HTTP_400_BAD_REQUEST)
        
        

class Loginview(APIView):
    
    def post(self,request):
        email=request.data.get('Email')
        password=request.data.get('Password')
        user=Register.objects.filter(Email=email,Password=password).first()
        
        if not user:
            return Response("Invalid Details !",status=status.HTTP_400_BAD_REQUEST)
        
        request.session['user_id']=user.id
        return Response({"message":"Loggedin Sucessfully"})
        
class Logoutview(APIView):
    
    
    def post(self,request):
       request.session.flush()
       return Response({"message":"Logout Sucessfully"})
   
"""

## SKILL

```text
POST   /api/skills/
GET    /api/skills/
PUT    /api/skills/<id>/
DELETE /api/skills/<id>/
```

---

## PRACTICE LOG

```text
POST /api/logs/
GET  /api/logs/
```

---

## GOAL

```text
POST /api/goals/
GET  /api/goals/
PUT  /api/goals/<id>/   # mark completed
```

"""
    
class Usercreate(APIView):
    #creating user for first time 
    def post(self,request):
        user=Userserializer(data=request.data)
        if user.is_valid():
            user.save()
            return Response(user.data,status=status.HTTP_201_CREATED)    
    
#---------------------------------SKILLS---------------------------------------------------------------------------------------------------------#
   
class Createskill(generics.CreateAPIView):
    #can create  skill
    queryset=Skill.objects.all()
    serializer_class=Skillserializer
    
    #duplicate check
    def perform_create(self, serializer):
        user=self.request.session.get('user_id')
        user_skill=serializer.validated_data['skill_name']
        if not user:
            raise ValidationError({"message":"no user id in session"})
        
        #fetching user from register to pass while saving 
        try:
            register_user=Register.objects.get(id=user)
        except Exception:
            raise ValidationError({"message":"register id not found"})
            
        if Skill.objects.filter(user_id=user,skill_name=user_skill).exists():
            raise ValidationError({"message":"Duplicate Skill !"})
        serializer.save(user=register_user)
    
    
#PK based operations
class Userskills(APIView):
    
    def get_object(self,pk):
        try:
            return get_object_or_404(Skill, user_id=pk)
        except Exception:
            raise Http404
        
    def get(self,request,pk):
        user_id=self.request.session.get('user_id')
        if not pk==user_id:
            return Response({'message':"incorrect id passed"},status=status.HTTP_400_BAD_REQUEST)
        skill_id=request.data.get('id')
        user=Skill.objects.filter(user_id=pk,id=skill_id)
        serialized=Skillserializer(user,many=True)
        return Response(serialized.data,status=status.HTTP_202_ACCEPTED)
    
    def put(self,request,pk):
        skill_id=request.data.get('id')
        old_data=Skill.objects.get(id=skill_id)
      
        serialized=Skillserializer(old_data,data=request.data)
        if serialized.is_valid():
            serialized.save()
            return Response(serialized.data,status=status.HTTP_202_ACCEPTED)
        return Response(serialized.errors,status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self,request,pk):
    
        user_id=request.session.get('user_id')
        if not user_id:
            raise ValidationError({"message":"login required"})
        if int(pk)!=user_id:
            return Response({"message":"invalid user id"})
        skill_id=request.data.get('id')
        
        if not skill_id:
            raise ValidationError({"message":"skill_id not found"})
        skill=get_object_or_404(Skill,user_id=pk,id=skill_id)
        
        skill.delete()
        return Response({"message":"Deleted sucesfuly !"},status=status.HTTP_202_ACCEPTED)

   
#-----------------------------G--O--A--L--------------------------------------------------------------------------------------------#   
   
class createGoal(generics.ListCreateAPIView):
    queryset=Goal.objects.all()
    serializer_class=Goalserializer
    lookup_field='id'
   
#PK based Operations    
class Goalalls(APIView):
    def get(self,request,pk):        
        goal_id=request.data.get('user_id')
        # if not goal_id:
        #     return Response({"message":" Goal id not found"})
        # user_goal=get_object_or_404(Goal,id=goal_id,user_id=pk)
        user_goal=Goal.objects.filter(user_id=pk)
        serialized=Goalserializer(user_goal,many=True)
        return Response(serialized.data,status=status.HTTP_202_ACCEPTED)
    
    def put(self,request,pk):
        try:
            user_id=self.request.session.get('user_id')
            goal_id=request.data.get('id')
            old_data=Goal.objects.filter(id=goal_id,user_id=user_id)
            serialized=Goalserializer(old_data,data=request.data)
        except Exception as err:
            return Response({"message":str(err)},status=status.HTTP_400_BAD_REQUEST)
        if serialized.is_valid():
            serialized.save()
            return Response(serialized.data,status=status.HTTP_200_OK)
        return Response(serialized.errors,status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self,request,pk):
        
        goal_id=request.data.get('id')
        user_Goal=Goal.objects.filter(user_id=pk, id=goal_id)
        user_Goal.delete()
        return Response({"message":"Goal Deleted Sucessfully"},status=status.HTTP_200_OK)
        
    
#------------------PRACTICE----LOG-----------------------------------------------------------------------------------------    
        
class createPracticelog(generics.ListCreateAPIView):
    queryset=Practicelog.objects.all()
    serializer_class=Practiceserializer
    
#Pk based Operations 

class Practicelog_user(APIView):
    def get(self,request,pk):
        try:
            prac_id=request.data.get('id')
            data=get_object_or_404(Practicelog,user_id=pk, id=prac_id)
            
            serialized=Practiceserializer(data)
            return Response(serialized.data, status=status.HTTP_200_OK)
        except Exception as err:
            return Response({"message":str(err)}, status=status.HTTP_400_BAD_REQUEST)
    
     
     
    def put(self,request,pk):
        log_id=request.data.get('id')
        if not log_id:
            return Response({"message":"log id not found"},status=status.HTTP_400_BAD_REQUEST)
        
        old_data=get_object_or_404(Practicelog,user_id=pk,id=log_id)
        serialized=Practiceserializer(old_data,data=request.data)
        if serialized.is_valid():
            serialized.save()
            return Response(serialized.data,status=status.HTTP_200_OK)
        return Response(serialized.errors,status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self,request,pk):
        log_id=request.data.get('id')
        if not log_id:
            return Response({"message":"log id not found"},status=status.HTTP_400_BAD_REQUEST)
        
        log=Practicelog.objects.filter(user_id=pk,id=log_id)
        log.delete()
        return Response({"message":"Deleted Sucessfully"},status=status.HTTP_200_OK)    
        
    
    
    
    
        