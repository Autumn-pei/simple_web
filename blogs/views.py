from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from .forms import BlogPostForm
from .models import BlogPost


def post_list(request):
    posts = BlogPost.objects.select_related("owner").all()
    return render(request, "blogs/post_list.html", {"posts": posts})


def post_detail(request, pk):
    post = get_object_or_404(BlogPost.objects.select_related("owner"), pk=pk)
    return render(request, "blogs/post_detail.html", {"post": post})


@login_required
def post_create(request):
    if request.method == "POST":
        form = BlogPostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.owner = request.user
            post.save()
            return redirect(post)
    else:
        form = BlogPostForm()
    return render(request, "blogs/post_form.html", {"form": form, "heading": "写一篇新文章"})


@login_required
def post_edit(request, pk):
    # Resolve the post and verify ownership before reading or validating submitted form data.
    post = get_object_or_404(BlogPost, pk=pk)
    if post.owner_id != request.user.id:
        return redirect("post_detail", pk=post.pk)
    if request.method == "POST":
        form = BlogPostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            return redirect(post)
    else:
        form = BlogPostForm(instance=post)
    return render(request, "blogs/post_form.html", {"form": form, "heading": "编辑文章", "post": post})


from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm

def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("post_list")
    else:
        form = UserCreationForm()
    return render(request, "registration/signup.html", {"form": form})
