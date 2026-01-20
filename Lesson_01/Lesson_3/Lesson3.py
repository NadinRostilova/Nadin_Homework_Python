from user import User
from card import Card

alex = User("Alex") #экземпляр
#mark = User("Mark") #экземпляр
#marta = User("Marta") #экземпляр

alex.sayName()
#alex.sayAge() #в скрипте уже был запрос на выведение возраста
alex.setAge(33) #создали запрос на изменение возраста
alex.sayAge() #создали запрос на проверку изменения возраста


card = Card("1234 5678 8765 4321", "03/28", "Alex F")

alex.addCard(card) 
alex.getCard().pay(1000) #пользователь оплачивает карточкой из своего класса
