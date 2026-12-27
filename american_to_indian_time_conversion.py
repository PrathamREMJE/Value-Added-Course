if day < 1 or hours < 0 or hours > 23 or minutes < 0 or minutes > 59:
    print([-1, -1 ,-1])
hours += 9
minutes += 30
if minutes >= 60:
    hours += minutes // 60
    minutes %= 60
if hours >= 24:
    day += hours // 24
    hours %= 24
return [day,hours,minutes]