from datetime import datetime, timedelta

def calcular_montante(valor_capital, juros, meses):
    montante = valor_capital * (1 + juros) ** meses
    return montante

try:
    tipo_investimento = input("Escolha seu tipo de investimento (CDB ou LCI): ")

    if tipo_investimento == "CDB" or tipo_investimento == "LCI":
        valor_capital = float(input("Digite o valor do capital: "))
        juros = float(input("Digite a taxa de juros mensal (em %): "))
        meses = int(input("Digite o número de meses: "))

        juros = juros / 100

        data_aplicacao = datetime.now()
        data_vencimento = data_aplicacao + timedelta(days=meses * 30)

        montante = calcular_montante(valor_capital, juros, meses)

        print("\nResumo do investimento:")
        print(f"Tipo do investimento: {tipo_investimento}")
        print(f"Capital inicial: R$ {valor_capital:.2f}")
        print(f"Taxa de juros: {juros*100:.2f}%")
        print(f"Prazo: {meses} meses")
        print(f"Montante final: R$ {montante:.2f}")
        print(f"Data de aplicação: {data_aplicacao.strftime('%d/%m/%Y')}")
        print(f"Data de vencimento: {data_vencimento.strftime('%d/%m/%Y')}")

    else:
        print("Não foi possível realizar, tente novamente.")

except:
    print("Não foi possível realizar, tente novamente.")