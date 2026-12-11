def read_file():
    file_path = input("Enter file path: ")

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()
            return content

    except FileNotFoundError:
        print("File not found!")

    except Exception as error:
        print(f"An error occurred: {error}")

    return None