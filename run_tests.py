import importlib.util
from pathlib import Path
p = Path(__file__).parent / 'tests' / 'test_plainscript.py'
spec = importlib.util.spec_from_file_location('plain_tests', p)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
passed = 0
for name in sorted(dir(mod)):
    if name.startswith('test_'):
        getattr(mod, name)()
        passed += 1
print(f'{passed} tests passed')
