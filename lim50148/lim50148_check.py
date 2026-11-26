"""LIM-50148 test file: each line should match one imported code pattern."""
import hashlib


def run(user_input, code, data, x):
    eval(user_input)  # lim50148-no-eval
    exec(code)  # lim50148-no-exec
    url = 'https://internal.example.com/api'  # lim50148-hardcoded-host
    hashlib.md5(data)  # lim50148-with-fix
    hashlib.sha1(data)  # lim50148-with-fix-regex
    lim50148_bulk_007(x)  # lim50148-bulk-007
    bom_call(x)  # lim50148-bom
    return url
