arr = [1,2,3,4,5,6]
r = 3
n = len(arr)
r = r % n
if r == 0:
    print(arr)
temp_arr = arr[n-r:]
rem_arr = arr[:n-r]
print(temp_arr + rem_arr)