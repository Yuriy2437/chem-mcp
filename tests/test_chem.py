import pytest
from chem_mcp import chem

ASPIRIN = "CC(=O)OC1=CC=CC=C1C(=O)O"


def test_aspirin_properties():
    p = chem.calc_properties(ASPIRIN)
    assert p["formula"] == "C9H8O4"
    assert p["mol_weight"] == pytest.approx(180.159, abs=0.01)
    assert p["h_bond_donors"] == 1


def test_aspirin_passes_lipinski():
    r = chem.lipinski_check(ASPIRIN)
    assert r["violations"] == 0
    assert r["passes"] is True


def test_big_molecule_fails_lipinski():
    smiles = "OCC" + "OCC" * 25 + "O"
    r = chem.lipinski_check(smiles)
    assert r["passes"] is False


@pytest.mark.parametrize("bad", ["", "   ", "not_a_smiles", "C(C"])
def test_invalid_smiles(bad):
    with pytest.raises(ValueError):
        chem.calc_properties(bad)
