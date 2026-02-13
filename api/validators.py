from rest_framework import serializers
from django.core.exceptions import ValidationError

def validated_expense(value):
    if value<=0:
        raise Exception('Expense value cannot be a negative value or zero')
    
def validated_budget(value):
    if value<=0:
        raise Exception('Budget value cannot be a negative value or zero')
class TripValidator(serializers.Serializer):

    trip_name=serializers.CharField(required=True, allow_null=True, allow_blank=False, error_messages={
        'required':'Name is required',
        'null':'Name cannot be null',
        'blank':'Name cannot be blank'
    })
    destination = serializers.CharField(required=True, allow_null=True, allow_blank=False, error_messages={
        'required':'Destination is required',
        'null':'Destination cannot be null',
        'blank':'Destination cannot be blank'
    })
    start_date =serializers.DateField(required=True, allow_null=True, error_messages={
        'required':'Start date is required',
        'null':'Start date cannot be null,',
        'blank':'Start date cannot be blank'
    })
    end_date = serializers.DateField(required=True, allow_null=True, error_messages={
        'required':'End date is required',
        'null':'End date cannot be null',
        'blank':'End date cannot be blank'
    })
    budget = serializers.DecimalField(required=True, max_digits=15,decimal_places=2,
                                      allow_null=False,error_messages={
        'required':'Budget is required',
        'null':'Budget cannot be null',
        'blank':'Budget cannot be blank'
    },validators=[validated_budget])

class CategoryValidator(serializers.Serializer):
    category_name=serializers.CharField(required=True, allow_null=True, allow_blank=True, error_messages={
        'required':'Category is required',
        'null':'Category cannot be null',
        'blank':'Category cannot be blank'
    })
    # color_code =serializers.CharField(required=True, allow_null=True, allow_blank=True, error_messages={
    #     'required':'Colorcode is requiered',
    #     'null':'Colorcode cannot be null',
    #     'blank':'Colorcode cannot be blank'
    # })

class ExpenseValidator(serializers.Serializer):
    trip = serializers.CharField(required=True, allow_null=True, allow_blank=True, error_messages={
        'required':'Trip is required',
        'null':'Trip cannot be null',
        'blank':'Trip cannot be blank'
    })
    expense =serializers.DecimalField(required=True,allow_null=True,max_digits=15,decimal_places=2, error_messages={
        'required':'Expense is required',
        'null':'Expense cannot be null',
        'blank':'Expense cannot be blank'
    },validators=[validated_expense])
    category = serializers.CharField(required=True, allow_null=True, allow_blank=True, error_messages={
        'requried':'Categroy is required',
        'null':'Category cannot be null',
        'blank':'Categroy cannot be blank'
    })
    date= serializers.DateField(required=True, allow_null=True, error_messages={
        'required':'Date is required',
        'null':'Date cannot be null',
        'blank':'Date cannot be blank'
    })
    note = serializers.CharField(required=True, allow_null=True, allow_blank=True, error_messages={
        'required':'Note is required',
        'null':'Note cannot be null',
        'blank':'Note cannot be blank'
    })
    bill_recipt= serializers.ImageField(required=False, error_messages={
        'required':'Billrecipt is required'
    })




