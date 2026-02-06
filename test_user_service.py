import unittest
from unittest.mock import patch, Mock
import requests

from user_service import get_user_full_name


class TestUserService(unittest.TestCase):

    # 1 заданме
    @patch("user_service.requests.get")
    def test_get_user_full_name_success(self, mock_get):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "first_name": "John",
            "last_name": "Doe",
        }

        mock_get.return_value = mock_response

        result = get_user_full_name(1)

        self.assertEqual(result, "John Doe")
        mock_get.assert_called_once_with(
            "https://api.example.com/users/1"
        )

    # 2 задание
    @patch("user_service.requests.get")
    def test_get_user_full_name_not_found(self, mock_get):
        mock_response = Mock()
        mock_response.status_code = 404
        mock_response.raise_for_status.side_effect = requests.exceptions.HTTPError

        mock_get.return_value = mock_response

        result = get_user_full_name(999)

        self.assertIsNone(result)

    # 3 задание
    @patch("user_service.requests.get")
    def test_get_user_full_name_server_error(self, mock_get):
        mock_response = Mock()
        mock_response.status_code = 500
        mock_response.raise_for_status.side_effect = requests.exceptions.HTTPError

        mock_get.return_value = mock_response

        result = get_user_full_name(1)

        self.assertEqual(result, "Server error")

    # 4 задание
    @patch("user_service.requests.get")
    def test_get_user_full_name_network_error(self, mock_get):
        mock_get.side_effect = requests.exceptions.RequestException

        result = get_user_full_name(1)

        self.assertEqual(result, "Network error")


if __name__ == "__main__":
    unittest.main()
