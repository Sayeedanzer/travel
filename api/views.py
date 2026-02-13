from django.shortcuts import render
from . import serializers,models,validators
from core.response import Response
from core import general, messages
from django.utils.timezone import now
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework.views import APIView
from core.exceptions import SerializerError
from authentication.models import CURRENCY_SYMBOLS
from django.db.models.functions import Coalesce
from django.db.models import Value,Sum,DecimalField


class TripView(APIView):
    authentication_classes=[JWTAuthentication]
    permission_classes=[IsAuthenticated]

    def get(self, request):
        context={
            'success':1,
            'message':messages.DATA_FOUND,
            'data':{}
        }
        try:
            user=request.user
            trip_obj=models.Trip.objects.filter(is_active=True,user=user)
            if not trip_obj:
                raise Exception('No trips found')
            serializer=serializers.TripSerializer(trip_obj,many=True)
            total_budget=models.Trip.objects.filter(user=user).aggregate(total=Coalesce(Sum('budget')
            ,Value(0,output_field=DecimalField())))['total']
            context['total_budget']=total_budget
            context['data']=serializer.data
        except Exception as e:
            context['success']=0
            context['message']=str(e)
        return Response(context)
    
    def post(self, request):
        context={
            'success':1,
            'message':messages.DATA_SAVED,
            'data':{}
        }
        try:
            user=request.user
            validator=validators.TripValidator(data=request.data)
            if not validator.is_valid():
                raise SerializerError(validator.errors)
            validated_data=validator.validated_data
            validated_data['user']=user
            trip_obj=models.Trip.objects.create(**validated_data)
            if not trip_obj:
                raise Exception('No trip record found')
        except Exception as e:
            context['success']=0
            context['message']=str(e)
        return Response(context)

class TripDetailView(APIView):
    authentication_classes=[JWTAuthentication]
    permission_classes=[IsAuthenticated]

    def put(self, request,id):
        context={
            'success':1,
            'message':messages.DATA_UPDATED,
            'data':{}
        }
        try:
            user=request.user
            trip_obj= models.Trip.objects.get(id=id,user=user,is_active=True)
            if not trip_obj:
                raise Exception('No trip found for these user')
            validator=validators.TripValidator(data=request.data)
            if not validator.is_valid():
                raise SerializerError(validator.errors)
            validated_data=validator.validated_data

            for key,value in validated_data.items():
                setattr(trip_obj, key, value)
            trip_obj.save()
        except Exception as e:
            context['success']=0
            context['message']=str(e)
        return Response(context)
    
    def delete(self, request, id):
        context = {
            'success': 1,
            'message': messages.DATA_DELETED,
            'data': {}
        }
        try:
            user=request.user
            trip_obj=models.Trip.objects.get(id=id,user=user,is_active=True)
            if not trip_obj:
                raise Exception('No trip found')
            trip_obj.delete()
        except Exception as e:
            context['success']=0
            context['message']=str(e)
        return Response(context)
    
    def get(self, request, id):
        context={
            'success':1,
            'message':messages.DATA_FOUND,
            'data':{}
        }
        try:
            user=request.user
            trip_obj= models.Trip.objects.get(id=id, user=user, is_active=True)
            if not trip_obj:
                raise Exception('No trip found')
            serializer=serializers.TripSerializer(trip_obj)
            context['data']=serializer.data
        except Exception as e:
            context['success']=0
            context['message']=str(e)
        return Response(context)
    
