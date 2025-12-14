def read_file_content(filename: str) -> str:
    """
    Đọc toàn bộ nội dung file và trả về dạng chuỗi.
    Không xử lý exception ở đây để main.py quyết định cách báo lỗi.
    """
    with open(filename, "r", encoding="utf-8") as f:
        return f.read()


def count_word_frequency(text: str) -> dict[str, int]:
    """
    Chuẩn hóa text:
    - lowercase
    - bỏ dấu câu cơ bản: . , ; : ? ! ( ) [ ]
    Sau đó tách theo khoảng trắng và đếm tần suất từ.
    """
    text = text.lower()

    for ch in ".,;:?!()[]":
        text = text.replace(ch, " ")

    words = text.split()  # split() tự xử lý nhiều khoảng trắng
    freq: dict[str, int] = {}

    for w in words:
        freq[w] = freq.get(w, 0) + 1

    return freq
