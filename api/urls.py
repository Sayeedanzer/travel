from django.urls import path
from . import views

urlpatterns=[
    path('trip',views.TripView.as_view(),name='trip'),
    path('trip-details/<str:id>',views.TripDetailView.as_view(), name='trip-detail'),
    path('category',views.CategoryView.as_view(), name='category'),
    path('category-details/<str:id>',views.CategoryDetailView.as_view(), name='categroy-detail'),
    path('expense',views.ExpenseView.as_view(), name='expenses'),
    path('expense-detail/<str:id>', views.ExpenseDetailView.as_view(), name='expense-details'),
    path('user-balance',views.UserBalance.as_view(), name='user-balance')
]