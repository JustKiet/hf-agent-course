from functions.dereverse import dereverse_text

def test_dereverse_text():
    assert dereverse_text("!dlroW ,olleH") == "Hello, World!"
    assert dereverse_text("12345") == "54321"
    assert dereverse_text("") == ""
    assert dereverse_text("A") == "A"
    assert dereverse_text("racecar") == "racecar"

if __name__ == "__main__":
    test_dereverse_text()
    print("All tests passed!")