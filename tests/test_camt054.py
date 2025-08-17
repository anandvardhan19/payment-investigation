# tests/test_camt054.py
from investigations.iso_investigation import ISOInvestigationProcess
from schemas.sample_camt054 import sample_camt054

def test_camt054():
    enriched, action = ISOInvestigationProcess.process_camt054(sample_camt054)
    print(f"CAMT.054 Enriched Status: {enriched.status}")
    print(f"CAMT.054 Next Best Action: {action}")

if __name__ == "__main__":
    test_camt054()
