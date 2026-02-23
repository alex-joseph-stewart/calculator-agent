from functions.get_files_info import get_files_info


def print_case(working_directory: str, directory: str) -> None:
    print(f'get_files_info("{working_directory}", "{directory}"):')
    print(get_files_info(working_directory, directory))
    print()


def main() -> None:
    print_case("calculator", ".")
    print_case("calculator", "pkg")
    print_case("calculator", "/bin")
    print_case("calculator", "../")


if __name__ == "__main__":
    main()
