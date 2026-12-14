import asyncio

import httpx
import pytest
from chem_mcp import pubchem

PAYLOAD = {"PropertyTable": {"Properties": [{
    "CID": 2244, "MolecularFormula": "C9H8O4", "MolecularWeight": "180.16",
    "SMILES": "CC(=O)OC1=CC=CC=C1C(=O)O", "IUPACName": "2-acetyloxybenzoic acid"}]}}


def make_client(status: int, json: dict | None = None) -> httpx.AsyncClient:
    transport = httpx.MockTransport(lambda req: httpx.Response(status, json=json))
    return httpx.AsyncClient(transport=transport)


def test_lookup_ok():
    async def run():
        async with make_client(200, PAYLOAD) as c:
            return await pubchem.lookup_molecule("aspirin", client=c)
    r = asyncio.run(run())
    assert r["cid"] == 2244
    assert r["formula"] == "C9H8O4"


def test_lookup_not_found():
    async def run():
        async with make_client(404, {}) as c:
            return await pubchem.lookup_molecule("zzzz", client=c)
    with pytest.raises(ValueError, match="not found"):
        asyncio.run(run())


def test_lookup_empty_name():
    with pytest.raises(ValueError):
        asyncio.run(pubchem.lookup_molecule("  "))
