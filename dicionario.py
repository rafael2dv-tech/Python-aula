nome = "Ana"
idade = 28
cidade = "Salvador"
profissão = "Desenvolvedora"


pessoa = {"nome" : "Ana",
          "idade": 28,
          "cidade": "Salvador",
          "profissão": "Desenvolvedora"
          }


print(pessoa)
print(pessoa["nome"])

pessoa["cidade"] = "São Paulo"
print(pessoa["cidade"])

pessoa["profissão"] = "Operadora de data center"
print(pessoa["profissão"])