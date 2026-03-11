import unittest
from unittest.mock import patch

from main import guess_number, get_input_data


class TestGuessNumber(unittest.TestCase):
    def test_guess_number_finds_first_element(self):
        nums = [1, 2, 3, 4, 5]
        result = guess_number(nums, 1)
        self.assertEqual(result, (1, 1))

    def test_guess_number_finds_middle_element(self):
        nums = [1, 2, 3, 4, 5]
        result = guess_number(nums, 3)
        self.assertEqual(result, (3, 3))

    def test_guess_number_finds_last_element(self):
        nums = [1, 2, 3, 4, 5]
        result = guess_number(nums, 5)
        self.assertEqual(result, (5, 5))

    def test_guess_number_raises_error_if_not_found(self):
        nums = [1, 2, 3, 4, 5]
        with self.assertRaises(ValueError):
            guess_number(nums, 10)


class TestGetInputData(unittest.TestCase):
    @patch("builtins.input", side_effect=["1", "5", "3"])
    def test_get_input_data_correct(self, mock_input):
        target, nums = get_input_data()
        self.assertEqual(target, 3)
        self.assertEqual(nums, [1, 2, 3, 4, 5])

    @patch("builtins.input", side_effect=["5", "1", "3"])
    def test_get_input_data_invalid_range(self, mock_input):
        with self.assertRaises(ValueError):
            get_input_data()

    @patch("builtins.input", side_effect=["1", "5", "10"])
    def test_get_input_data_target_not_in_range(self, mock_input):
        with self.assertRaises(ValueError):
            get_input_data()


if __name__ == "__main__":
    unittest.main()