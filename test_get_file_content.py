from functions.get_file_content import get_file_content

def print_case(working_directory: str, file_path: str) -> None:
    print(f'get_files_content("{working_directory}", "{file_path}"):')
    print(get_file_content(working_directory, file_path))
    

def main() -> None:
    print_case("calculator", "lorem.txt")
    print_case(get_file_content("calculator", "main.py")))
    print_case(get_file_content("calculator", "pkg/calculator.py"))
    print_case(get_file_content("calculator", "/bin/cat"))
    print_case(get_file_content("calculator", "pkg/does_not_exist.py"))

if __name__ == "__main__":
    main()