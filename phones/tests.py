from django.test import TestCase

from .models import Phone


class CatalogTests(TestCase):
    def setUp(self):
        self.phone = Phone.objects.create(
            id=1, name='Nokia 8', price=20000,
            image='https://example.com/nokia.jpg',
            release_date='2017-08-16',
        )

    def test_slug_is_created(self):
        self.assertEqual(self.phone.slug, 'nokia-8')

    def test_index_redirects_to_catalog(self):
        self.assertRedirects(self.client.get('/'), '/catalog/')

    def test_catalog_shows_phone(self):
        self.assertContains(self.client.get('/catalog/'), 'Nokia 8')

    def test_product_page(self):
        self.assertContains(self.client.get('/catalog/nokia-8/'), 'Nokia 8')

    def test_unknown_phone_returns_404(self):
        self.assertEqual(self.client.get('/catalog/none/').status_code, 404)
