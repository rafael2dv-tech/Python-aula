#print(3 + 2 * 7)
#print((3 + 2) * 7)
#print(3 + 2 + 7 - 10 / 2)


#declare uma função chamada somar, que recebe dois numeros e retorna a soma deles:
def somar(numero1, numero2):
    soma = numero1 + numero2
    return soma 

soma = somar(2, 5)
print(soma)

def comprimentar(mensagem):
    return mensagem

resultado = comprimentar("Olá mundo!")
resultado2 = comprimentar("Aula de Python")
print(resultado)
print(resultado2)

#if 10 == 10:
#       print("entrou no if!"")


#crie uma função que recebe dois numeros e o primeiro sera multiplicado pelo segundo numero:
def multiplicar(numero1, numero2):
    resultado = numero1 * numero2
    return resultado

resultado = multiplicar(10,20)
print(resultado)
