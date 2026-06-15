
#define the legth of the sequence 
length = 10
bases = ['A', 'T', 'C', 'G']
# create a random sequence of the defined length
from random import choice
#creating an empty string
sequence =''
# randomly select bases and add them to the sequence
for i in range(length):
    base=choice(bases)
    sequence+=base
print(sequence)
sequence=[choice(bases) for i in range(length)]
print(sequence)
sequence= '' .join(sequence)
# create an empty list
sequence =''

while len(sequence)!=10:
    base=choice(bases)
    sequence+=base
print(sequence)

# import random import choice
# create a function to generate a sequence
def generate_sequence(length=10):
    bases=['A','G','C','T']
    sequence=[choice(bases) for i in range(length)]
    sequence='' .join(sequence)
    return sequence

from Bio import SeqIO
file_path = '/Daksh-Personal/Documents/sequence.gb'
genbank_object=SeqIO.read(file_path, 'gb')
record_id=genbank_object.id
print(record_id)