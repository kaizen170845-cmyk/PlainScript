import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1]))
from plainscript import Interpreter, PlainScriptError

def run(src, answers=None):
    out, answers = [], iter(answers or [])
    Interpreter(input_fn=lambda prompt: next(answers), output_fn=out.append).run(src)
    return out

def test_variables_and_types():
    assert run('Create variable age with value 19.\nShow age.\nCreate variable ok with value True.\nShow ok.') == ['19', 'True']

def test_condition_and_otherwise():
    src = '''Create variable age with value 19.
If age is greater than 18,
Show Adult.
Otherwise,
Show Minor.
End condition.'''
    assert run(src) == ['Adult']

def test_loops_and_list():
    src = '''Create list fruits.
Add Apple to fruits.
Add Banana to fruits.
Show fruits.
Repeat 2 times,
Show Hello.
End repeat.'''
    assert run(src) == ['Apple, Banana', 'Hello', 'Hello']

def test_function_return():
    src = '''Define function add using first and second.
Return first plus second.
End function.
Store result of add using 5 and 7 in answer.
Show answer.'''
    assert run(src) == ['12']

def test_input():
    assert run('Ask for username.\nStore answer in username.\nShow username.', ['Mira']) == ['Mira']

def test_unknown_variable_error():
    try: run('Show age.')
    except PlainScriptError as exc: assert 'I do not know the variable age.' in str(exc)
    else: assert False

def test_unknown_function_error():
    try: run('Call greet.')
    except PlainScriptError as exc: assert 'The function greet does not exist.' in str(exc)
    else: assert False
