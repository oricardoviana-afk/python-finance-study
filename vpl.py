def calcular_vpl(investimento_inicial, fluxos_de_caixa, taxa_desconto):
    vpl = -investimento_inicial
    for t, fluxo in enumerate(fluxos_de_caixa, start=1):
        vpl += fluxo / (1 + taxa_desconto) ** t
    return vpl

investimento = 100000
fluxos = [30000, 35000, 40000, 45000, 50000]
taxa = 0.10

resultado = calcular_vpl(investimento, fluxos, taxa)
print(f"VPL: R$ {resultado:,.2f}")