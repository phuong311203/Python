def read_file_content(filename: str) -> str:
    with open(filename, "r", encoding="utf-8") as f:
        return f.read()


def count_word_frequency(text: str) -> dict[str, int]:
    text = text.lower()

    for ch in ".,;:?!()[]":
        text = text.replace(ch, " ")

    words = text.split()  
    freq: dict[str, int] = {}

    for w in words:
        freq[w] = freq.get(w, 0) + 1

    return freq
