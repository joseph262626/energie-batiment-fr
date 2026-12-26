"""Serveur MCP : expose les règles aux assistants IA (Claude Desktop, ChatGPT connecteurs, Cursor...).
Lancer : pip install "energie-batiment-fr[mcp]" puis `energie-batiment-fr-mcp`."""
from mcp.server.fastmcp import FastMCP
from . import regles

mcp = FastMCP("energie-batiment-fr")

@mcp.tool()
def decret_tertiaire(surface_m2: float, usage_tertiaire: bool = True) -> dict:
    """Le bâtiment est-il assujetti au décret tertiaire ? Objectifs et déclaration OPERAT."""
    return regles.decret_tertiaire(surface_m2, usage_tertiaire)

@mcp.tool()
def bacs(puissance_kw: float, batiment_existant: bool = True) -> dict:
    """Obligation de GTB (décret BACS) selon la puissance de chauffage/climatisation."""
    return regles.bacs(puissance_kw, batiment_existant)

@mcp.tool()
def cee_destratification(hauteur_m: float, type_local: str, temperature_consigne_c: float | None = None) -> dict:
    """Pré-éligibilité à la prime CEE déstratification (BAT-TH-142)."""
    return regles.cee_destratification(hauteur_m, type_local, temperature_consigne_c)

@mcp.tool()
def dpe_location(classe: str) -> dict:
    """Date d'interdiction de location selon la classe DPE (G, F, E)."""
    return regles.dpe_location(classe)

@mcp.tool()
def echeances() -> list:
    """Prochaines échéances réglementaires énergie des bâtiments en France."""
    return regles.echeances()

def main():
    mcp.run()

if __name__ == "__main__":
    main()
