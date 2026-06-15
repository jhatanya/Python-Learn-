
from Bio import SeqIO
file_path ="C:/Users/Tanya/OneDrive/Documents/sequence.gb"
genbank_object=SeqIO.read(file_path, 'gb')
record_id=genbank_object.id
print(record_id)

record_name=genbank_object.name
print(record_name)

record_seq=genbank_object.seq
sequence_length=len(record_seq)
print(sequence_length)

description=genbank_object.description
print(description)

annotation=genbank_object.annotations
print(annotation)


features=genbank_object.features
feature_type=[feature.type for feature in features]
feature_types=set(feature_type)
feature_types=list(feature_types)
print(feature_types)

feature_types=['tmRNA', 'tRNA', 'ncRNA', 'CDS', 'gene', 'regulatory', 'rRNA', 'source']
print(feature_types)

for feature in feature_types:
    allfeatures=[i for i in features if i.type==feature]
    number_of_features=len(allfeatures)
    print()
    
filename="C:\\Users\\Tanya\\OneDrive\\Documents\\sequence.fasta"
from Bio import SeqIO
seq_object=SeqIO.read(filename, 'fasta')
type(seq_object)

seq_id=seq_object.id
print(seq_id)

seq_name=seq_object.name
print(seq_name)

seq_description=seq_object.description
print(seq_description)

sequence=seq_object.seq
print(sequence)