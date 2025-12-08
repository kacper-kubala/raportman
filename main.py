import datetime


def load_history():
    print("====HISTORICAL RAPORTS====")

    try:
        with open("database.txt", "r") as database:
            for line in database:
                print(line.strip())
    except FileNotFoundError:
        print('It is your first input.')
    print('-------------------------\n')

load_history()

product_list = []
price_list = []

continue_work = True

while continue_work:
    product = input('What did you buy?')
    price = float(input('How much was it?').replace(",","."))
    product_list.append(product)
    price_list.append(price)
    print('Add another product!')

    if input('Another one?') == "stop":
        continue_work = False
def saving(price_list):
    with open("database.txt", "a") as database:
        database.write(f'On {datetime.datetime.now().strftime("%d/%m/%Y, %H:%M:%S")} you spent: {sum(price_list)} zł.\n')

saving(price_list)

prices_sum = f"Sum of today's shopping is: {sum(price_list):.2f}"

biggest_percentage = (max(price_list) / sum(price_list)) * 100


print('============================')
print(prices_sum)

for product, price in zip(product_list, price_list):
    print(f"For {product} you paid: {price:.2f}")

print(f"The most expensive product is {biggest_percentage:.2f}% of all the expenses.")