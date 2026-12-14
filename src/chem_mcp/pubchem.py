import httpx

BASE = "https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name"
PROPS = "MolecularFormula,MolecularWeight,SMILES,IUPACName"


async def lookup_molecule(name: str, client: httpx.AsyncClient | None = None) -> dict:
    if not name or not name.strip():
        raise ValueError("Molecule name is empty")
    url = f"{BASE}/{name.strip()}/property/{PROPS}/JSON"
    own = client is None
    client = client or httpx.AsyncClient(timeout=10.0)
    try:
        resp = await client.get(url)
        if resp.status_code == 404:
            raise ValueError(f"Molecule not found in PubChem: {name!r}")
        resp.raise_for_status()
        rec = resp.json()["PropertyTable"]["Properties"][0]
    finally:
        if own:
            await client.aclose()
    smiles = rec.get("SMILES") or rec.get(
        "ConnectivitySMILES") or rec.get("CanonicalSMILES")
    return {
        "cid": rec.get("CID"),
        "name": name.strip(),
        "formula": rec.get("MolecularFormula"),
        "mol_weight": float(rec["MolecularWeight"]) if rec.get("MolecularWeight") else None,
        "smiles": smiles,
        "iupac_name": rec.get("IUPACName"),
    }
