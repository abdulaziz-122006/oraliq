from django.contrib import messages
from django.db.models import Sum
from django.http import JsonResponse
from django.shortcuts import render, redirect, get_object_or_404

from .forms import PostForm
from .models import Post, Category


def index(request):
    """Bosh sahifa: ro'yxat, qidiruv va filtr."""
    posts = Post.objects.all()
    q = request.GET.get("q", "")
    category_id = request.GET.get("category", "")
    if q:
        posts = posts.filter(title__icontains=q)
    if category_id:
        posts = posts.filter(category_id=category_id)
    context = {
        "posts": posts,
        "categories": Category.objects.all(),
        "q": q,
        "category_id": category_id,
    }
    return render(request, "blog/index.html", context)


def detail(request, pk):
    """Bitta yozuvni to'liq ko'rsatish."""
    post = get_object_or_404(Post, pk=pk)
    return render(request, "blog/detail.html", {"post": post})


def create(request):
    """Yangi yozuv qo'shish."""
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Maqola qo'shildi!")
            return redirect("index")
    else:
        form = PostForm()
    return render(request, "blog/form.html", {"form": form, "title": "Yangi maqola"})


def update(request, pk):
    """Mavjud yozuvni tahrirlash."""
    post = get_object_or_404(Post, pk=pk)
    if request.method == "POST":
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, "O'zgarishlar saqlandi!")
            return redirect("detail", pk=post.pk)
    else:
        form = PostForm(instance=post)
    return render(request, "blog/form.html", {"form": form, "title": "Tahrirlash"})


def delete(request, pk):
    """Yozuvni o'chirish (faqat POST so'rov bilan)."""
    post = get_object_or_404(Post, pk=pk)
    if request.method == "POST":
        post.delete()
        messages.success(request, "Maqola o'chirildi!")
    return redirect("index")


def toggle(request, pk):
    """Ha/Yo'q holatini almashtirish."""
    post = get_object_or_404(Post, pk=pk)
    if request.method == "POST":
        post.is_published = not post.is_published
        post.save()
    return redirect("index")


def stats(request):
    """Statistika JSON formatda (JavaScript fetch orqali oladi)."""
    data = {
        "total": Post.objects.count(),
        "active": Post.objects.filter(is_published=True).count(),
        "extra": round(Post.objects.aggregate(result=Sum("views"))["result"] or 0, 1),
    }
    return JsonResponse(data)
