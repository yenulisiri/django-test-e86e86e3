from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.client.force_authenticate(user=self.user)
        self.list_url = reverse('calculation-list')

    def test_get_endpoint(self):
        Calculation.objects.create(num1=10.0, num2=5.0, operation='add')
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['num1'], 10.0)
        self.assertEqual(response.data[0]['num2'], 5.0)
        self.assertEqual(response.data[0]['operation'], 'add')
        self.assertEqual(response.data[0]['result'], 15.0)

        detail_url = reverse('calculation-detail', args=[response.data[0]['id']])
        response = self.client.get(detail_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['num1'], 10.0)
        self.assertEqual(response.data['num2'], 5.0)
        self.assertEqual(response.data['operation'], 'add')
        self.assertEqual(response.data['result'], 15.0)

        detail_url = reverse('calculation-detail', args=[999])
        response = self.client.get(detail_url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
            
    def test_post_endpoint(self):
        data = {
            'num1': 12.34,
            'num2': 56.78,
            'operation': 'add'
        }
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['num1'], 12.34)
        self.assertEqual(response.data['num2'], 56.78)
        self.assertEqual(response.data['operation'], 'add')
        self.assertEqual(response.data['result'], 69.12)

        data = {
            'num1': -12.34,
            'num2': -56.78,
            'operation': 'add'
        }
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['num1'], -12.34)
        self.assertEqual(response.data['num2'], -56.78)
        self.assertEqual(response.data['operation'], 'add')
        self.assertEqual(response.data['result'], -69.12)

        data = {
            'num1': 12.34,
            'num2': 'abc',
            'operation': 'add'
        }
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num2', response.data)

        data = {
            'num1': 1.7976931348623157e+308,
            'num2': 1.0,
            'operation': 'add'
        }
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)

        data = {
            'num1': 10.5,
            'num2': 5.25,
            'operation': 'subtract'
        }
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 5.25)

        data = {
            'num1': 5.0,
            'num2': -2.5,
            'operation': 'subtract'
        }
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 7.5)

        data = {
            'num1': 'abc',
            'num2': 5.0,
            'operation': 'subtract'
        }
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)

        data = {
            'num1': float('inf'),
            'num2': -float('inf'),
            'operation': 'subtract'
        }
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('non_field_errors', response.data)

        data = {
            'num1': 2.5,
            'num2': 4.0,
            'operation': 'multiply'
        }
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 10.0)

        data = {
            'num1': 3.0,
            'num2': -2.0,
            'operation': 'multiply'
        }
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], -6.0)

        data = {
            'num1': 2.0,
            'num2': 'abc',
            'operation': 'multiply'
        }
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num2', response.data)

        data = {
            'num1': 10.0,
            'num2': 2.0,
            'operation': 'divide'
        }
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 5.0)

        data = {
            'num1': -10.0,
            'num2': -2.0,
            'operation': 'divide'
        }
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 5.0)

        data = {
            'num1': 10.0,
            'num2': 0.0,
            'operation': 'divide'
        }
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('non_field_errors', response.data)

        data = {
            'num1': 'abc',
            'num2': 2.0,
            'operation': 'divide'
        }
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)

        response = self.client.delete(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Calculation.objects.count(), 0)


        calc = Calculation.objects.create(num1=5.0, num2=5.0, operation='add')
        detail_url = reverse('calculation-detail', args=[calc.id])

        data = {'num1': 10.0, 'num2': 5.0, 'operation': 'multiply'}
        response = self.client.put(detail_url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['num1'], 10.0)
        self.assertEqual(response.data['num2'], 5.0)
        self.assertEqual(response.data['operation'], 'multiply')
        self.assertEqual(response.data['result'], 50.0)

        calc = Calculation.objects.create(num1=5.0, num2=5.0, operation='add')
        detail_url = reverse('calculation-detail', args=[calc.id])
        
        response = self.client.delete(detail_url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)