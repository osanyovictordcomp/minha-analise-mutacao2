

from inspect import signature as _mutmut_signature
from typing import Annotated
from typing import Callable
from typing import ClassVar


MutantDict = Annotated[dict[str, Callable], "Mutant"]


def _mutmut_trampoline(orig, mutants, call_args, call_kwargs, self_arg = None):
    """Forward call to original or mutated function, depending on the environment"""
    import os
    mutant_under_test = os.environ['MUTANT_UNDER_TEST']
    if mutant_under_test == 'fail':
        from mutmut.__main__ import MutmutProgrammaticFailException
        raise MutmutProgrammaticFailException('Failed programmatically')      
    elif mutant_under_test == 'stats':
        from mutmut.__main__ import record_trampoline_hit
        record_trampoline_hit(orig.__module__ + '.' + orig.__name__)
        result = orig(*call_args, **call_kwargs)
        return result
    prefix = orig.__module__ + '.' + orig.__name__ + '__mutmut_'
    if not mutant_under_test.startswith(prefix):
        result = orig(*call_args, **call_kwargs)
        return result
    mutant_name = mutant_under_test.rpartition('.')[-1]
    if self_arg:
        # call to a class method where self is not bound
        result = mutants[mutant_name](self_arg, *call_args, **call_kwargs)
    else:
        result = mutants[mutant_name](*call_args, **call_kwargs)
    return result
def x_add__mutmut_orig(a, b):
    """Return sum of a and b

    >>> add(1,2)
    3
    """
    return a + b
def x_add__mutmut_1(a, b):
    """Return sum of a and b

    >>> add(1,2)
    3
    """
    return a - b

x_add__mutmut_mutants : ClassVar[MutantDict] = {
'x_add__mutmut_1': x_add__mutmut_1
}

def add(*args, **kwargs):
    result = _mutmut_trampoline(x_add__mutmut_orig, x_add__mutmut_mutants, args, kwargs)
    return result 

add.__signature__ = _mutmut_signature(x_add__mutmut_orig)
x_add__mutmut_orig.__name__ = 'x_add'


def x_mult__mutmut_orig(a, b):
    """Return product of a and b"""
    return a * b  # no test for this line


def x_mult__mutmut_1(a, b):
    """Return product of a and b"""
    return a / b  # no test for this line

x_mult__mutmut_mutants : ClassVar[MutantDict] = {
'x_mult__mutmut_1': x_mult__mutmut_1
}

def mult(*args, **kwargs):
    result = _mutmut_trampoline(x_mult__mutmut_orig, x_mult__mutmut_mutants, args, kwargs)
    return result 

mult.__signature__ = _mutmut_signature(x_mult__mutmut_orig)
x_mult__mutmut_orig.__name__ = 'x_mult'


def x_div__mutmut_orig(a, b):
    """Return a divided by b and Raise exception for b==0"""
    if not b:
        raise ValueError("Cannot divide by zero!")
    return a / b


def x_div__mutmut_1(a, b):
    """Return a divided by b and Raise exception for b==0"""
    if b:
        raise ValueError("Cannot divide by zero!")
    return a / b


def x_div__mutmut_2(a, b):
    """Return a divided by b and Raise exception for b==0"""
    if not b:
        raise ValueError(None)
    return a / b


def x_div__mutmut_3(a, b):
    """Return a divided by b and Raise exception for b==0"""
    if not b:
        raise ValueError("XXCannot divide by zero!XX")
    return a / b


def x_div__mutmut_4(a, b):
    """Return a divided by b and Raise exception for b==0"""
    if not b:
        raise ValueError("cannot divide by zero!")
    return a / b


def x_div__mutmut_5(a, b):
    """Return a divided by b and Raise exception for b==0"""
    if not b:
        raise ValueError("CANNOT DIVIDE BY ZERO!")
    return a / b


def x_div__mutmut_6(a, b):
    """Return a divided by b and Raise exception for b==0"""
    if not b:
        raise ValueError("Cannot divide by zero!")
    return a * b

x_div__mutmut_mutants : ClassVar[MutantDict] = {
'x_div__mutmut_1': x_div__mutmut_1, 
    'x_div__mutmut_2': x_div__mutmut_2, 
    'x_div__mutmut_3': x_div__mutmut_3, 
    'x_div__mutmut_4': x_div__mutmut_4, 
    'x_div__mutmut_5': x_div__mutmut_5, 
    'x_div__mutmut_6': x_div__mutmut_6
}

def div(*args, **kwargs):
    result = _mutmut_trampoline(x_div__mutmut_orig, x_div__mutmut_mutants, args, kwargs)
    return result 

div.__signature__ = _mutmut_signature(x_div__mutmut_orig)
x_div__mutmut_orig.__name__ = 'x_div'


def x_filesum__mutmut_orig(f):
    """Return sum of all numbers in file f"""
    return sum(int(l.strip()) for l in f)


def x_filesum__mutmut_1(f):
    """Return sum of all numbers in file f"""
    return sum(None)


def x_filesum__mutmut_2(f):
    """Return sum of all numbers in file f"""
    return sum(int(None) for l in f)

x_filesum__mutmut_mutants : ClassVar[MutantDict] = {
'x_filesum__mutmut_1': x_filesum__mutmut_1, 
    'x_filesum__mutmut_2': x_filesum__mutmut_2
}

