from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from .models import Post

User = get_user_model()


class PostTests(TestCase):
    def setUp(self):
        self.author = User.objects.create_user('author', password='pass12345')
        self.other = User.objects.create_user('other', password='pass12345')
        self.post = Post.objects.create(
            title='Hello', content='World', author=self.author
        )

    def test_list_page_is_public(self):
        response = self.client.get(reverse('post-list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Hello')

    def test_create_requires_login(self):
        response = self.client.get(reverse('post-create'))
        self.assertEqual(response.status_code, 302)  # redirected to login

    def test_author_can_edit(self):
        self.client.login(username='author', password='pass12345')
        response = self.client.get(reverse('post-update', args=[self.post.pk]))
        self.assertEqual(response.status_code, 200)

    def test_other_user_cannot_edit(self):
        self.client.login(username='other', password='pass12345')
        response = self.client.get(reverse('post-update', args=[self.post.pk]))
        self.assertEqual(response.status_code, 403)