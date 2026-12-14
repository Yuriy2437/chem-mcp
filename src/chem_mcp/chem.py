from rdkit import Chem
from rdkit.Chem import Descriptors, Crippen, Lipinski, rdMolDescriptors


def parse_smiles(smiles: str) -> Chem.Mol:
    if not smiles or not smiles.strip():
        raise ValueError("SMILES is empty")
    mol = Chem.MolFromSmiles(smiles.strip())
    if mol is None:
        raise ValueError(f"Invalid SMILES: {smiles!r}")
    return mol


def calc_properties(smiles: str) -> dict:
    mol = parse_smiles(smiles)
    return {
        "smiles": Chem.MolToSmiles(mol),
        "formula": rdMolDescriptors.CalcMolFormula(mol),
        "mol_weight": round(Descriptors.MolWt(mol), 3),
        "logp": round(Crippen.MolLogP(mol), 3),
        "tpsa": round(rdMolDescriptors.CalcTPSA(mol), 3),
        "h_bond_donors": Lipinski.NumHDonors(mol),
        "h_bond_acceptors": Lipinski.NumHAcceptors(mol),
        "rotatable_bonds": Lipinski.NumRotatableBonds(mol),
        "heavy_atoms": mol.GetNumHeavyAtoms(),
    }


def lipinski_check(smiles: str) -> dict:
    p = calc_properties(smiles)
    rules = {
        "mol_weight <= 500": p["mol_weight"] <= 500,
        "logp <= 5": p["logp"] <= 5,
        "h_bond_donors <= 5": p["h_bond_donors"] <= 5,
        "h_bond_acceptors <= 10": p["h_bond_acceptors"] <= 10,
    }
    violations = sum(1 for ok in rules.values() if not ok)
    return {
        "smiles": p["smiles"],
        "rules": rules,
        "violations": violations,
        "passes": violations <= 1,
    }
