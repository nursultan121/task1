num = int(input())

def a18(age):
    if age >= 18:
        return "Доступ разрешен"
    else:
        return "Маловат еще"
    
print(a18(num))