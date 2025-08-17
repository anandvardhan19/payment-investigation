# tests/test_camt053.py
from investigations.iso_investigation import ISOInvestigationProcess
from schemas.sample_camt053 import sample_camt053

def test_camt053():
    enriched, action = ISOInvestigationProcess.process_camt053(sample_camt053)
    print(f"CAMT.053 Enriched Status: {enriched.status}")
    print(f"CAMT.053 Next Best Action: {action}")

if __name__ == "__main__":
    test_camt053()
