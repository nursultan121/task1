num = int(input())

def chet(n):
    if n % 2 == 0:
        return "четное"
    else:
        return "нечетно"
    
print(chet(num))