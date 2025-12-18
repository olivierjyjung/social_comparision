"""
Step 7: PRISMA Flow Diagram Data Generation
Organize statistics and exclusion reasons for each step
"""
import json
from typing import Dict, List


class PRISMAFlow:
    def __init__(self):
        self.stats = {}
    
    def calculate_flow_statistics(self, 
                                 initial_records: int,
                                 deduplicated_records: int,
                                 abstract_screened: Dict,
                                 fulltext_screened: Dict,
                                 crossref_records: int = 0) -> Dict:
        """
        Calculate PRISMA flow diagram statistics
        
        Args:
            initial_records: Initial search results count
            deduplicated_records: Count after deduplication
            abstract_screened: Title/abstract screening results
            fulltext_screened: Full-text screening results
            crossref_records: CrossRef records count
        """
        stats = {
            "step1_identification": {
                "crossref_records": crossref_records,
                "total_records": initial_records
            },
            "step2_deduplication": {
                "duplicates_removed": initial_records - deduplicated_records,
                "records_after_dedup": deduplicated_records
            },
            "step3_screening": {
                "records_screened": deduplicated_records,
                "records_excluded": len(abstract_screened.get("excluded", [])),
                "records_included_maybe": len(abstract_screened.get("included", [])) + 
                                         len(abstract_screened.get("maybe", []))
            },
            "step4_fulltext": {
                "fulltext_assessed": len(abstract_screened.get("included", [])) + 
                                    len(abstract_screened.get("maybe", [])),
                "fulltext_excluded": len(fulltext_screened.get("excluded", [])),
                "studies_included": len(fulltext_screened.get("included", []))
            }
        }
        
        exclusion_reasons = {}
        for record in fulltext_screened.get("excluded", []):
            reasons = record.get("exclusion_reasons", [])
            for reason in reasons:
                exclusion_reasons[reason] = exclusion_reasons.get(reason, 0) + 1
        
        stats["exclusion_reasons"] = exclusion_reasons
        
        self.stats = stats
        return stats
    
    def generate_flow_diagram_text(self) -> str:
        """Generate PRISMA flow diagram text"""
        s = self.stats
        
        text = "=" * 60 + "\n"
        text += "PRISMA Flow Diagram\n"
        text += "=" * 60 + "\n\n"
        
        text += "IDENTIFICATION\n"
        text += f"Records identified from:\n"
        text += f"  CrossRef: {s['step1_identification'].get('crossref_records', 0)} records\n"
        text += f"  Total: {s['step1_identification']['total_records']} records\n\n"
        
        text += "SCREENING\n"
        text += f"Records after duplicates removed: {s['step2_deduplication']['records_after_dedup']}\n"
        text += f"  (Duplicates removed: {s['step2_deduplication']['duplicates_removed']})\n\n"
        
        text += f"Records screened (title/abstract): {s['step3_screening']['records_screened']}\n"
        text += f"Records excluded: {s['step3_screening']['records_excluded']}\n"
        text += f"Records for full-text assessment: {s['step3_screening']['records_included_maybe']}\n\n"
        
        text += "ELIGIBILITY\n"
        text += f"Full-text articles assessed: {s['step4_fulltext']['fulltext_assessed']}\n"
        text += f"Full-text articles excluded: {s['step4_fulltext']['fulltext_excluded']}\n"
        
        if s.get("exclusion_reasons"):
            text += "\nReasons for exclusion:\n"
            for reason, count in sorted(s["exclusion_reasons"].items(), key=lambda x: -x[1]):
                text += f"  - {reason}: {count}\n"
        
        text += "\nINCLUDED\n"
        text += f"Studies included in review: {s['step4_fulltext']['studies_included']}\n"
        
        return text


if __name__ == "__main__":
    with open("data/step1_raw_records.json", "r", encoding="utf-8") as f:
        initial_records = json.load(f)
    
    with open("data/step2_deduplicated_records.json", "r", encoding="utf-8") as f:
        deduplicated_records = json.load(f)
    
    with open("data/step3_abstract_screened.json", "r", encoding="utf-8") as f:
        abstract_screened = json.load(f)
    
    with open("data/step4_fulltext_screened.json", "r", encoding="utf-8") as f:
        fulltext_screened = json.load(f)
    
    prisma = PRISMAFlow()
    stats = prisma.calculate_flow_statistics(
        len(initial_records),
        len(deduplicated_records),
        abstract_screened,
        fulltext_screened
    )
    
    flow_text = prisma.generate_flow_diagram_text()
    
    with open("data/step7_prisma_stats.json", "w", encoding="utf-8") as f:
        json.dump(stats, f, ensure_ascii=False, indent=2)
    
    print(flow_text)
    print(f"\nStatistics saved to data/step7_prisma_stats.json")
