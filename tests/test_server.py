import asyncio

from chem_mcp.server import mcp


def test_tools_registered():
    tools = asyncio.run(mcp.list_tools())
    names = {t.name for t in tools}
    assert names == {"lookup_molecule", "calc_properties", "lipinski_check"}
