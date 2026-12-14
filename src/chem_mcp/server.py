import os

from mcp.server.mcpserver import MCPServer

from chem_mcp import chem, pubchem

mcp = MCPServer("chem-mcp")


@mcp.tool()
async def lookup_molecule(name: str) -> dict:
    """Find a molecule in PubChem by common or IUPAC name.
    Returns CID, formula, molecular weight, SMILES and IUPAC name."""
    return await pubchem.lookup_molecule(name)


@mcp.tool()
def calc_properties(smiles: str) -> dict:
    """Compute molecular descriptors (MW, LogP, TPSA, HBD, HBA,
    rotatable bonds) for a SMILES string using RDKit."""
    return chem.calc_properties(smiles)


@mcp.tool()
def lipinski_check(smiles: str) -> dict:
    """Check Lipinski's Rule of Five for a SMILES string.
    A molecule passes if it has at most one violation."""
    return chem.lipinski_check(smiles)


def main() -> None:
    if os.getenv("MCP_TRANSPORT", "stdio") == "streamable-http":
        mcp.run(
            transport="streamable-http",
            host=os.getenv("HOST", "127.0.0.1"),
            port=int(os.getenv("PORT", "8000")),
            stateless_http=True,
            json_response=True,
        )
    else:
        mcp.run()  # stdio


if __name__ == "__main__":
    main()
