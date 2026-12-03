array = [7, 12, 9, 11, 3]

def bubble_sort(data):
    if isinstance(data, list):
        length = len(data)
        for i in range(length-1):
            for j in range(length-i-1):
                if data[j]>data[j+1]:
                    data[j],data[j+1] = data[j+1],data[j]
        return data


print(bubble_sort(array))
