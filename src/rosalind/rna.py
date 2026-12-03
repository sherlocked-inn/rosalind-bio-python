def rna(sample):
    clean = sample.strip().upper()
    if not set(clean) <= {"A","C","G","T"}:
        raise ValueError("Invalid DNA sequence!")
    return clean.replace("T", "U")

if __name__ == "__main__":

    with open("rosalind_rna.txt", "r") as file:
        ss = file.read()
        print(rna(ss))
