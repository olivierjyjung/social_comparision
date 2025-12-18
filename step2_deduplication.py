"""
Step 2: Deduplication
Remove duplicate papers based on title similarity
"""
import json
from typing import List, Dict
from difflib import SequenceMatcher


class Deduplication:
    def __init__(self, similarity_threshold: float = 0.85):
        """
        Args:
            similarity_threshold: Title similarity threshold (0-1)
        """
        self.similarity_threshold = similarity_threshold
    
    def normalize_title(self, title: str) -> str:
        """Normalize title (lowercase, remove spaces, remove special characters)"""
        if not title:
            return ""
        title = title.lower().strip()
        title = "".join(c if c.isalnum() or c.isspace() else " " for c in title)
        title = " ".join(title.split())
        return title
    
    def calculate_similarity(self, title1: str, title2: str) -> float:
        """Calculate similarity between two titles (0-1)"""
        norm1 = self.normalize_title(title1)
        norm2 = self.normalize_title(title2)
        
        if not norm1 or not norm2:
            return 0.0
        
        return SequenceMatcher(None, norm1, norm2).ratio()
    
    def remove_duplicates(self, records: List[Dict]) -> List[Dict]:
        """
        Perform deduplication
        
        Args:
            records: List of paper records
            
        Returns:
            Deduplicated list of records
        """
        print(f"\nDeduplication started: {len(records)} original records")
        
        if not records:
            return []
        
        records_with_title = [r for r in records if r.get("title", "").strip()]
        print(f"Records with title: {len(records_with_title)}")
        
        unique_records = []
        removed_indices = set()
        
        for i, record1 in enumerate(records_with_title):
            if i in removed_indices:
                continue
            
            is_duplicate = False
            title1 = record1.get("title", "")
            
            for j, record2 in enumerate(unique_records):
                title2 = record2.get("title", "")
                similarity = self.calculate_similarity(title1, title2)
                
                if similarity >= self.similarity_threshold:
                    is_duplicate = True
                    if self._is_more_complete(record1, record2):
                        unique_records[j] = record1
                    break
            
            if not is_duplicate:
                unique_records.append(record1)
            else:
                removed_indices.add(i)
        
        removed_count = len(records) - len(unique_records)
        print(f"Deduplication completed: {len(unique_records)} kept, {removed_count} removed")
        
        return unique_records
    
    def _is_more_complete(self, record1: Dict, record2: Dict) -> bool:
        """Determine which record has more complete information"""
        score1 = 0
        score2 = 0
        
        fields = ["title", "abstract", "authors", "year", "doi"]
        for field in fields:
            val1 = record1.get(field, "")
            val2 = record2.get(field, "")
            
            if val1 and val1.strip():
                score1 += 1
            if val2 and val2.strip():
                score2 += 1
        
        return score1 > score2


if __name__ == "__main__":
    with open("data/step1_raw_records.json", "r", encoding="utf-8") as f:
        records = json.load(f)
    
    dedup = Deduplication(similarity_threshold=0.85)
    unique_records = dedup.remove_duplicates(records)
    
    with open("data/step2_deduplicated_records.json", "w", encoding="utf-8") as f:
        json.dump(unique_records, f, ensure_ascii=False, indent=2)
    print(f"\nResults saved to data/step2_deduplicated_records.json")
