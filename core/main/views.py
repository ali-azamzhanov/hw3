from django.shortcuts import render
from datetime import datetime

def index(request):
    message = None
    if request.method == "POST":
        user_message = request.POST.get("feedback")
        if user_message:
            message = "Спасибо за отзыв!"

    context = {
        "date": datetime.now(),

        "message": message,

        "products": [
            {"name": "Телефон", "price": 10000},
            {"name": "Ноутбук", "price": 50000},
            {"name": "Наушники", "price": 2000}
        ],

        "username": "Ivan",
        "email": "ivan@example.com",
        "is_active": True,

        "score": 85,
    }
    return render(request, "index.html", context)
# Create your views here.
