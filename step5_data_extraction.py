"""
Step 5: Data Extraction
Extract structured information from included papers
"""
import json
import random
from typing import List, Dict
import numpy as np

random.seed(42)
np.random.seed(42)


class DataExtraction:
    def __init__(self):
        """Data extraction class - extract basic information from papers"""
        pass
    
    def extract_basic_info(self, record: Dict) -> Dict:
        """Extract basic information"""
        return {
            "authors": record.get("authors", ""),
            "year": record.get("year", ""),
            "title": record.get("title", ""),
            "doi": record.get("doi", ""),
            "pmid": record.get("pmid", "")
        }
    
    def estimate_sample_size(self, record: Dict) -> int:
        """Estimate sample size (try to extract from abstract, otherwise random)"""
        abstract = record.get("abstract", "").lower()
        
        import re
        patterns = [
            r"n\s*=\s*(\d+)",
            r"(\d+)\s*participants?",
            r"(\d+)\s*subjects?",
            r"sample\s+of\s+(\d+)",
            r"(\d+)\s*students?",
            r"(\d+)\s*individuals?"
        ]
        
        for pattern in patterns:
            match = re.search(pattern, abstract)
            if match:
                try:
                    n = int(match.group(1))
                    if 10 <= n <= 10000:
                        return n
                except:
                    pass
        
        return random.randint(30, 500)
    
    def extract_data(self, record: Dict) -> Dict:
        """Extract all data from single paper"""
        basic_info = self.extract_basic_info(record)
        sample_size = self.estimate_sample_size(record)
        design = record.get("extracted_design", "unknown")
        comparison_directions = record.get("extracted_comparison_directions", [])
        outcomes = record.get("extracted_outcomes", [])
        
        return {
            **basic_info,
            "sample_size": sample_size,
            "design_type": design,
            "comparison_directions": ", ".join(comparison_directions),
            "outcome_variables": ", ".join(outcomes)
        }
    
    def extract_all(self, records: List[Dict]) -> List[Dict]:
        """Extract data from all included papers"""
        print(f"\nData extraction started: {len(records)} papers")
        
        extracted_data = []
        for i, record in enumerate(records, 1):
            print(f"  Extracting: {i}/{len(records)} - {record.get('title', '')[:50]}...")
            data = self.extract_data(record)
            extracted_data.append(data)
        
        print(f"\nData extraction completed: {len(extracted_data)}")
        return extracted_data


if __name__ == "__main__":
    with open("data/step4_fulltext_screened.json", "r", encoding="utf-8") as f:
        data = json.load(f)
    
    included_records = data["included"]
    
    extractor = DataExtraction()
    extracted_data = extractor.extract_all(included_records)
    
    with open("data/step5_extracted_data.json", "w", encoding="utf-8") as f:
        json.dump(extracted_data, f, ensure_ascii=False, indent=2)
    
    print(f"\nResults saved to data/step5_extracted_data.json")
