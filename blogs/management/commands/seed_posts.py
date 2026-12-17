from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from blogs.models import BlogPost

class Command(BaseCommand):
    help = "Create two short sample posts for the first local run."
    def handle(self, *args, **options):
        User = get_user_model()
        owner, created = User.objects.get_or_create(username="editor", defaults={"email": "editor@example.com"})
        if created:
            owner.set_unusable_password()
            owner.save(update_fields=["password"])
        samples = [
            ("从一个小习惯开始", "把每天遇见的灵感记下来。短短几行文字，也能留下生活的纹理。"),
            ("给想法留一点空间", "散步、阅读，或安静地喝杯茶。新的念头常常在不着急的时候出现。"),
        ]
        for title, text in samples:
            BlogPost.objects.get_or_create(title=title, owner=owner, defaults={"text": text})
        self.stdout.write(self.style.SUCCESS("已准备两篇示例文章（作者 editor）。"))
