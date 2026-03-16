def running_sum(arr):

    total = 0

    for x in arr:
        if x > 5:
            total += x
            yield total


arr = [1,7,11,5,9,8,2,10,3]

rsum = running_sum(arr);
next(rsum)

for r_sums in running_sum(arr):
    print(r_sums)