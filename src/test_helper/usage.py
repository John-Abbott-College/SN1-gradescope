import ast
import inspect


def get_method_name(node):
    """
    Helper to reconstruct strings like 'visualizer.plot_point' or 'plot_point'.
    """
    if isinstance(node, ast.Name):
        return node.id
    elif isinstance(node, ast.Attribute):
        return f"{get_method_name(node.value)}.{node.attr}"
    
    return None


def assert_function_invokes_other(test_case, method, count_needed, other_fn_name, or_more=False, verbose=False):
    """
    Checks whether a given function calls another function a certain number of times. Assertion fails
    depending on whether the function should or should not call said function.
    """
    source_code = inspect.getsource(method)
    tree = ast.parse(source_code)

    count = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            call_str = get_method_name(node.func)
            
            # Matches either full 'visualizer.plot_point' or just 'plot_point'
            if call_str == other_fn_name or (call_str and call_str.endswith(f".{other_fn_name}")):
                if count_needed > 0:
                    count += 1
                else:
                    test_case.fail(f"❌ {method.__name__}() should not be calling {other_fn_name}()")     

    if (count != count_needed):
        if (not or_more or count < count_needed):            
            # if we got here then it means we missed calling something
            test_case.fail(f"❌ {method.__name__} called {other_fn_name}() {count} times instead of {count_needed}.")

    # if we got here then all is good: we were not supposed to call and we didn't
    print(f"✅ {method.__name__}() called {other_fn_name}() {count} times as expected.")

def assert_function_dependency(test_case, method, should_call, other_fn_name,verbose=False):
    assert_function_invokes_other(test_case, method, 1 if should_call else 0, other_fn_name, verbose)


def assert_function_uses_for(test_case, method):
    tree = ast.parse(inspect.getsource(method))
    test_case.assertTrue(any(isinstance(node, ast.For) for node in ast.walk(tree)), f"{method.__name__} must use a for loop.")