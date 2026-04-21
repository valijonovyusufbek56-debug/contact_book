from django.shortcuts import render
from .models import Contact, Category
from django.db.models import Count
from django.shortcuts import get_object_or_404
from django.shortcuts import redirect
from .forms import ContactForm
from rest_framework import generics
from .serializers import ContactSerializer, CategorySerializer

def home_page(request):
    total_contacts = Contact.objects.count()
    categories = Category.objects.annotate(contact_count=Count('contacts'))
    
    context = {
        'total_contacts': total_contacts,
        'categories': categories,
    }
    return render(request, 'home.html', context)

def contact_list(request):
    contacts = Contact.objects.all()
    categories = Category.objects.all()
    
    search_query = request.GET.get('search')
    if search_query:
        contacts = contacts.filter(full_name__icontains=search_query) | contacts.filter(phone__icontains=search_query)
    
    category_id = request.GET.get('category')
    if category_id:
        contacts = contacts.filter(category_id=category_id)

    context = {
        'contacts': contacts,
        'categories': categories,
    }
    return render(request, 'contact_list.html', context)

def contact_detail(request, pk):
    contact = get_object_or_404(Contact, pk=pk)
    return render(request, 'contact_detail.html', {'contact': contact})

def add_contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('contact_list')
    else:
        form = ContactForm()
    return render(request, 'contact_form.html', {'form': form, 'title': "Yangi kontakt qo'shish"})

# Kontaktni tahrirlash
def edit_contact(request, pk):
    contact = get_object_or_404(Contact, pk=pk)
    if request.method == "POST":
        form = ContactForm(request.POST, request.FILES, instance=contact)
        if form.is_valid():
            form.save()
            return redirect('contact_detail', pk=pk)
    else:
        form = ContactForm(instance=contact)
    return render(request, 'contact_form.html', {'form': form, 'title': "Kontaktni tahrirlash"})

# Kontaktni o'chirish
def delete_contact(request, pk):
    contact = get_object_or_404(Contact, pk=pk)
    if request.method == "POST":
        contact.delete()
        return redirect('contact_list')
    return render(request, 'contact_confirm_delete.html', {'contact': contact})

class ContactListCreateAPIView(generics.ListCreateAPIView):
    queryset = Contact.objects.all()
    serializer_class = ContactSerializer

# API: Bitta kontaktni ko'rish, tahrirlash va o'chirish
class ContactDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Contact.objects.all()
    serializer_class = ContactSerializer

# API: Kategoriyalar ro'yxati
class CategoryListAPIView(generics.ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer