from django.contrib import admin
from django.contrib.contenttypes.admin import GenericTabularInline
from tags.models import Tag, TaggedItem
from store.admin import ProductAdmin
from store.models import Product


class TagInline(GenericTabularInline):
    model = TaggedItem
    autocomplete_fields = ['tag']
    extra = 1
    min_num = 0
    max_num = 10

class CustomProductAdmin(ProductAdmin):
    inlines = [TagInline]

admin.site.unregister(Product)
admin.site.register(Product, CustomProductAdmin)
