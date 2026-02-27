from functions.write_file import write_file


def print_case(working_directory: str, file_path: str, content: str) -> None:
    print(f'write_file("{working_directory}", "{file_path}"):')
    print(write_file(working_directory, file_path, content))
    print()


def main() -> None:
    print_case("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    print_case("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    print_case("calculator", "/tmp/temp.txt", "this should not be allowed")


if __name__ == "__main__":
    main()