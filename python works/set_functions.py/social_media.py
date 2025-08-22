sachine_friends=["rahul","kohili","raina","dhoni","yuvi"]

dhoni_friends =["rahul","raina","yuvi","sachine","zaheer"]

#display all users

all_usees =set(sachine_friends).union(dhoni_friends)

print(all_usees)

#display sachine unique frnds

sachine_unique = set(sachine_friends).difference(dhoni_friends)

print(sachine_unique)

mutual_friends = set(sachine_friends).intersection(dhoni_friends)

print(len(mutual_friends))

