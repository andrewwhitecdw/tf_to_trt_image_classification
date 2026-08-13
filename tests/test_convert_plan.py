import ast
import os

ROOT = os.path.join(os.path.dirname(__file__), '..')
SCRIPT = os.path.join(ROOT, 'scripts', 'convert_plan.py')


def test_no_pdb_import():
    with open(SCRIPT) as f:
        tree = ast.parse(f.read())
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name != 'pdb', "Dead pdb import should be removed"


def test_argv_length_uses_value_comparison():
    with open(SCRIPT) as f:
        tree = ast.parse(f.read())
    for node in ast.walk(tree):
        if isinstance(node, ast.Compare):
            for op in node.ops:
                assert not isinstance(op, (ast.Is, ast.IsNot)), \
                    "Use ==/!= for value comparisons, not identity operators"
