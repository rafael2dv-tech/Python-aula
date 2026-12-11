
print("Bem-vindo(a)! Vamos fazer uma entrevista rápida.\n")

# Coletando informações do usuário
nome = input("Qual é o seu nome? ")
area = input("Qual área você quer aprender? ")
disponibilidade = input("Qual sua disponibilidade (manhã/tarde/noite)? ")
nivel = input("Qual seu nível (iniciante/intermediário/avançado)? ")

# Exibindo o resumo
print("\n=============================")
print("RESUMO DA ENTREVISTA")
print("-----------------------------")
print("Nome:", nome)
print("Área de interesse:", area)
print("Disponibilidade:", disponibilidade)
print("Nível:", nivel)
print("=============================")

print(f"Obrigado(a), {nome}! Em breve entraremos em contato.")
