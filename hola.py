from time import sleep
import os

while True:
    print("Olá Git e Github!")
    n = input("Digite um número: ")
    if n.isdigit() and int(n) > 0:
        n = int(n)
        if n <= 50:
            for i in range(0, n):
                print("Você é bem sortudinho mesmo. rsrs")
                sleep(1)
        else:
            for i in range(0, n):
                print("Você é bem sortudinho mesmo. rsrs")
                sleep(0.01)
    else:
        print("Você é um vacilão.")
    n = input()
    os.system('clear')
