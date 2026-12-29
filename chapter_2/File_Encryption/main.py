






def open_and_translate(filepath): # opens and translates the file to binary
    if not isinstance(filepath, str):
        raise TypeError("filepath must be a string")

    with open(filepath, "rb") as file:
        while True:
            data = file.read(4096)
            if not data:
                break

            for byte in data:
                print(byte)







open_and_translate('soup.txt')
