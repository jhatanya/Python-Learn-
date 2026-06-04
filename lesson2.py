mylist=['A', 'T', 'G', 'C']
# create an empty list
empty_list = []
subsequences=["TTA", "GCTAAG", 'GATTA']
string = "ATCGA"
stringtolist =list(string)
print(stringtolist)
number_of_items=len(mylist)
print(number_of_items)
mylist.append("GTA")
print(mylist)
#indexing and slicing
#firs element of a list
print(mylist[0])
print(mylist[0:3])
mylist.sort()
print(mylist)
mylist.reverse()
print(mylist)
#insert
mylist.insert(0, "TTA")
print(mylist)
#delete items from a list
del mylist[0]
print(mylist)
del mylist[0:3]
print(mylist)
DNA = "ATCTAGAGGATATAC"
DNA[::-1]
print(DNA[::-1])
Reverse_DNA = DNA[::-1]
print(Reverse_DNA)
DNA2=['A', 'T', 'C', 'T', 'A', 'G', 'A', 'G', 'G', 'A', 'T', 'A', 'T', 'A', 'C']
forward_sequences='' .join(DNA2)
print(forward_sequences)
DNA2=['A', 'T', 'C', 'T', 'A', 'G', 'A', 'G', 'G', 'A', 'T', 'A', 'T', 'A', 'C']
reverse_sequences='' .join(DNA2[::-1])
print(reverse_sequences)
print(''.join(DNA2))
print(reverse_sequences)
DNA2=['A', 'T', 'C', 'T', 'A', 'G', 'A', 'G', 'G', 'A', 'T', 'A', 'T', 'A', 'C']
sequence_copy=[]
sequence_copy.extend(DNA2)
print(sequence_copy)
sequence_copy.reverse()
print(sequence_copy)