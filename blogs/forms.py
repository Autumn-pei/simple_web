from django import forms
from .models import BlogPost

class BlogPostForm(forms.ModelForm):
    class Meta:
        model = BlogPost
        fields = ["title", "text"]
        widgets = {
            "title": forms.TextInput(attrs={"class": "input", "placeholder": "给文章起个标题"}),
            "text": forms.Textarea(attrs={"class": "input textarea", "rows": 10, "placeholder": "写下你的内容……"}),
        }
