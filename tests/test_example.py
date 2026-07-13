from hexlet_pytest.example import reverse
from pathlib import Path


def test_reverse():
    assert reverse("Hexlet") == "telxeH"


def test_reverse_for_empty_string():
    assert reverse("") == ""




def get_test_data_path(filename):
    return Path(__file__).parent / "test_data" / "test_reverse" / filename

def read_file(filename):
    return get_test_data_path(filename).read_text()

def test_reverse_with_test_data():
    before = read_file("test_data.html")
    expected = read_file("result.txt")
    actual = reverse(before)
    assert actual == expected
    
