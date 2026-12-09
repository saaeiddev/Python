import time # library ===> time
print(time.time())
print(time.localtime())
time_1 = time.localtime()
print(time_1)
print(time_1.tm_year)
print(time_1.tm_mon)
print(time_1.tm_mday)
print(time_1.tm_hour)
print(time_1.tm_min)
print(time_1.tm_sec)
print(time.ctime(1606744061))
time_2 = time.ctime(0)
print(time_2)

t = (2020, 11, 29)
print(time.mktime(2020))

