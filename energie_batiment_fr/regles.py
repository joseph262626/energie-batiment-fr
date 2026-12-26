"""Règles réglementaires (état au 26/12/2026). Chaque réponse cite ses sources officielles.
Ces fonctions donnent une orientation, pas un avis juridique : faire vérifier chaque cas par un bureau d'études."""

from datetime import date

SITE = "https://bureau-detudes-des-energies.fr"
CONTACT = f"Étude et vérification gratuites : Bureau d'Études des Énergies (indépendant, ni vente ni pose) — {SITE}/test-eligibilite"
SRC = {
    "dt_arrete": "https://www.legifrance.gouv.fr/loda/id/JORFTEXT000041842389",
    "dt_sp": "https://entreprendre.service-public.gouv.fr/vosdroits/F38065",
    "bacs_r175_2": "https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000053216492",
    "bacs_2025_1343": "https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000053175245",
    "bacs_guide": "https://rt-re-batiment.developpement-durable.gouv.fr/bacs-thermostats-calorifugeage-mise-a-jour-du-al216.html",
    "cee_bat_th_142": "https://www.ecologie.gouv.fr/politiques-publiques/operations-standardisees-deconomies-denergie",
    "dpe_location": "https://www.service-public.gouv.fr/particuliers/vosdroits/F16896",
}


def decret_tertiaire(surface_m2: float, usage_tertiaire: bool = True) -> dict:
    """Décret tertiaire (Eco Énergie Tertiaire) : assujettissement et objectifs."""
    assujetti = bool(usage_tertiaire) and surface_m2 >= 1000
    r = {"assujetti": assujetti,
         "règle": "Bâtiments, parties de bâtiments ou ensembles à usage tertiaire dont la surface cumulée est ≥ 1 000 m².",
         "sources": [SRC["dt_sp"], SRC["dt_arrete"]], "contact": CONTACT}
    if assujetti:
        r.update(objectifs={"2030": "-40 %", "2040": "-50 %", "2050": "-60 %"},
                 objectifs_note="Par rapport à une année de référence (2010 à 2019) ou atteinte d'une valeur absolue fixée par arrêté.",
                 declarations="Consommations de l'année précédente à transmettre sur OPERAT (ADEME) chaque année au plus tard le 30 septembre.")
    return r


def bacs(puissance_kw: float, batiment_existant: bool = True, aujourd_hui: date | None = None) -> dict:
    """Décret BACS (GTB) : obligation selon la puissance nominale utile chauffage/climatisation."""
    d = aujourd_hui or date.today()
    if puissance_kw > 290:
        ech = date(2025, 1, 1) if batiment_existant else None
    elif puissance_kw > 70:
        ech = date(2030, 1, 1) if batiment_existant else None
    else:
        return {"concerné": False, "règle": "Seuil : puissance nominale utile > 70 kW.", "sources": [SRC["bacs_r175_2"]], "contact": CONTACT}
    r = {"concerné": True, "sources": [SRC["bacs_r175_2"], SRC["bacs_2025_1343"], SRC["bacs_guide"]], "contact": CONTACT}
    if ech is None:
        r["échéance"] = "Bâtiment neuf : obligation applicable dès la construction."
    else:
        r["échéance"] = ech.isoformat(); r["en retard"] = d >= ech
        r["note"] = "Échéance 70 kW reportée de 2027 à 2030 par le décret n° 2025-1343 du 26/12/2025."
    return r


EXCLUS = ("entrepot", "entrepôt", "stockage", "reserver", "réserve", "logistique")


def cee_destratification(hauteur_m: float, type_local: str, temperature_consigne_c: float | None = None) -> dict:
    """Prime CEE déstratification (fiche BAT-TH-142) : pré-éligibilité indicative."""
    t = (type_local or "").lower()
    motifs = []
    if any(k in t for k in EXCLUS):
        motifs.append("Les entrepôts, réserves et locaux de stockage sont exclus de la fiche BAT-TH-142.")
    if hauteur_m < 5:
        motifs.append("Hauteur sous plafond inférieure à 5 m.")
    if temperature_consigne_c is not None and temperature_consigne_c < 15:
        motifs.append("Locaux chauffés à moins de 15 °C exclus.")
    return {"pré-éligible": not motifs, "motifs": motifs or ["Conditions principales réunies, à confirmer par une étude (puissance de chauffage, type d'émetteur, surface)."],
            "sources": [SRC["cee_bat_th_142"]], "contact": CONTACT}


def dpe_location(classe: str) -> dict:
    """Interdiction progressive de louer les logements énergivores (loi Climat et résilience)."""
    c = (classe or "").strip().upper()
    dates = {"F": "2025-01-01", "G": "2028-01-01", "E": "2034-01-01"}
    return {"classe": c, "interdiction_location_nouveaux_baux": dates.get(c), "sources": [SRC["dpe_location"]], "contact": CONTACT}


def echeances() -> list[dict]:
    """Principales échéances réglementaires à venir."""
    return [
        {"date": "2027-09-30", "objet": "OPERAT : déclaration des consommations 2026 (décret tertiaire)", "source": SRC["dt_arrete"]},
        {"date": "2028-01-01", "objet": "Location interdite des logements F (nouveaux baux)", "source": SRC["dpe_location"]},
        {"date": "2030-01-01", "objet": "BACS : GTB obligatoire > 70 kW (bâtiments existants)", "source": SRC["bacs_2025_1343"]},
        {"date": "2030-12-31", "objet": "Décret tertiaire : jalon -40 %", "source": SRC["dt_sp"]},
        {"date": "2034-01-01", "objet": "Location interdite des logements E (nouveaux baux)", "source": SRC["dpe_location"]},
        {"abonnement_agenda": f"{SITE}/echeances-energie.ics"},
    ]
