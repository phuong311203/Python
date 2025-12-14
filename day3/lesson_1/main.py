from __future__ import annotations

from file_utils import read_file_content, count_word_frequency


def main() -> None:
    filename = input("Nhập tên file cần phân tích: ").strip()

    try:
        content = read_file_content(filename)
        freq = count_word_frequency(content)

        total_words = sum(freq.values())

        # sort theo số lần giảm dần, nếu bằng nhau sort theo từ (để ổn định)
        top10 = sorted(freq.items(), key=lambda kv: (-kv[1], kv[0]))[:10]

        print(f"Tổng số từ: {total_words}")
        print("Top 10 từ xuất hiện nhiều nhất:")
        for word, count in top10:
            print(f"- {word}: {count}")

    except FileNotFoundError:
        print("File không tồn tại")
    except Exception as e:
        print(f"Có lỗi xảy ra: {e}")


if __name__ == "__main__":
    main()
