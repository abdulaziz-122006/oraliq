from django import forms

from .models import Post


class PostForm(forms.ModelForm):
    """Modeldan avtomatik yasaladigan forma."""

    class Meta:
        model = Post
        fields = ["category", "title", "author", "content", "views", "is_published"]

    def clean_title(self):
        """Maydonni tekshirish (validatsiya)."""
        value = self.cleaned_data["title"]
        if len(value) < 5:
            raise forms.ValidationError("Sarlavha kamida 5 ta belgidan iborat bo'lsin")
        return value
