from unittest.mock import Mock, patch
from breach_checker import check_password_breach


@patch("breach_checker.requests.get")
def test_breach_found(mock_get):
    # SHA-1 of "password" is 5baa61e4c9b93f3f0682250b6cf8331b7ee68fd8
    mock_get.return_value = Mock(status_code=200, text="1E4C9B93F3F0682250B6CF8331B7EE68FD8:42\n")
    mock_get.return_value.raise_for_status.return_value = None
    result = check_password_breach("password")
    assert result["status"] == "found"
    assert result["breach_count"] == 42
    assert mock_get.call_args.args[0].endswith("5BAA6")


@patch("breach_checker.requests.get")
def test_breach_not_found(mock_get):
    mock_get.return_value = Mock(status_code=200, text="AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA:1\n")
    mock_get.return_value.raise_for_status.return_value = None
    result = check_password_breach("unique-test-password")
    assert result["status"] == "not_found"
