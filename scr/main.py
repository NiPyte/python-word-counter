YES_NO = ["yes", "no"]


def enter_file_name() -> str:
    while True:
        file_name = input("Enter the name of the file with its format:\n")
        if file_name:
            break
        print("You entered incorrect file name. Try again.")
    return file_name


def read_file(file_name: str) -> str:
    while True:
        try:
            with open(file_name, "r") as file:
                file_content = file.read()
                return file_content
        except FileNotFoundError:
            print(f"The file with a name '{file_name}' does not exist! Choose another file.")
            file_name = enter_file_name()


def extract_words_and_count(file_content: str) -> tuple[list[str], int]:
    file_words = file_content.split()
    words_number = len(file_words)
    return file_words, words_number


def char_counter(file_words: list[str]) -> int:
    char_number = sum(len(word) for word in file_words)
    return char_number


def main() -> None:
    while True:
        file_name = enter_file_name()
        file_content = read_file(file_name)
        file_words, words_number = extract_words_and_count(file_content)
        char_number = char_counter(file_words)
        print(f"The file contains {words_number} words.\n"
              f"The file contains {char_number} characters without spaces.")
        
        while True:
            next_file = input("Do you want to count words in another file? (yes/no)\n").lower().strip()
            if next_file in YES_NO:
                break
            print("Invalid input. Please enter 'yes' or 'no'.")
        if next_file == "no":
            break
    print("Goodbye!")


if __name__ == "__main__":
    main()