def check_age(age):
    try:
        assert age >= 18
        print("Ви можете використовувати цей сервіс")
    except:
        print("Вам має бути 18 років або більше")

check_age(20)
