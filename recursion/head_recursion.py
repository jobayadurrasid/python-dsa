def display_categories(categories, index=0):
    if index == len(categories):
        return

    display_categories(categories, index + 1)

    print(categories[index])


categories = [
    "Electronics",
    "Computers",
    "Laptops",
    "Gaming Laptops"
]

display_categories(categories)