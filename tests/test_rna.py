import pytest
from rosalind.rna import rna



def test_rna():
    inp = "GATGGAACTTGACTACGTAAATT"
    expected = "GAUGGAACUUGACUACGUAAAUU"

    assert rna(inp) == expected

    