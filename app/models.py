from django.db import models

class Category(models.Model):
    title = models.CharField(max_length=50)

    def __str__(self):
        return self.title


class Contact(models.Model):
    name = models.CharField()
    email = models.EmailField()
    phone = models.IntegerField()
    project = models.CharField
    subject = models.CharField
    message = models.TextField()

    def __str__(self):
        return self.subject

class Shop(models.Model):
    image = models.ImageField()
    category = models.ForeignKey(to="Category",
                                 on_delete=models.CASCADE)
    name = models.CharField()
    old_price = models.DecimalField(max_digits=9, decimal_places=2)
    price = models.DecimalField(max_digits=9, decimal_places=2)


