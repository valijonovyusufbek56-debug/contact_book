from django.urls import path
from .views import *


urlpatterns = [
    path('', home_page, name='home'),
    path('contacts/', contact_list, name='contact_list'),
    path('contacts/<int:pk>/', contact_detail, name='contact_detail'), # type: ignore
    path('', home_page, name='home'),
    path('contacts/', contact_list, name='contact_list'),
    path('contacts/<int:pk>/', contact_detail, name='contact_detail'), # type: ignore
    path('contacts/add/', add_contact, name='add_contact'), # type: ignore
    path('contacts/edit/<int:pk>/', edit_contact, name='edit_contact'), # type: ignore
    path('contacts/delete/<int:pk>/', delete_contact, name='delete_contact'), # type: ignore
    path('api/contacts/', ContactListCreateAPIView.as_view(), name='api_contacts'),
    path('api/contacts/<int:pk>/', ContactDetailAPIView.as_view(), name='api_contact_detail'),
    path('api/categories/', CategoryListAPIView.as_view(), name='api_categories'),
]
