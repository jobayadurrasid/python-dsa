array = [ 7, 12, 9, 11, 3]

def selection_sort(data):
    if isinstance(data, list):
        length = len(data)
        for i in range(length):
            min_idx = i
            for j in range(i+1,length):
                if data[min_idx]>data[j]:
                    print(data[min_idx])
                    min_idx = j
            min_value = data.pop(min_idx)
            data.insert(i,min_value)

    return data


print(selection_sort(array))