def filesum(*args, **kwargs):
    result = _mutmut_trampoline(x_filesum__mutmut_orig, x_filesum__mutmut_mutants, args, kwargs)
    return result 

filesum.__signature__ = _mutmut_signature(x_filesum__mutmut_orig)
x_filesum__mutmut_orig.__name__ = 'x_filesum'


def x_fileconcat__mutmut_orig(f):
    """Return concatination of  all numbers in file f"""
    return int("".join(l.strip() for l in f))


def x_fileconcat__mutmut_1(f):
    """Return concatination of  all numbers in file f"""
    return int(None)


def x_fileconcat__mutmut_2(f):
    """Return concatination of  all numbers in file f"""
    return int("".join(None))


def x_fileconcat__mutmut_3(f):
    """Return concatination of  all numbers in file f"""
    return int("XXXX".join(l.strip() for l in f))

x_fileconcat__mutmut_mutants : ClassVar[MutantDict] = {
'x_fileconcat__mutmut_1': x_fileconcat__mutmut_1, 
    'x_fileconcat__mutmut_2': x_fileconcat__mutmut_2, 
    'x_fileconcat__mutmut_3': x_fileconcat__mutmut_3
}

def fileconcat(*args, **kwargs):
    result = _mutmut_trampoline(x_fileconcat__mutmut_orig, x_fileconcat__mutmut_mutants, args, kwargs)
    return result 

fileconcat.__signature__ = _mutmut_signature(x_fileconcat__mutmut_orig)
x_fileconcat__mutmut_orig.__name__ = 'x_fileconcat'


def x_eps__mutmut_orig(machine):
    """Return numeric tolerance for machine"""
    return 1e-5 if machine == "x86" else 1e-8


def x_eps__mutmut_1(machine):
    """Return numeric tolerance for machine"""
    return 1.00001 if machine == "x86" else 1e-8


def x_eps__mutmut_2(machine):
    """Return numeric tolerance for machine"""
    return 1e-5 if machine != "x86" else 1e-8


def x_eps__mutmut_3(machine):
    """Return numeric tolerance for machine"""
    return 1e-5 if machine == "XXx86XX" else 1e-8


def x_eps__mutmut_4(machine):
    """Return numeric tolerance for machine"""
    return 1e-5 if machine == "X86" else 1e-8


def x_eps__mutmut_5(machine):
    """Return numeric tolerance for machine"""
    return 1e-5 if machine == "x86" else 1.00000001

x_eps__mutmut_mutants : ClassVar[MutantDict] = {
'x_eps__mutmut_1': x_eps__mutmut_1, 
    'x_eps__mutmut_2': x_eps__mutmut_2, 
    'x_eps__mutmut_3': x_eps__mutmut_3, 
    'x_eps__mutmut_4': x_eps__mutmut_4, 
    'x_eps__mutmut_5': x_eps__mutmut_5
}

def eps(*args, **kwargs):
    result = _mutmut_trampoline(x_eps__mutmut_orig, x_eps__mutmut_mutants, args, kwargs)
    return result 

eps.__signature__ = _mutmut_signature(x_eps__mutmut_orig)
x_eps__mutmut_orig.__name__ = 'x_eps'


def x_approx_eq__mutmut_orig(a, b):
    """Return true if a and b are approximately equal"""
    return abs(a - b) < eps("x86")


def x_approx_eq__mutmut_1(a, b):
    """Return true if a and b are approximately equal"""
    return abs(None) < eps("x86")


def x_approx_eq__mutmut_2(a, b):
    """Return true if a and b are approximately equal"""
    return abs(a + b) < eps("x86")


def x_approx_eq__mutmut_3(a, b):
    """Return true if a and b are approximately equal"""
    return abs(a - b) <= eps("x86")


def x_approx_eq__mutmut_4(a, b):
    """Return true if a and b are approximately equal"""
    return abs(a - b) < eps(None)


def x_approx_eq__mutmut_5(a, b):
    """Return true if a and b are approximately equal"""
    return abs(a - b) < eps("XXx86XX")


def x_approx_eq__mutmut_6(a, b):
    """Return true if a and b are approximately equal"""
    return abs(a - b) < eps("X86")

x_approx_eq__mutmut_mutants : ClassVar[MutantDict] = {
'x_approx_eq__mutmut_1': x_approx_eq__mutmut_1, 
    'x_approx_eq__mutmut_2': x_approx_eq__mutmut_2, 
    'x_approx_eq__mutmut_3': x_approx_eq__mutmut_3, 
    'x_approx_eq__mutmut_4': x_approx_eq__mutmut_4, 
    'x_approx_eq__mutmut_5': x_approx_eq__mutmut_5, 
    'x_approx_eq__mutmut_6': x_approx_eq__mutmut_6
}

def approx_eq(*args, **kwargs):
    result = _mutmut_trampoline(x_approx_eq__mutmut_orig, x_approx_eq__mutmut_mutants, args, kwargs)
    return result 

approx_eq.__signature__ = _mutmut_signature(x_approx_eq__mutmut_orig)
x_approx_eq__mutmut_orig.__name__ = 'x_approx_eq'


if __name__ == "__main__":  # pragma: no cover
    print("add:", add(2, 3))
    print("div:", div(4, 2))