class CategoryView(APIView):
    authentication_classes=[JWTAuthentication]
    permission_classes=[IsAuthenticated]

    def get(self, request):
        context={
            'success':1,
            'message':messages.DATA_FOUND,
            'data':{}
        }
        try:
            category_obj=models.Category.objects.filter(is_active=True)
            if not category_obj:
                raise Exception('No category found')
            serializer= serializers.CategorySerializer(category_obj,many=True)
            context['data']=serializer.data
        except Exception as e:
            context['success']=0
            context['message']=str(e)
        return Response(context)
    
    def post(self, request):
        context={
            'success':1,
            'message':messages.DATA_SAVED,
            'data':{}
        }
        try:
            validator =validators.CategoryValidator(data=request.data)
            if not validator.is_valid():
                raise SerializerError(validator.errors)
            vaidated_data=validator.validated_data
            category_obj= models.Category.objects.create(**vaidated_data)
        except Exception as e:
            context['success']=0
            context['message']=str(e)
        return Response(context)
    
class CategoryDetailView(APIView)        :
    authentication_classes=[JWTAuthentication]
    permission_classes=[IsAuthenticated]

    def put(self, request, id):
        context={
            'success':1,
            'message':messages.DATA_UPDATED,
            'data':{}
        }
        try:
            category_obj=models.Category.objects.get(id=id, is_active=True)
            if not category_obj:
                raise Exception('No categroy found')
            validator= validators.CategoryValidator(data=request.data)
            if not validator.is_valid():
                raise SerializerError(validator.errors)
            validated_data=validator.validated_data
            
            for key,value in validated_data.items():
                setattr(category_obj, key, value)
            category_obj.save()
        except Exception as e:
            context['success']=0
            context['message']=str(e)
        return Response(context)
    
    def delete(self, request, id):
        context={
            'success':1,
            'message':messages.DATA_DELETED,
            'data':{}
        }
        try:
            categroy_obj=models.Category.objects.get(id=id, is_active=True)
            if not categroy_obj:
                raise Exception('No category found')
            categroy_obj.delete()
        except Exception as e:
            context['success']=0
            context['message']=str(e)
        return Response(context)
    
    def get(self, request,id):
        context={
            'success':1,
            'message':messages.DATA_FOUND,
            'data':{}
        }
        try:
            category_obj=models.Category.objects.get(id=id, is_active=True)
            if not category_obj:
                raise Exception('No category found')
            serializer=serializers.CategorySerializer(category_obj)
            context['data']=serializer.data
        except Exception as e:
            context['success']=0
            context['message']=str(e)
        return Response(context)
    
class ExpenseView(APIView):
    authentication_classes=[JWTAuthentication]
    permission_classes=[IsAuthenticated]

    def get(self, request):
        context={
            'success':1,
            'message':messages.DATA_FOUND,
            'data':{}
        }
        try:
            user=request.user
            year= request.query_params.get('year')
            month=request.query_params.get('month')

            if not month or not year:
                raise Exception('Year and Month parameters are required')
            try:
                month=int(month)
                year=int(year)
            except ValueError:
                raise Exception('Year and Month should be a number')
            
            expense_obj=models.Expense.objects.filter(user=user,is_active=True, date__year=year,date__month=month)
            if not expense_obj.exists():
                raise Exception(f"No expense found for {year}-{month}")
            
            serializer=serializers.ExpenseSerializer(expense_obj,many=True, context={'request':request})
            expense_data=serializer.data

            for item in expense_data:
                item['currency']=CURRENCY_SYMBOLS[user.currency]
            context['data']=expense_data
        except Exception as e:
            context['success']=0
            context['message']=str(e)
        return Response(context)
    
    def post(self ,request):
        context={
            'success':1,
            'message':messages.DATA_SAVED,
            'data':{}
        }
        try:
            user=request.user

            total_budget=models.Trip.objects.filter(user=user).aggregate(total=Coalesce(sum('budget'),Value(0,DecimalField())))['total']
            total_expense= models.Expense.objects.filter(user=user).aggregate(total=Coalesce(sum('expense'),Value(0,DecimalField())))['total']
            avalible_balance=total_budget-total_expense

            validator= validators.ExpenseValidator(data=request.data)
            if not validator.is_valid():
                raise SerializerError(validator.errors)
            validated_data=validator.validated_data

            category_id=validated_data.get('category')
            category_obj=models.Category.objects.filter(is_active=True, id=category_id).first()
            if not category_obj:
                raise Exception('Invalid or Category not found')
            
            expense_amount=validated_data.get('expense')

            if expense_amount>avalible_balance:
                raise Exception('Expense amount is exceeds avalible balance')
            validated_data['user']=user
            validated_data['categroy']=category_obj

            expense_obj=models.Expense.objects.create(**validated_data)


        except Exception as e:
            context['success']=0
            context['message']=str(e)
        return Response(context)

