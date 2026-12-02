def main():
    description = "Compra de en tienda, 1 refresco y 2 bolsas de papas"
    precio_refresco = 5.0
    precio_papas = 7.6

    raw_total = precio_refresco + precio_papas

    tax = raw_total * 0.19
    total = raw_total + tax

    print(
        f"factura: {description}, total bruto: {raw_total}, impuesto: {tax}, total: {total}"
    )
