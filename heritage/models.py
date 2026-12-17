from django.db import models
from django.contrib.auth.models import User

class Signup(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    mobile = models.CharField(max_length=20,null=True)
    image = models.FileField(null=True)
    gender = models.CharField(max_length=10,null=True)
    dob = models.CharField(max_length=20,null=True)
    def __str__(self):
        return self.user.username

class Monument(models.Model):
    p_name=models.CharField(max_length=100,null=True)
    p_state=models.CharField(max_length=100,null=True)
    p_city=models.CharField(max_length=100,null=True)
    t_price=models.CharField(max_length=10,null=True)
    status=models.CharField(max_length=10,null=True)
    image=models.FileField(null=True)
    activity = models.TextField(blank=True, null=True)
    history = models.TextField(blank=True, null=True)


class Booking(models.Model):
    full_name = models.CharField(max_length=100, null=True, blank=True)
    email = models.CharField(max_length=100, null=True, blank=True)
    contact = models.CharField(max_length=100, null=True, blank=True)
    contact2 = models.CharField(max_length=100, null=True, blank=True)

    booking_date = models.CharField(max_length=100, null=True, blank=True)

    days = models.IntegerField(default=1)
    total_ticket=models.IntegerField(default=1)
    price = models.IntegerField(default=0)
    dob = models.CharField(max_length=100, null=True, blank=True)

    address = models.TextField(null=True, blank=True)

    monument = models.ForeignKey(
        Monument,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    status = models.CharField(max_length=100, default="Pending")

class Contact(models.Model):
    c_name=models.CharField(max_length=20,null=True)
    c_email=models.CharField(max_length=20,null=True)
    c_mobile=models.CharField(max_length=20,null=True)
    c_purpose=models.CharField(max_length=20,null=True)

