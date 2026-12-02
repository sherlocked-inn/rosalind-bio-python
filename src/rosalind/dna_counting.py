import collections
def count_dna(sample):
    dna = {
    "A" : 0,
    "C" : 0,
    "G" : 0,
    "T" : 0,
    }
    for _ in sample:
        if _ in dna:
            dna[_] += 1
    return f"{dna['A']} {dna['C']} {dna["G"]} {dna['T']}"

# def dna_counter(sample):
#     cnt = collections.Counter(sample)
#     return f"{cnt['A']} {cnt['C']} {cnt['G']} {cnt['T']}"




if __name__ == "__main__":

    with open("rosalind_dna.txt", "r") as file:
        dataset = file.read()

    # ss = "AGCTTTTCATTCTGACTGCAACGGGCAATATGTCTCTGTGTGGATTAAAAAAAGAGTGTCTGATAGCAGC"

    print(count_dna(dataset))

    # print(count_dna(ss)) 

#check