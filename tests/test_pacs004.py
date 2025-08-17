# tests/test_pacs004.py
from investigations.iso_investigation import ISOInvestigationProcess
from schemas.sample_pacs004 import sample_pacs004

def test_pacs004():
    enriched, action = ISOInvestigationProcess.process_pacs004(sample_pacs004)
    print(f"PACS.004 Enriched Status: {enriched.status}")
    print(f"PACS.004 Next Best Action: {action}")

if __name__ == "__main__":
    test_pacs004()
