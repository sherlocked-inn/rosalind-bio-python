import collections
def count_dna(sample):
    sample = sample.strip().upper()
    dna = {
    "A" : 0,
    "C" : 0,
    "G" : 0,
    "T" : 0,
    }
    for nuc in sample:
        if nuc in dna:
            dna[nuc] += 1
    return f"{dna['A']} {dna['C']} {dna["G"]} {dna['T']}"

def dna_counter(sample):
    sample = sample.strip().upper()
    cnt = collections.Counter(sample)
    return f"{cnt['A']} {cnt['C']} {cnt['G']} {cnt['T']}"

if __name__ == "__main__":

    with open("rosalind_dna.txt", "r") as file:
        dataset = file.read()

    print(count_dna(dataset))