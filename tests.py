from functions.run_python_file import run_python_file

def run():
    print("Testing run_python_file...\n")

    # 1) Just run main.py
    result1 = run_python_file("Calculator", "main.py")
    print('run_python_file("Calculator", "main.py")')
    print(result1)
    print()

    # 2) Run with args
    result2 = run_python_file("Calculator", "main.py", ["3 + 5"])
    print('run_python_file("Calculator", "main.py", ["3 + 5"])')
    print(result2)
    print()

    # 3) Run tests.py
    result3 = run_python_file("Calculator", "tests.py")
    print('run_python_file("Calculator", "tests.py")')
    print(result3)
    print()

    # 4) Invalid path (traversal attempt)
    result4 = run_python_file("Calculator", "../main.py")
    print('run_python_file("Calculator", "../main.py")')
    print(result4)
    print()

    # 5) Non-existent file
    result5 = run_python_file("Calculator", "nonexistent.py")
    print('run_python_file("Calculator", "nonexistent.py")')
    print(result5)
    print()

if __name__ == "__main__":
    run()
