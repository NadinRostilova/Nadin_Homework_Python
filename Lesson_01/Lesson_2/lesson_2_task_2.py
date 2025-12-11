def is_year_leap(year):
    return year % 4 == 0


year = 2020  # Можно заменить на любой другой год
result = is_year_leap(year)

print(f"год {year}: {result}")


year = 2021  # Можно заменить на любой другой год
result = is_year_leap(year)

print(f"год {year}: {result}")