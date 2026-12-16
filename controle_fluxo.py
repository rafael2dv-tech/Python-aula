# Recebe a temperatura da máquina (convertida para número decimal/inteiro)
temperatura = float(input("Digite a temperatura atual da máquina (°C): "))

# Verifica se a temperatura atingiu ou ultrapassou 80 °C
if temperatura >= 80:
    print("ALERTA: temperatura elevada!")
else:
    print("Temperatura normal.")



# Recebe a temperatura inicial da máquina
temperatura = float(input("Digite a temperatura inicial da máquina (°C): "))

# Enquanto a temperatura for menor que 80 °C, o ciclo continua
while temperatura < 80:
    print("Monitorando equipamento...")
    temperatura += 5  # Aumenta a temperatura em 5 °C a cada ciclo

# Quando sai do loop (temperatura >= 80), exibe o alerta
print("ALERTA: temperatura elevada!")
