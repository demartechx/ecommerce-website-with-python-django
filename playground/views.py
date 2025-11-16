from django.shortcuts import render
from django.http import HttpResponse
from store.models import Product,OrderItem,Collection,Order
from django.contrib.contenttypes.models import ContentType
from tags.models import TaggedItem
from django.db import transaction
from django.db import connection
from django.core.mail import send_mail, mail_admins, BadHeaderError, EmailMessage
from .tasks import notify_customers
import requests
from django.core.cache import cache
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page
from rest_framework.views import APIView

class HelloView(APIView):
    @method_decorator(cache_page(5*60))
    def get(self, request):
        response = requests.get('https://httpbin.org/delay/2')
        data = response.json()
        return render(request, 'hello.html', {'name': 'Mosh'})


# @cache_page(5 * 60)
# def say_hello(request):
#     response = requests.get('https://httpbin.org/delay/2')
#     data = response.json()
#     #notify_customers.delay('Hello, this is a test message')
#     # try:
#     #     message = BaseEmailMessage(template_name='emails/hello.html', context={'name': 'DemartechX'})
#     #     message.send(['demartechx.com'])
#     #     #send_mail('subject', 'message', 'info@demartechx.com', ['demartechx.com'])
#     #     mail_admins('subject', 'message', html_message='<h1>Hello</h1>')
#     #     email = EmailMessage('subject', 'message', 'info@demartechx.com', ['demartechx.com'])
#     #     email.attach_file('playground/static/images/test.jpg')
#     #     email.send()
#     # except BadHeaderError:
#     #     pass
#     return render(request, 'hello.html', {'name': data})


    # cursor = connection.cursor()
    # cursor.execute("SELECT * FROM store_product")
    # cursor.close()

    # with transaction.atomic(): #roll back if one failed
    #     order = Order()
    #     order.customer_id = 1
    #     order.save()

    #     item = OrderItem()
    #     item.order = order
    #     item.product_id = 1 
    #     item.unit_price = 10
    #     item.quantity = 1
    #     item.save()

    # #raw query
    # queryset = Product.objects.raw("SELECT * FROM store_product ORDER BY title")

    # #insert
    # collection = Collection() # Collection(pk=11) to update  Collection.objects.get(pk=11) to update only the column
    # collection.name = "My Collection"
    # collection.featured_product = Product(pk=1)   
    # collection.save()

    # #collection.objects.update(featured_product=None) to update all rows

    # #delete
    # collection = Collection(pk=11) # Collection(pk=11) to update  Collection.objects.get(pk=11) to update only the column
    # collection.delete()
    # #OR
    # Collection.objects.filter(id__gt=5).delete()


    
    # queryset = OrderItem.objects.values('product_id').reverse()

    # queryset = Product.objects.order_by('title').reverse()   
    # return render(request, 'hello.html', {'name': 'DemartechX', 'products':list(queryset)})
