from dataHandle import load_products



products = load_products()
total_p=0

id_lengths = []
for product in products:
    product_id = product.get('id', '')
    total_p+=1
    id_lengths.append(len(product_id))

print(id_lengths)


print(f"total no of product : {total_p}")



