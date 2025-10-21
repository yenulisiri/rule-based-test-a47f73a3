import unittest
from unittest.mock import patch, MagicMock
from io import StringIO
import sys
from main import Calculator, CalculatorUI

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add_positive_numbers(self):
        result = self.calculator.add(10.5, 5.2)
        self.assertEqual(result, 15.7)
        self.assertEqual(self.calculator.getResult(), 15.7)

    def test_add_negative_numbers(self):
        result = self.calculator.add(-10.5, -5.2)
        self.assertEqual(result, -15.7)
        self.assertEqual(self.calculator.getResult(), -15.7)

    def test_subtract_positive_numbers(self):
        result = self.calculator.subtract(10.5, 5.2)
        self.assertEqual(result, 5.3)
        self.assertEqual(self.calculator.getResult(), 5.3)

    def test_subtract_negative_numbers(self):
        result = self.calculator.subtract(-5.0, 2.5)
        self.assertEqual(result, -7.5)
        self.assertEqual(self.calculator.getResult(), -7.5)
    
    def test_multiply_positive_numbers(self):
        result = self.calculator.multiply(2.5, 4.0)
        self.assertEqual(result, 10.0)
        self.assertEqual(self.calculator.getResult(), 10.0)

    def test_multiply_negative_numbers(self):
        result = self.calculator.multiply(-2.5, 4.0)
        self.assertEqual(result, -10.0)
        self.assertEqual(self.calculator.getResult(), -10.0)

    def test_divide_positive_numbers(self):
        result = self.calculator.divide(10.0, 2.0)
        self.assertEqual(result, 5.0)
        self.assertEqual(self.calculator.getResult(), 5.0)

    def test_divide_negative_numbers(self):
        result = self.calculator.divide(-10.0, -2.0)
        self.assertEqual(result, 5.0)
        self.assertEqual(self.calculator.getResult(), 5.0)

    def test_divide_by_zero_raises_value_error(self):
        with self.assertRaises(ValueError) as context:
            self.calculator.divide(10.0, 0.0)
        self.assertEqual(str(context.exception), "Error: Cannot divide by zero.")

    def test_get_result(self):
        self.calculator.add(5.0, 3.0)
        self.assertEqual(self.calculator.getResult(), 8.0)

    def test_clear_result(self):
        self.calculator.add(5.0, 3.0)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)
        
class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(self.calculator)

    @patch('builtins.input', side_effect=['6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_exits_on_choice_6(self, stdout, mock_input):
        self.ui.start()
        self.assertIn("Exiting calculator. Goodbye!", stdout.getvalue())

    @patch('builtins.input', side_effect=['1', '10', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_addition_operation(self, stdout, mock_input):
        self.ui.start()
        self.assertIn("Performed addition: 10.0 + 5.0 = 15.0", stdout.getvalue())
        self.assertIn("Current Result: 0.0", stdout.getvalue())
        self.assertIn("Current Result: 15.0", stdout.getvalue())

    @patch('builtins.input', side_effect=['2', '10', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_subtraction_operation(self, stdout, mock_input):
        self.ui.start()
        self.assertIn("Performed subtraction: 10.0 - 5.0 = 5.0", stdout.getvalue())
        self.assertIn("Current Result: 0.0", stdout.getvalue())
        self.assertIn("Current Result: 5.0", stdout.getvalue())

    @patch('builtins.input', side_effect=['3', '10', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_multiplication_operation(self, stdout, mock_input):
        self.ui.start()
        self.assertIn("Performed multiplication: 10.0 * 5.0 = 50.0", stdout.getvalue())
        self.assertIn("Current Result: 0.0", stdout.getvalue())
        self.assertIn("Current Result: 50.0", stdout.getvalue())

    @patch('builtins.input', side_effect=['4', '10', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_division_operation(self, stdout, mock_input):
        self.ui.start()
        self.assertIn("Performed division: 10.0 / 5.0 = 2.0", stdout.getvalue())
        self.assertIn("Current Result: 0.0", stdout.getvalue())
        self.assertIn("Current Result: 2.0", stdout.getvalue())

    @patch('builtins.input', side_effect=['4', '10', '0', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_division_by_zero_handling(self, stdout, mock_input):
        self.ui.start()
        self.assertIn("Operation error: Error: Cannot divide by zero.", stdout.getvalue())

    @patch('builtins.input', side_effect=['5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_clear_operation(self, stdout, mock_input):
        self.ui.calculator.add(10.0, 5.0)
        self.ui.start()
        self.assertIn("Calculator state cleared. Result reset to 0.0.", stdout.getvalue())
        self.assertIn("Current Result: 0.0", stdout.getvalue())

    @patch('builtins.input', side_effect=['invalid', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_invalid_choice(self, stdout, mock_input):
        self.ui.start()
        self.assertIn("Invalid choice. Please enter a number between 1 and 6.", stdout.getvalue())

    @patch('builtins.input', side_effect=['1', 'abc', '10', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_perform_calculation_invalid_number_input(self, stdout, mock_input):
        self.ui.start()
        self.assertIn("Invalid input. Please enter a valid floating-point number.", stdout.getvalue())

    @patch('builtins.input', side_effect=['1', '10', 'abc', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_perform_calculation_second_invalid_number_input(self, stdout, mock_input):
        self.ui.start()
        self.assertIn("Invalid input. Please enter a valid floating-point number.", stdout.getvalue())

    @patch('builtins.input', side_effect=['1', '10', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_show_menu_displays_current_result(self, stdout, mock_input):
        self.ui.calculator.add(2.0, 3.0)
        self.ui.start()
        self.assertIn("Current Result: 0.0", stdout.getvalue())
        self.assertIn("Current Result: 5.0", stdout.getvalue())