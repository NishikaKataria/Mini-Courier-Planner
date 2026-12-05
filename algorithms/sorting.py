# Merge Sort

def parcel_key(parcel):
    return (parcel["deadline"], -parcel["priority"], parcel["id"])


def merge_sort(parcels):
    if len(parcels) <= 1:
        return parcels

    mid = len(parcels) // 2

    left = merge_sort(parcels[:mid])
    right = merge_sort(parcels[mid:])

    return merge(left, right)


def merge(left, right):
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if parcel_key(left[i]) <= parcel_key(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


# Quick Sort

def quick_sort(parcels):
    if len(parcels) <= 1:
        return parcels

    pivot = parcel_key(parcels[len(parcels) // 2])

    left = []
    middle = []
    right = []

    for parcel in parcels:
        if parcel_key(parcel) < pivot:
            left.append(parcel)
        elif parcel_key(parcel) == pivot:
            middle.append(parcel)
        else:
            right.append(parcel)

    return quick_sort(left) + middle + quick_sort(right)