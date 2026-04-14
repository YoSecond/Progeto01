Va_inic = float(input('digite o valor do investimento inicial: '))
ap_a = Va_inic
ap_b = Va_inic
tx_a = 1.4
tx_b = 1.5
mes = 1
while mes <= 224:
    ap_a = ap_a * (1 + tx_a / 100)
    ap_b = ap_b * (1 + tx_b / 100)
    mes = mes +1
imposto = (ap_a - Va_inic) * 0.15
liq_b = ap_b - imposto
liq_a = ap_a -imposto
if liq_b > ap_a:
    print(f'a aplicação B foi maior, o lucro foi de, {ap_b - liq_b:.2f}')
else:
    print(f"a aplicaçao A foi maior, o lucro foi de, {ap_a - liq_a:.2f}")