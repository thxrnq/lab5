import random
# -----1 задание--------
print("задание 1, количество вхождений")
while True:
    S = input("введите строку S: ")
    S0 = input("введите строку S0: ")
    if len(S0) > 0 and len(S0) <= len(S):
        break
    print("S0 не должна быть пустой или длиннее S, повторите ввод:")
count = 0
for i in range(len(S) - len(S0) + 1):
    j = 0
    while j < len(S0) and S[i + j] == S0[j]:
        j += 1
    if j == len(S0):
        count += 1
print("количество вхождений ", count)
# ------2 задание---------
print("задание 2, перестановка букв в словах")
while True:
    text = input("введите текст: ")
    if len(text) > 0:
        break
    print("пустая строка, повторите ввод:")
result = ""
i = 0
while i < len(text):
    if text[i] == " ":
        result += " "
        i += 1
    else:
        j = i
        while j < len(text) and text[j] != " ":
            j += 1
        result += text[j - 1]
        for k in range(i, j - 1):
            result += text[k]
        i = j
print("исходный текст:", text)
print("измененный текст:", result)
# -----3 задание-------