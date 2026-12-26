from datetime import date
from energie_batiment_fr import decret_tertiaire, bacs, cee_destratification, dpe_location
def test_dt(): assert decret_tertiaire(1000)["assujetti"] and not decret_tertiaire(999)["assujetti"]
def test_bacs(): assert bacs(300, aujourd_hui=date(2026,12,26))["en_retard"] and bacs(100)["echeance"] == "2030-01-01" and not bacs(50)["concerne"]
def test_destrat(): assert cee_destratification(8, "gymnase")["pre_eligible"] and not cee_destratification(10, "entrepôt")["pre_eligible"]
def test_dpe(): assert dpe_location("f")["interdiction_location_nouveaux_baux"] == "2028-01-01"
