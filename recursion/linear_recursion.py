def find_user(users, target, index=0):
    if index == len(users):
        return None

    if users[index]["id"] == target:
        return users[index]

    return find_user(users, target, index + 1)


users = [
    {"id": 101, "name": "John"},
    {"id": 102, "name": "Alex"},
    {"id": 103, "name": "David"}
]

print(find_user(users, 102))