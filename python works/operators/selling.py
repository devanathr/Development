
purchase_price =int( input(" enter purchase price"))

profit_margin =int (input(" enter profit margin"))

GST = 8

profit = purchase_price * (profit_margin/100)

selling_price = purchase_price + GST

gst_amount =( GST/100) * selling_price

total_cost = selling_price +GST

print(total_cost)