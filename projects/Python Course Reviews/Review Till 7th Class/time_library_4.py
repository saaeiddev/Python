import time
seconds = time.time()
print("Seconds since epoch =", seconds)	



seconds = 1545925769.9618232
local_time = time.ctime(seconds)
print("Local time:", local_time)

result = time.gmtime(1545925769)
print("result:", result)
print("\nyear:", result.tm_year)
print("tm_hour:", result.tm_hour)