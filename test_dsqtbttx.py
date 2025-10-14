def test_string_reversal():
    assert reverse_string('hello') == 'olleh'
    assert reverse_string('Python') == 'nohtyP'
    assert reverse_string('a') == 'a'
    assert reverse_string('') == ''

def reverse_string(s):
    return s[::-1]
