"""
Step 3: Title/Abstract Screening
Keyword-based filtering to classify as INCLUDE / MAYBE / EXCLUDE
"""
import json
from typing import List, Dict, Tuple


class AbstractScreening:
    def __init__(self):
        self.include_keywords = [
            "upward", "downward", "lateral",
            "motivation", "motivational",
            "performance", "perform",
            "behavior", "behaviour", "behavioral", "behavioural"
        ]
        
        self.exclude_keywords = [
            "case report", "case study",
            "review", "systematic review", "meta-analysis",
            "opinion", "editorial", "commentary"
        ]
    
    def classify_record(self, record: Dict) -> str:
        """
        Classify record as INCLUDE / MAYBE / EXCLUDE
        
        Args:
            record: Paper record
            
        Returns:
            "INCLUDE", "MAYBE", or "EXCLUDE"
        """
        title = record.get("title", "").lower()
        abstract = record.get("abstract", "").lower()
        text = f"{title} {abstract}"
        
        for keyword in self.exclude_keywords:
            if keyword in text:
                return "EXCLUDE"
        
        include_count = 0
        for keyword in self.include_keywords:
            if keyword in text:
                include_count += 1
        
        if include_count >= 2:
            return "INCLUDE"
        elif include_count >= 1:
            return "MAYBE"
        else:
            return "EXCLUDE"
    
    def screen_records(self, records: List[Dict]) -> Tuple[List[Dict], List[Dict], List[Dict]]:
        """
        Screen all records
        
        Args:
            records: List of paper records
            
        Returns:
            (included, maybe, excluded) tuple
        """
        print(f"\nTitle/Abstract screening started: {len(records)} records")
        
        included = []
        maybe = []
        excluded = []
        
        for record in records:
            classification = self.classify_record(record)
            record["screening_status"] = classification
            
            if classification == "INCLUDE":
                included.append(record)
            elif classification == "MAYBE":
                maybe.append(record)
            else:
                excluded.append(record)
        
        print(f"Screening completed:")
        print(f"  INCLUDE: {len(included)}")
        print(f"  MAYBE: {len(maybe)}")
        print(f"  EXCLUDE: {len(excluded)}")
        print(f"  Proceed to full-text: {len(included) + len(maybe)} (INCLUDE + MAYBE)")
        
        return included, maybe, excluded


if __name__ == "__main__":
    with open("data/step2_deduplicated_records.json", "r", encoding="utf-8") as f:
        records = json.load(f)
    
    screener = AbstractScreening()
    included, maybe, excluded = screener.screen_records(records)
    
    full_text_candidates = included + maybe
    
    with open("data/step3_abstract_screened.json", "w", encoding="utf-8") as f:
        json.dump({
            "included": included,
            "maybe": maybe,
            "excluded": excluded,
            "full_text_candidates": full_text_candidates
        }, f, ensure_ascii=False, indent=2)
    
    print(f"\nResults saved to data/step3_abstract_screened.json")
