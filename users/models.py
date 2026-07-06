from django.db import models

# Create your models here.
class UserRegistrationModel(models.Model):
    name = models.CharField(max_length=100)
    loginid = models.CharField(unique=True, max_length=100)
    password = models.CharField(max_length=100)
    mobile = models.CharField(unique=True, max_length=100)
    email = models.CharField(unique=True, max_length=100)
    locality = models.CharField(max_length=100)
    address = models.CharField(max_length=1000)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    status = models.CharField(max_length=100)

    def __str__(self):
        return self.loginid

    class Meta:
        db_table = 'UserRegistrations'
class UserImagePredictinModel(models.Model):
    username = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    loginid = models.CharField(max_length=100)
    filename = models.CharField(max_length=100)
    emotions = models.CharField(max_length=100000)
    file = models.FileField(upload_to='files/')
    cdate = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.loginid

    class Meta:
        db_table = "UserImageEmotions"

class LiveSessionSummary(models.Model):
    username = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    loginid = models.CharField(max_length=100)
    session_id = models.CharField(max_length=100, unique=True)
    total_captures = models.IntegerField(default=0)
    dominant_emotion = models.CharField(max_length=100)
    emotion_breakdown = models.TextField()  # JSON string with emotion counts
    stress_level = models.CharField(max_length=50)  # High, Medium, Low
    stress_percentage = models.FloatField(default=0.0)
    session_duration = models.CharField(max_length=100)
    analysis = models.TextField()  # Detailed analysis text
    cdate = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.loginid} - {self.session_id}"

    class Meta:
        db_table = "LiveSessionSummaries"