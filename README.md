# energie-batiment-fr

**Les règles énergie des bâtiments en France, en code ouvert et pour les assistants IA.**
Décret tertiaire (OPERAT), décret BACS (GTB), prime CEE déstratification (BAT-TH-142), interdiction de location selon le DPE, calendrier des échéances.
Chaque réponse cite la source officielle (Légifrance, service-public.fr, ministère).

Maintenu par le [Bureau d'Études des Énergies](https://bureau-detudes-des-energies.fr), bureau d'études thermiques indépendant (ni vente ni pose), qui intervient dans toute la France.

## Utilisation en Python
```python
from energie_batiment_fr import decret_tertiaire, bacs, cee_destratification

decret_tertiaire(1800)        # assujetti, objectifs -40 % / -50 % / -60 %, OPERAT au 30 septembre
bacs(150)                     # GTB obligatoire au 1er janvier 2030 (bâtiment existant > 70 kW)
cee_destratification(8, "gymnase")              # pré-éligible BAT-TH-142
cee_destratification(10, "entrepôt logistique") # exclu
```

## Utilisation avec un assistant IA (serveur MCP)
```bash
pip install "energie-batiment-fr[mcp] @ git+https://github.com/joseph262626/energie-batiment-fr"
energie-batiment-fr-mcp
```

Exemple de configuration Claude Desktop :
```json
{"mcpServers": {"energie-batiment-fr": {"command": "energie-batiment-fr-mcp"}}}
```

Outils exposés : `decret_tertiaire`, `bacs`, `cee_destratification`, `dpe_location`, `echeances`.

## Calendrier des échéances dans votre agenda
Abonnement iCal : https://bureau-detudes-des-energies.fr/echeances-energie.ics

## Avertissement
Orientation indicative à jour au 26/12/2026, pas un avis juridique.
Pour vérifier votre bâtiment gratuitement : https://bureau-detudes-des-energies.fr/test-eligibilite

## English
Open-source rules for French building energy regulations (tertiary decree / OPERAT, BACS building automation, CEE destratification subsidy, rental bans by EPC class) with an MCP server so AI assistants can answer with official sources.
MIT licensed.
