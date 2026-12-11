def linear_search(num_list,num_to_find):
    for index,number in enumerate(num_list):
        if number== num_to_find:
            return index
    return -1
def binary_search(num_list,num_to_find):
    start_index= 0
    end_index= len(num_list)-1
    mid_index=0

    while start_index<=end_index:
        mid_index = (start_index + end_index )// 2
        mid_number=num_list[mid_index]
        if mid_number==num_to_find:
            return mid_index
        if num_to_find<mid_number:
            end_index=mid_index-1
        else:
            start_index=mid_index+1
    return -1

def binary_search_recursive(num_list,num_to_find,start_idx,end_idx):
    if start_idx>end_idx:
        return []
    mid_idx= (start_idx + end_idx)//2
    mid_num = num_list[mid_idx]
    if mid_idx>=len(num_list) or mid_idx<0:
        return []

    if mid_num == num_to_find:
        return mid_idx

    if mid_num>num_to_find:
        end_idx=mid_idx-1
    else:
        start_idx=mid_idx+1

    return binary_search_recursive(num_list,num_to_find,start_idx,end_idx)

def number_of_occurences(num_list,num_to_find):
    idx = binary_search_recursive(num_list,num_to_find,0,len(num_list)-1)

    indeces=[idx]

    i = idx-1
    while i>=0:
        if num_list[i]==num_to_find:
            indeces.append(i)
        else:
            break
        i=i-1
    i=idx+1
    while i<len(num_list):
        if num_list[i]==num_to_find:
            indeces.append(i)
        else:
            break
        i=i+1
    return sorted(indeces)
if __name__ =='__main__':
    numbers = [1, 4, 6, 9, 11, 15, 15, 15, 17, 21, 34, 34, 56]
    number_to_find = 15
    print("found Number using linear search and number is at :",linear_search(numbers,number_to_find))
    print("found Number using binary search and number is at :",binary_search(numbers, number_to_find))
    print("found Number using binary search recursive and number is at :", number_of_occurences(numbers, number_to_find))

