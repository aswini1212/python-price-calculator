def calculate_total(price, quantity,percentage):
    total = price * quantity
    total+=total*percentage/100
    return total


def main():
    price = 100
    quantity = 2
    percentage=20
    total = calculate_total(price, quantity,percentage)
    print(f"Total amount in percentage: {total}")


main()