from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name_plural = ("Category")

class Itmes(models.Model):
    itemcategory = models.ForeignKey(Category, on_delete=models.CASCADE)
    itemname = models.CharField(max_length=200)
    itemimg = models.ImageField(upload_to="img/")
    itemprice = models.DecimalField(max_digits=10, decimal_places=2)
    itemdiscount = models.DecimalField(max_digits=10, decimal_places=2, null=True)
    itemdesc = models.TextField()
    itemdate = models.DateTimeField(auto_now=True)


    class Meta:
        verbose_name_plural = ("Items")

    def __str__(self):
        return self.itemname
