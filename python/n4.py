import time
t = time.strftime('%H,%M,%S')
hour=int(time.strftime('%H'))
print(hour)

if hour < 12:
    print("Goog Moring")
elif hour < 18:
    print("Good Eveninig")
else:
    print("Good Night")