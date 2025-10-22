from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Expense, Category
from django.contrib.auth.models import User

from django.shortcuts import render
from .models import Expense, Category

def dashboard(request):
    if request.user.is_authenticated:
        expenses = Expense.objects.filter(user=request.user)
    else:
        expenses = Expense.objects.none()  # empty queryset if no user

    total = sum(exp.amount for exp in expenses)
    monthly_labels = [exp.date.strftime("%b") for exp in expenses]
    monthly_data = [exp.amount for exp in expenses]

    context = {
        'expenses': expenses,
        'total': total,
        'monthly_labels': monthly_labels,
        'monthly_data': monthly_data
    }
    return render(request, 'tracker/dashboard.html', context)

def add_expense(request):
    categories = Category.objects.all()
    
    if request.method == "POST":
        category_id = request.POST.get("category")
        amount = request.POST.get("amount")
        date = request.POST.get("date")
        
        category = Category.objects.get(id=category_id)
        

        Expense.objects.create(
            user=request.user,   
            category=category,
            amount=amount,
            date=date
        )
        return redirect('dashboard')
    
    return render(request, "tracker/add_expense.html", {"categories": categories})