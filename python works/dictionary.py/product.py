product ={"code":"shull123","color"
          :"black","title":"linen_shirt","price":1200,}

if "offer" in product:

    product["offer"]+=1000

else:
    product["offer"]=500

print(product["offer"])

print(product)