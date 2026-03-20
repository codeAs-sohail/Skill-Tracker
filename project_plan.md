# STUDENT SKILL TRACKER — FINAL TEXT PLAN (NO CONFUSION)

---

# 1. PROJECT GOAL

> User apni skills track karega, daily practice log karega, aur goals set karega

---

# 2. MODELS (EXACT FIELDS)

---

## 1. USER MODEL

'''python
id (auto)
name = CharField
email = EmailField (unique)
password = CharField



## 2. SKILL MODEL

```python
id (auto)

user = ForeignKey(User, on_delete=CASCADE)

skill_name = CharField
level = CharField  (Beginner / Intermediate / Advanced)

created_at = DateTimeField (auto)
```

---

## 3. PRACTICE LOG MODEL

```python
id (auto)

user = ForeignKey(User, on_delete=CASCADE)
skill = ForeignKey(Skill, on_delete=CASCADE)

title = CharField
time_spent = IntegerField   # minutes

created_at = DateTimeField (auto)
```

---

## 4. GOAL MODEL

```python
id (auto)

user = ForeignKey(User, on_delete=CASCADE)
skill = ForeignKey(Skill, on_delete=CASCADE)

target = CharField
deadline = DateField

status = CharField   # pending / completed

created_at = DateTimeField (auto)
```

---

# 3. RELATIONSHIP (CLEAR)

```text
User → Skill → PracticeLog
               → Goal
```

Meaning:

* 1 user → many skills
* 1 skill → many logs
* 1 skill → many goals

---

# 4. USER INPUT (WHAT FRONTEND SENDS)

---

## Register

```json
{
  "name": "Sohail",
  "email": "abc@gmail.com",
  "password": "123"
}
```

---

## Skill

```json
{
  "skill_name": "Python",
  "level": "Beginner"
}
```

---

## Practice Log

```json
{
  "skill": 1,
  "title": "Solved 5 problems",
  "time_spent": 60
}
```

---

## Goal

```json
{
  "skill": 1,
  "target": "Complete basics",
  "deadline": "2026-04-10"
}
```

---

# 5. IMPORTANT LOGIC (CORE)

---

## USER ATTACH (ALWAYS)

```python
user_id = request.session.get('user_id')
serializer.save(user_id=user_id)
```

---

## FILTER DATA

```python
Skill.objects.filter(user_id=user_id)
PracticeLog.objects.filter(user_id=user_id)
Goal.objects.filter(user_id=user_id)
```

---

# 6. API ENDPOINTS

---

## AUTH

```text
POST /api/register/
POST /api/login/
POST /api/logout/
```

---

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

---

# 7. RULES (VERY IMPORTANT)

---

```text
User sirf apna data dekhega
Skill user ke bina exist nahi karega
Log bina skill ke nahi banega
Goal bina skill ke nahi banega
time_spent > 0 hona chahiye
```

---

# 8. DELETE BEHAVIOR

---

```text
User delete → sab delete
Skill delete → logs + goals delete
```

---

# 9. PROJECT BUILD ORDER

---

## STEP 1

Models bana

---

## STEP 2

Migrate

---

## STEP 3

Serializers

---

## STEP 4

Register/Login

---

## STEP 5

Skill CRUD

---

## STEP 6

Practice Log

---

## STEP 7

Goal

---

## STEP 8

Middleware

---

# 10. FINAL SYSTEM FLOW

---

```text
User login
↓
Session store (user_id)
↓
API call
↓
user_id use
↓
data filter
↓
response
```

---

# FINAL LINE

> Har record me user_id attach karo → wahi pura system control karega
