fridge = {
    "butter": "a dairy product with high butterfat content",
    "eggs": "an animal product rich in protein",
    "cheese": "a dairy product made from curdled milk",
    "apple": "a sweet fruit",
    "sausage": "a processed meat product",
}
product = input()

if product in fridge:
    print(f"{product} is {fridge[product]}")
else:
    print(f"{product} wasn't found in the fridge")