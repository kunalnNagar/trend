from django.contrib import admin
from .models import *

class CategoryAdmin(admin.ModelAdmin):
    list_display = ["name"]

admin.site.register(Category, CategoryAdmin)


class ItemAdmin(admin.ModelAdmin):
    list_display = ["itemcategory", "itemname", "itemprice", "itemdate", "itemimg", "itemdesc", "itemdiscount"]

admin.site.register(Itmes, ItemAdmin)
