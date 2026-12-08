from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth.models import User
from django.urls import reverse

class AuthenticationTests(APITestCase):

    def setUp(self):
        # Ta funkcja wykonuje się PRZED każdym testem.
        # Tworzymy tu testowego użytkownika do testów logowania i duplikatów.
        self.test_user = User.objects.create_user(
            username='test_user',
            password='TestPassword123!',
            email='test@example.com'
        )
        
        # Pobieramy adresy URL po ich nazwach (które podałeś w urls.py)
        self.register_url = reverse('register_user')
        self.login_url = reverse('token_obtain_pair')

    def test_register_new_user_success(self):
        """Sprawdza, czy poprawny JSON tworzy nowego użytkownika"""
        data = {
            "username": "nowy_janek",
            "password": "MocneHaslo456!",
            "email": "janek@test.pl"
        }
        response = self.client.post(self.register_url, data)
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(User.objects.filter(username="nowy_janek").exists())

    def test_register_user_duplicate_username(self):
        """Sprawdza, czy API zablokuje rejestrację, gdy username jest już zajęty"""
        data = {
            # Używamy loginu, który już stworzyliśmy w setUp()
            "username": "test_user", 
            "password": "InnePassword321!",
            "email": "inny@test.pl"
        }
        response = self.client.post(self.register_url, data)
        
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("error", response.data)

    def test_login_success_returns_jwt(self):
        """Sprawdza, czy po poprawnym logowaniu otrzymujemy token dostępu JWT"""
        data = {
            "username": "test_user",
            "password": "TestPassword123!"
        }
        response = self.client.post(self.login_url, data)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        # Sprawdzamy, czy w zwróconym JSONie jest klucz "access" (czyli token)
        self.assertIn("access", response.data)