from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
    
    def test_model_creation(self):
        calculation = Calculation.objects.create(
            num1=10.0,
            num2=5.0,
            operation='add'
        )
        self.assertEqual(calculation.num1, 10.0)
        self.assertEqual(calculation.num2, 5.0)
        self.assertEqual(calculation.operation, 'add')
        self.assertEqual(calculation.result, 15.0)
        self.assertIsNotNone(calculation.timestamp)
        self.assertEqual(str(calculation), "10.0 add 5.0 = 15.0")

    def test_model_validation(self):
        calculation = Calculation(num1=10.0, num2=0.0, operation='divide')
        with self.assertRaises(ValueError) as context:
            calculation.save()
        self.assertEqual(str(context.exception), "Cannot divide by zero.")

        calculation = Calculation(num1=10.0, num2=5.0, operation='invalid')
        with self.assertRaises(ValueError) as context:
            calculation.save()
        self.assertEqual(str(context.exception), "Invalid operation.")

    def test_model_methods(self):
        calculation = Calculation.objects.create(
            num1=10.0,
            num2=5.0,
            operation='add'
        )
        self.assertEqual(calculation.result, 15.0)

        calculation = Calculation.objects.create(
            num1=10.0,
            num2=5.0,
            operation='subtract'
        )
        self.assertEqual(calculation.result, 5.0)

        calculation = Calculation.objects.create(
            num1=10.0,
            num2=5.0,
            operation='multiply'
        )
        self.assertEqual(calculation.result, 50.0)

        calculation = Calculation.objects.create(
            num1=10.0,
            num2=5.0,
            operation='divide'
        )
        self.assertEqual(calculation.result, 2.0)