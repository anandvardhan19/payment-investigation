# tests/test_camt056.py
from investigations.iso_investigation import ISOInvestigationProcess
from schemas.sample_camt056 import sample_camt056

def test_camt056():
    enriched, action = ISOInvestigationProcess.process_camt056(sample_camt056)
    print(f"CAMT.056 Enriched Status: {enriched.status}")
    print(f"CAMT.056 Next Best Action: {action}")

if __name__ == "__main__":
    test_camt056()
