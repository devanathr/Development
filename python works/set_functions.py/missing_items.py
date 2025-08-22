ware_house = {"laptop","mouse","adapter","mic","speaker","projector","keyboard"}

actual_items ={"laptop","mouse","keyboard"}

#misimg item

missing_item = ware_house.difference(actual_items)

print(missing_item)