text ="python is simple and easy to use python is user friendly"

words=text.split(" ") #to split using space

wc={} #empty

for w in words:

    if w in wc: #"hello" in wc
        wc[w]+=1
    else:
        wc[w]=1
print(wc)


#method 1
#srt_wc=sorted(wc,reverse=True,key=wc.get)

#print(srt_wc)


#method 2

max_value=max(wc.values())

for k,v in wc.items():
    if v==max_value:
        print(k,v)
