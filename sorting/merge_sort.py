nums = [3, 4, 7, 1, 8, 2, 5, 9, 1]

def merge(nums, low, mid, high):
    temp = []
    left = low
    right = mid + 1

    while left <= mid and right <= high:
        if nums[left] <= nums[right]:
            temp.append(nums[left])
            left += 1
        else:
            temp.append(nums[right])
            right += 1
        print("********** Merge to Temp **********")
        print(temp)

    while left <= mid:
        temp.append(nums[left])
        left += 1
        print("********** Merge to Temp **********")
        print(temp)

    while right <= high:
        temp.append(nums[right])
        right += 1
        print("********** Merge to Temp **********")
        print(temp)

    nums[low:high + 1] = temp   # copy back



def mergeSort(nums, low, high):
    if low >= high:  # base condition
        return

    mid = (low + high) // 2
    print("Dividing:", nums[low:high + 1])

    mergeSort(nums, low, mid)
    mergeSort(nums, mid + 1, high)
    merge(nums,low, mid, high)
    merge(nums, low, mid, high)
    return nums

print(mergeSort(nums, 0, len(nums) - 1))
