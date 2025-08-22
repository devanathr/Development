#class dict:

    #def get(key)  #return value for key

    #def pop(key)   #used to remove value

    #def keys()     #used to show key values only

    #def values()    #used to return values

    #def items()        #used to get keys and values

    #def update()

fruits ={"a":"apple","b":"banana","c":"carrot","d":"daragon_fruit"}

#print(fruits.get("de"))

#print("cherry")      -->get methord



#popped_values = fruits.pop("a")

#print(popped_values)

#print(fruits)   -->pop methord




#for k in fruits:
#    print(k)  -->keys methord

for k,v in fruits.items():
    print(k,v)

fruits.update(o="orange")

print(fruits)
