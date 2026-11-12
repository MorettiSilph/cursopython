salarios = [2500, 1200, 1230, 1500, 2000]

salarios_novos = sorted(salarios)

salarios_novos.remove(salarios_novos[0])  # Remove o menor salário
salarios_novos.remove(salarios_novos[-1])

# media_salarial = sum(salarios_novos) / len(salarios_novos) -- Calcula a média dos salários restantes

media_salarial = 0
for salario in salarios_novos:
    media_salarial += salario

print(media_salarial / len(salarios_novos))  # Calcula a média dos salários restantes