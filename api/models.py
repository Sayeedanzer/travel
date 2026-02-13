from django.db import models
from authentication.models import CommonModel
from authentication import models as auth_models

class Trip(CommonModel):
    user = models.ForeignKey(auth_models.CustomUser, on_delete=models.CASCADE, related_name='trips')
    trip_name = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)
    start_date = models.DateField()
    end_date = models.DateField()
    budget = models.DecimalField(max_digits=15,decimal_places=2)

    class Meta:
        ordering=['-created_at']
        db_table='trips'
        verbose_name_plural='Trips'

    def __str__(self):
        return self.trip_name

class Category(CommonModel):
    category_name=models.CharField(max_length=50,null=True, blank=True)
    # color_code = models.CharField(max_length=7)

    class Meta:
        ordering=['-created_at']
        db_table='categories'
        verbose_name_plural ='Categories'

    def __str__(self):
        return f'{self.category_name}'
    
class Expense(CommonModel):
    PAYMENT_METHOD_CHOICES = [
        ('card', 'Card'),
        ('bank_transfer', 'Bank Transfer'),
        ('upi', 'UPI'),
        ('paypal', 'PayPal'),
        ('cash', 'Cash'),
        ('wallet', 'Mobile Wallet'),
        ('crypto', 'Cryptocurrency'),
        ('bnpl', 'Buy Now Pay Later'),
    ]
    user = models.ForeignKey(auth_models.CustomUser,on_delete=models.CASCADE, related_name='user_expense')
    trip = models.ForeignKey(Trip, max_length=50, on_delete=models.CASCADE, related_name='user_trip')
    expense = models.DecimalField(max_digits=15,decimal_places=2, null=False)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='user_category')
    date = models.DateField(auto_now_add=True)
    note = models.TextField(blank=True)
    bill_receipt = models.ImageField(upload_to='bill_receipt/', blank=True, null=True)
    payment_method = models.CharField(max_length=30, choices=PAYMENT_METHOD_CHOICES, default='card')

    class Meta:
        ordering=['-created_at']
        db_table='expenses'
        verbose_name_plural='Expenses'

    def __str__(self):
        return f"{self.expense} - {self.category.category_name} on {self.date}"



    
