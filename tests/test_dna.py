import pytest

from rosalind.dna_counting import count_dna, dna_counter

def test_count_dna():
    ss = "AGCTTTTCATTCTGACTGCAACGGGCAATATGTCTCTGTGTGGATTAAAAAAAGAGTGTCTGATAGCAGC"
    expected = "20 12 17 21"

    actual = count_dna(ss)
    actual_counter = dna_counter(ss)

    assert actual == expected
    

def test_compare_funcs():
    ss = "AGCTTTTCATTCTGACTGCAACGGGCAATATGTCTCTGTGTGGATTAAAAAAAGAGTGTCTGATAGCAGC"
    expected = "20 12 17 21"
    actual = count_dna(ss)
    actual_counter = dna_counter(ss)
    assert actual == actual_counter