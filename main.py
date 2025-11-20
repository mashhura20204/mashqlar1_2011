def get_length(lst):
    if len(lst) == 0:
        return "Ro'yxat bo'sh"
    return len(lst)


numbers = [10, 20, 30, 40, 50]
natija1 = get_length(numbers)
print("numbers ro'yxati natijasi:", natija1)


other_list = [1, 2, 3]
natija2 = get_length(other_list)
print("other_list ro'yxati natijasi:", natija2)


##############################################%$$$
def add_element(lst, element):
    if element in lst:
        return "Element mavjud"
    lst.append(element)
    lst.sort()
    return lst
fruits = ['apple', 'banana', 'cherry']

natija = add_element(fruits, 'kiwi')
print("Natija:", natija)
############################################
def sum_list(lst):
    return sum(lst)


def average_list(lst):
    if len(lst) == 0:
        return 0
    return sum(lst) / len(lst)


def above_average(lst):
    avg = average_list(lst)

    return [x for x in lst if x > avg]

scores = [85, 90, 78, 92, 88]

total = sum_list(scores)
avg = average_list(scores)
above = above_average(scores)

print("Yig'indi:", total)
print("O'rtacha:", avg)
print("O'rtachadan yuqori ballar:", above)
