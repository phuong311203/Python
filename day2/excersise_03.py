# Danh sách user: list tuple (user_id, name)
users = [
    ("U01", "Alice"),
    ("U02", "Bob"),
    ("U03", "Charlie"),
]

# Dict bài viết
posts = {
    "P01": {
        "title": "Hoc Python co ban",
        "author_id": "U01",
        "tags": {"python", "beginner"},
    },
    "P02": {
        "title": "Lam viec voi List va Dict",
        "author_id": "U01",
        "tags": {"python", "data-structure"},
    },
    "P03": {
        "title": "Gioi thieu HTML CSS",
        "author_id": "U02",
        "tags": {"web", "frontend"},
    },
}


# a. Tạo một dict `user_map` từ `users`, map `user_id` sang `name`
#     ```text
#         Ví dụ:
#         {
#             "U01": "Alice",
#             "U02": "Bob",
#             "U03": "Charlie",
#         }
user_map = {}

for user_id, name in users:
    user_map[user_id] = name

print(user_map)


# b. Dùng vòng lặp duyệt `posts.items()` để in ra:
#     ```text
#         [P01] Hoc Python co ban - Alice - Tags: python, beginner
#         [P02] ...
for post_id, info in posts.items():
    title = info["title"]
    author_id = info["author_id"]
    author_name = user_map[author_id]

    # tags là set, sort cho đẹp rồi join thành chuỗi
    tags_list = sorted(info["tags"])
    tags_str = ", ".join(tags_list)

    print(f"[{post_id}] {title} - {author_name} - Tags: {tags_str}")


# c. Tạo một set `all_tags` chứa toàn bộ tag xuất hiện trong mọi bài viết
#       * Hints: duyệt từng `post`, lấy `post["tags"]` (set), dùng `update()` để dồn vào `all_tags`
all_tags = set()

for post in posts.values():
    all_tags.update(post["tags"])

print(all_tags)


# Tạo một dict `tag_counter` để đếm số bài viết chứa mỗi tag
#       ```text
#         Ví dụ:
#         {
#               "python": 2,
#               "beginner": 1,
#               "data-structure": 1,
#               "web": 1,
#               "frontend": 1,
#         }
tag_counter = {}

for post in posts.values():
    for tag in post["tags"]:
        if tag not in tag_counter:
            tag_counter[tag] = 1
        else:
            tag_counter[tag] += 1

print(tag_counter)
