
def invoice(client_name, amount, tax):
    total = amount + (amount * tax)
    return f"invoice for client {client_name} is {total} with tax rate of {tax*100}%"

print(invoice("John Doe", 100, 0.1))
print(invoice("Jane Smith", 200, 0.2))
print(invoice("Alice Johnson", 150, 0.15))

def make_invoice(client_name, amount, tax):
    total = amount + (amount * tax)
    return f"Invoice for client {client_name} is {total} with tax rate of {tax*100}%"

result1 = make_invoice("John Doe", 100, 0.1)
result2 = make_invoice("Jane Smith", 200, 0.2)
result3 = make_invoice("Alice Johnson", 150, 0.15)



