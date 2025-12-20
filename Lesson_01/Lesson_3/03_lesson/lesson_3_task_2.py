from smartphone import Smartphone

catalog = [
    Smartphone("Apple", "iPhone 13", "+7-123-456-7890"),
    Smartphone("Samsung", "Galaxy S21", "+7-987-654-3210"),
    Smartphone("Xiaomi", "Redmi Note 10", "+7-555-555-5555"),
    Smartphone("Google", "Pixel 6", "+7-222-333-4444"),
    Smartphone("Sony", "Xperia 5", "+7-888-999-0000"),
]


for phone in catalog:
    print(phone)