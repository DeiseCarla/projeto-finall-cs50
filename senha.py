import random
import string

def gerar_senha(tamanho=12):
    caracteres = string.ascii_letters + string.digits + string.punctuation
    senha = ''.join(random.choice(caracteres) for _ in range(tamanho))
    return senha

def main():
    try:
        tamanho = int(input("Quantos caracteres deseja na senha? "))
        if tamanho < 4:
            print("A senha deve ter pelo menos 4 caracteres.")
        else:
            print("Sua senha gerada é:", gerar_senha(tamanho))
    except ValueError:
        print("Digite um número válido.")

if __name__ == "__main__":
    main()
