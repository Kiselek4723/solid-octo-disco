my_inventory = ["фонарь", "ключ", "еда"]
l=input()
if  l == "Откройся" and 'ключ' in my_inventory:
        print("Сундук открыт! Ты нашёл карту пещеры!")
else:
        print("Сундук не открылся.")