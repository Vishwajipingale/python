import time 
tm=input("enter your time in HH:MM format")
hour = int(tm.split(":")[0])
if(0<= hour >=12):
    print("good morning")
elif(17<=hour >=12):
    print("good afternoon")
else:
    print("good night")