class ExpenseDetailView(APIView):
    authentication_classes=[JWTAuthentication]
    permission_classes=[IsAuthenticated]

    def put(self, request, id):
        context={
            'success':1,
            'message':messages.DATA_UPDATED,
            'data':{}
        }
        try:
            user=request.user
            expense_obj=models.Expense.objects.get(id=id,user=user, is_active=True)
            validator=validators.ExpenseValidator(data=request.data)
            if not validator.is_valid():
                raise SerializerError(validator.errors)
            validated_data=validator.validated_data
            
            for key,value in validated_data.items():
                setattr(expense_obj,key,value)
            expense_obj.save()
        except Exception as e:
            context['success']=0
            context['message']=str(e)
        return Response(context)
    
    def delete(self, request, id):
        context={
            'success':1,
            'message':messages.DATA_DELETED,
            'data':{}
        }
        try:
            user=request.user
            expense_obj=models.Expense.objects.get(id=id,user=user,is_active=True)
            if not expense_obj:
                raise Exception('No expense found')
            expense_obj.delete()
        except Exception as e:
            context['success']=0
            context['message']=str(e)
        return Response(context)
    
    def get(self, request, id):
        context={
            'success':1,
            'message':messages.DATA_FOUND,
            'data':{}
        }
        try:
            user=request.user
            expense_obj=models.Expense.objects.get(id=id,user=user, is_active=True)
            if not expense_obj:
                raise Exception('No expense found')
            serializer = serializers.ExpenseSerializer(expense_obj,context={'request':request})
            context['data']=serializer.data
        except Exception as e:
            context['success']=0
            context['message']=str(e)
        return Response(context)

class UserBalance(APIView):
    authentication_classes=[JWTAuthentication]
    permission_classes=[IsAuthenticated]

    def get(self, requset):
        context={
            'success':1,
            'message':messages.DATA_FOUND,
            'data':{}
        }
        try:
            user=requset.user
            total_budget=models.Trip.objects.filter(user=user).aggregate(total=Coalesce(Sum('budget'),Value(0,DecimalField())))['total']
            total_expense=models.Expense.objects.filter(user=user).aggregate(total=Coalesce(Sum('expense'),Value(0,DecimalField())))['total']

            toatl_balance=total_budget-total_expense

            context['data']={
                'total_budget':total_budget,
                'total_expense':total_expense,
                'total_balance':toatl_balance
            }
        except Exception as e:
            context['success']=0
            context['message']=str(e)
        return Response(context)
    
# class BillReceiptView(APIView):
#     authentication_classes = [JWTAuthentication]
#     permission_classes = [IsAuthenticated]

#     def get(self, request, id):
#         context = {
#             'success': 1,
#             'message': messages.DATA_FOUND,
#             'data': {}
#         }
#         try:
#             user = request.user
#             bill_obj = models.Expense.objects.get(id=id, user=user, is_active=True)
#             serializer = serializers.ExpenseSerializer(bill_obj, context={'request': request})
#             context['data'] = {
#                 'bill_receipt': serializer.data.get('bill_receipt')
#             }
#         except models.Expense.DoesNotExist:
#             context['success'] = 0
#             context['message'] = 'No bill receipt found.'
#         except Exception as e:
#             context['success'] = 0
#             context['message'] = str(e)

#         return Response(context)
