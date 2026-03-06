from functions.run_python_file import run_python_file

def print_case(working_directory, file_path, args=None):
    print(f'run_python_file("{working_directory}", "{file_path}"):')
    print(run_python_file(working_directory, file_path))

def main():
    print_case("calculator", "main.py")
    print_case("calculator", "main.py", ["3 + 5"])
    print_case("calculator", "tests.py")
    print_case("calculator", "../main.py")
    print_case("calculator", "nonexistent.py")
    print_case("calculator", "lorem.txt")

if __name__ == "__main__":
    main()    