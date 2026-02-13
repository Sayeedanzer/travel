from rest_framework import serializers
from . import models

class TripSerializer(serializers.ModelSerializer):

    class Meta:
        model= models.Trip
        fields=['id','trip_name','destination','start_date','end_date','budget']

class CategorySerializer(serializers.ModelSerializer):

    class Meta:
        model = models.Category
        fields=['id','category_name']#,'color_code']

class ExpenseSerializer(serializers.ModelSerializer):
    bill_receipt=serializers.SerializerMethodField()

    class Meta:
        model =models.Expense
        fields = ['id','expense','category','date','note','bill_receipt','payment_method']

    def get_bill_receipt(self,obj):
        request=self.context.get('request')
        if obj.bill_receipt:
            return request.build_absolute_uri(obj.bill_receipt.url)
        return None

    