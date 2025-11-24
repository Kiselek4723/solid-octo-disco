def  pull_lever(lever_number):
    match(lever_number):
        case 1:
            print("Щелчок")
        case 2:
            print("Скрип")
        case 3:
            print("Грохот")
        case _:
            print("Ничего не произошло")
print(pull_lever(2),pull_lever(1), pull_lever(3))