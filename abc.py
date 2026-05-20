import random
num = round(random.uniform(0, 101), 1)
nome = input("Digite o seu nome: ")
if nome == "Breno Minetto":
    chance = 10000
else:
    chance = num
print("A sua porcentagem de gay é: ", chance, "%")
if chance > 90 and chance != 100 and chance != 10000 :
    print("Você é um gayzão")
elif chance == 100:
    print("Você não é um gayzão, você é O GAYZÃO. Breno Minetto está orgulhoso")
else:
    if chance <=  90 and chance > 50:
        print("Gay temperado")
    elif chance > 20 and chance <= 50: 
        print("Aprendiz de gay")
    else:
        if chance > 5 and chance <= 20:
            print("Hetero temperadinho")
        elif chance < 5 and chance != 0:
            print("Super Xandão")
        else:
            if chance == 0:
                print("Macho alfa, farmador de aura") 
            elif chance == 10000:
                print("Você não é gay, você é o Breno Minetto")