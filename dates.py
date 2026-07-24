import datetime as d

#creation using date constructor()

datex = d.datetime(2004,12,2)
print(datex)

datenow = d.datetime.now()
print(datenow)

bday = datenow-datex


#1 yr 365

age = bday/365

print(age)  #however ans says 21 days instead of 21 years

#alternative access dates only using %y
print("\nAlternative..")
da = datex.strftime("%y")
print(da)

db = datenow.strftime("%y")
print(db)

#da and db are string type so typecasting to int
agge = int(db) - int(da)
print(f"Age is the boy is {agge}")

#strftime :-> takes one parameter returns a formatted date string

#contains several legal format codes like %y for date string only
#%A for weekday,%m for month no (0-12) and so on

