
# Verficação de numero para saber se começa em 0 e se tem 11 digitos
# Verificando também se são apenas números inteiros e positivos
def Verif_Telefone(telefone):
    if len(telefone) != 11 or not telefone.isdigit() or telefone.startswith("0"):
        print("Telefone inválido. Deve conter 11 dígitos numéricos (incluindo o DDD do estado, sem começar com 0).")
        return False
    return True


print("----------- Cadastro de Motoboy ---------")
quantidade_motoboys_para_cadastrar = int(input("Quantos motoboys deseja cadastrar? "))

motoboys = []

# Loop para cadastrar cada motoboy
for i in range(quantidade_motoboys_para_cadastrar):
    print(f"\nMotoboy {i + 1}:")
    nome = input("Digite o nome do motoboy: ")

    # Validação e armazenamento do telefone
    while True:     
        telefone = input("Digite o telefone do motoboy (somente números): ")
        if Verif_Telefone(telefone):
            break

    dias_disponiveis = input("Digite os dias disponíveis do motoboy: ")

    motoboys.append({               
        "nome": nome,
        "telefone": telefone,
        "dias_disponiveis": dias_disponiveis
    })

# Exibindo os motoboys cadastrados
print("\n--- Motoboys Cadastrados ---")
for m in motoboys:
    print(f"Nome: {m['nome']} | Telefone: {m['telefone']} | Dias disponíveis: {m['dias_disponiveis']}")