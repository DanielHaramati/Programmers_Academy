def read_file(file_path):
    with open(file_path, "r") as file:
        content = file.read()
    return content.split()


words_dict = {}


def analyze(file_content):
    for word in file_content:
        word = word.strip().lower()
        if not word in words_dict:
            words_dict[word] = 1
            continue

        print(word)
        words_dict[word] += 1

    res = list(
        dict(sorted(words_dict.items(), key=lambda item: item[1], reverse=True)).items()
    )
    return res


def get_n_most(N, list_of_frequencies):
    for i in range(N):
        print(
            f"Word: {list_of_frequencies[i][0]}, count: {list_of_frequencies[i][1]}\n"
        )


filepath = "alice.txt"
content = read_file(file_path=filepath)
x = analyze(content)
get_n_most(5, x)
