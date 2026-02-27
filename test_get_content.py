from functions.get_file_content import get_file_content

def print_case(working_directory: str, file_path: str) -> None:
    print(f'get_files_content("{working_directory}", "{file_path}"):')
    print(get_file_content(working_directory, file_path))
    print()


def main() -> None:
    print_case("calculator", "lorem.txt")

if __name__ == "__main__":
    main()