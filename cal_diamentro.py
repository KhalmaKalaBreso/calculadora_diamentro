diametro_qualquer = float(input("Digite o valor do diametro do circulo em km: "))
raio = diametro_qualquer / 2
Pi = 3.14159
valor_diametro = Pi * (raio ** 2)

print(f"A area da superficie de um circulo com o diametro de {diametro_qualquer} km e aproximadamente {valor_diametro:.2f} km².")