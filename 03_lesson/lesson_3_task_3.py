from address import Address
from mailing import Mailing

to_addr = Address (postcode="123456", city="Москва", street="Тверская", house="10", apartment="5")
from_addr = Address (postcode="654321", city="Санкт-Петербург", street="Невский", house="20", apartment="15")

# Создание экземпляра Mailing
mail_send = Mailing(
    to_address=to_addr,
    from_address=from_addr,
    cost=250,
    track="AB123456789"
)

# Форматированный вывод

print(
    f"Отправление {mail_send.track} из {mail_send.from_address.postcode}, {mail_send.from_address.city}, "
    f"{mail_send.from_address.street}, {mail_send.from_address.house} - {mail_send.from_address.apartment} "
    f"в {mail_send.to_address.postcode}, {mail_send.to_address.city}, {mail_send.to_address.street}, "
    f"{mail_send.to_address.house} - {mail_send.to_address.apartment}. Стоимость {mail_send.cost} рублей."
)