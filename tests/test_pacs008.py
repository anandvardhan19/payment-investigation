# tests/test_pacs008.py
from investigations.iso_investigation import ISOInvestigationProcess
from schemas.sample_pacs008 import sample_pacs008

def test_pacs008():
    enriched, action = ISOInvestigationProcess.process_pacs008(sample_pacs008)
    print(f"PACS.008 Enriched Status: {enriched.status}")
    print(f"PACS.008 Next Best Action: {action}")

if __name__ == "__main__":
    test_pacs008()
