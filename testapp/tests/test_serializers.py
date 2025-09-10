from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculation_data = {
            'num1': 10.0,
            'num2': 5.0,
            'operation': 'add'
        }
        self.calculation = Calculation.objects.create(**self.calculation_data)
            
    def test_serializer_valid_data(self):
        serializer = CalculationSerializer(data=self.calculation_data)
        self.assertTrue(serializer.is_valid())
        calculation = serializer.save()
        self.assertEqual(calculation.num1, 10.0)
        self.assertEqual(calculation.num2, 5.0)
        self.assertEqual(calculation.operation, 'add')
        self.assertEqual(calculation.result, 15.0)

        serializer = CalculationSerializer(self.calculation)
        self.assertEqual(serializer.data['num1'], 10.0)
        self.assertEqual(serializer.data['num2'], 5.0)
        self.assertEqual(serializer.data['operation'], 'add')
        self.assertEqual(serializer.data['result'], 15.0)

    def test_serializer_invalid_data(self):
        invalid_data = {
            'num1': 10.0,
            'num2': 0.0,
            'operation': 'divide'
        }
        serializer = CalculationSerializer(data=invalid_data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('non_field_errors', serializer.errors)

        invalid_data = {
            'num1': 10.0,
            'num2': 'abc',
            'operation': 'add'
        }
        serializer = CalculationSerializer(data=invalid_data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('num2', serializer.errors)