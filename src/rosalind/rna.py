def rna(sample):
    if sample.isascii():
        return sample.upper().replace("T", "U")

if __name__ == "__main__":

    with open("rosalind_rna.txt", "r") as file:
        ss = file.read()
        print(rna(ss))
