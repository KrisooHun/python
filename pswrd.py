def is_correct_pwd(password: str) -> bool:
    chars = "qwertzuiopőúöüóasdfghjkkléáűíyxcvbnm"
    upperChars = []
    upperChars = chars.upper()
    number = 123456789
    numb = 0

    wrong = "@&#! "
    if len(password) < 8:
        return False

    
    lowerC, upperC = 0, 0
    
    for c in password:
        if c in chars:
            lowerC += 1
        if c in upperChars:
            upperC += 1
        if c in str(numb):
            numb += 1



    
    if lowerC < 1 or upperC < 1 and numb < 2:
        return False
    
    i = 0  
    while len(password) > i and password[i] not in wrong and numb < 2:
        i += 1
    
   
    return i == len(password), paswd_list

password = " "
paswd_list = []
while password != "" and password != False:
    password = input("Adjon meg kódokat: ")
    f = is_correct_pwd(password)
    paswd_list.append(password)

print(", ".join(paswd_list))
#print(is_correct_pwd("adfgf@45896"))
#print(is_correct_pwd("Asdfsdfdsagg"))
#print(is_correct_pwd("AlmaAlma1"))