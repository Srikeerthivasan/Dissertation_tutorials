list_1 = ['History', 'Math', 'Physics', 'CompSci']
list_2 = ['Art','Education']
nums = [1,2,3,4,5]

#print(list_1)
#print(len(list_1))
#print(list_1[-2])
#print(list_1[0:2])

#list_1.append('Art')
#list_1.insert(0, 'Art')
#list_1.insert(0, list_2)
#list_1.extend(list_2)
#list_1.remove('Math')
#popped = list_1.pop()
#list_1.reverse()
#list_1.sort(reverse=True)
#sorted_list1 = sorted(list_1)
#list_str = ', '.join(list_1)
#new_list = list_str.split(', ')

#for item in list_1:
#    print(item)

#for index, item in enumerate(list_1,start=1):
#    print(index, item)

#print(popped)
#print(list_str)
#print(new_list)
#print(list_1.index('CompSci'))
#print('CompSci' in list_1)
#print(sorted_list1)
#print(min(nums))
#print(max(nums))
#print(sum(nums))

# Sets
cs_courses = {'History', 'Math', 'Physics', 'CompSci'}
art_courses = {'History', 'Math', 'Art', 'Design'}

#print(cs_courses.intersection(art_courses))
#print(cs_courses.difference(art_courses))
print(cs_courses.union(art_courses))

#print(cs_courses)


# Empty Lists
#empty_list = []
#empty_list = list()

# Empty Tuples
#empty_tuple = ()
#empty_tuple = tuple()

# Empty Sets
#empty_set = {} # This isn't right! It's a dict
#empty_set = set()
