# Lista de tuplas: (codigo, nome, garantia_meses, meses_de_uso)
produtos = [
    (1001, "Notebook", 24, 18),
    (1002, "Mouse", 12, 14),
    (1003, "Monitor", 36, 10),
    (1004, "Teclado", 12, 12),
    (1005, "Impressora", 24, 30)
]

em_garantia = 0
vencidos = 0

print("Código  Nome         Garantia  Uso  Situação")

for produto in produtos:
    codigo, nome, garantia, uso = produto

    if uso <= garantia:
        restante = garantia - uso
        print(f"{codigo}  {nome:<12} {garantia:>2} meses  {uso:>2}m  Em garantia ({restante} meses restantes)")
        em_garantia += 1
    else:
        atraso = uso - garantia
        print(f"{codigo}  {nome:<12} {garantia:>2} meses  {uso:>2}m  Garantia vencida ({atraso} meses atrás)")
        vencidos += 1

print("\n=== Resumo ===")
print(f"Total: {len(produtos)}")
print(f"Em garantia: {em_garantia}")
print(f"Vencidos: {vencidos}")