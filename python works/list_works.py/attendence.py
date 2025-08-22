attendance = ["H","P","P","P","P","L","H","H","P","P","P","P","L","H"] 

#p-present
#h-holiday
#l-leave

#company_total_workingdays

#total leaves

working_days=0

for a in attendance:
    if a!="H":
        working_days+=1

print(working_days)

total_leave =0

for a in attendance:
    if a=="L":

        total_leave+=1
print(total_leave)

