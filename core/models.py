from django.db import models

class Contact(models.Model):
    full_name=models.CharField("ФИО", max_length=100)
    email=models.CharField("email", max_length=100)
    phone=models.CharField("phone", max_length=20)
    organisation=models.CharField("Организация",max_length=100, blank=True)
    note=models.TextField("заметка", blank=True)

def __str__(self):
        return self.full_name

class Event(models.Model):
    title=models.CharField("Название", max_length=100)
    description=models.TextField("Описание",blank=True)
    datetime=models.DateTimeField("дата и время")

def __str__(self):
    return f"{self.title} ({self.datetime.strftime('%d.%m.%Y %H:%M')})"