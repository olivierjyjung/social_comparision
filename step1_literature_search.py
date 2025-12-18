"""
Step 1: Literature Search
Search papers through CrossRef API
"""
import requests
import time
import json
from typing import List, Dict
from tqdm import tqdm


class LiteratureSearch:
    def __init__(self):
        """Initialize CrossRef search"""
        self.crossref_records = []
        
    def search_crossref(self, query: str, max_results: int = 300) -> List[Dict]:
        """
        Search papers from CrossRef API
        
        Args:
            query: Search query
            max_results: Maximum number of results
            
        Returns:
            List of paper records
        """
        print(f"Searching CrossRef: '{query}' (max {max_results})")
        
        records = []
        items_per_page = 100
        pages = (max_results + items_per_page - 1) // items_per_page
        
        try:
            for page in tqdm(range(pages), desc="Collecting CrossRef data"):
                offset = page * items_per_page
                url = "https://api.crossref.org/works"
                params = {
                    "query": query,
                    "rows": min(items_per_page, max_results - offset),
                    "offset": offset
                }
                
                response = requests.get(url, params=params, timeout=30)
                response.raise_for_status()
                data = response.json()
                
                if "message" in data and "items" in data["message"]:
                    for item in data["message"]["items"]:
                        record = self._parse_crossref_item(item)
                        if record:
                            records.append(record)
                
                time.sleep(0.5)
                
                if len(records) >= max_results:
                    break
            
            self.crossref_records = records[:max_results]
            print(f"Collected {len(self.crossref_records)} records from CrossRef")
            return self.crossref_records
            
        except Exception as e:
            print(f"CrossRef search error: {e}")
            return []
    
    def _parse_crossref_item(self, item: Dict) -> Dict:
        """Parse CrossRef JSON to structured dictionary"""
        try:
            title = ""
            if "title" in item and len(item["title"]) > 0:
                title = item["title"][0]
            
            abstract = ""
            if "abstract" in item:
                abstract = item["abstract"]
            
            authors = []
            if "author" in item:
                for author in item["author"]:
                    given = author.get("given", "")
                    family = author.get("family", "")
                    if family:
                        authors.append(f"{family}, {given}")
            
            year = ""
            if "published-print" in item and "date-parts" in item["published-print"]:
                if len(item["published-print"]["date-parts"]) > 0:
                    year = str(item["published-print"]["date-parts"][0][0])
            elif "published-online" in item and "date-parts" in item["published-online"]:
                if len(item["published-online"]["date-parts"]) > 0:
                    year = str(item["published-online"]["date-parts"][0][0])
            
            doi = ""
            if "DOI" in item:
                doi = item["DOI"]
            
            return {
                "source": "crossref",
                "pmid": "",
                "title": title,
                "abstract": abstract,
                "authors": "; ".join(authors),
                "year": year,
                "doi": doi
            }
        except Exception as e:
            print(f"CrossRef parsing error: {e}")
            return None
    
    def search_all(self, query: str, crossref_max: int = 300) -> List[Dict]:
        """
        Search from CrossRef
        
        Args:
            query: Search query
            crossref_max: CrossRef maximum results
            
        Returns:
            List of all records
        """
        crossref_results = self.search_crossref(query, crossref_max)
        
        all_records = crossref_results
        print(f"\nTotal {len(all_records)} records collected (CrossRef: {len(crossref_results)})")
        
        return all_records


if __name__ == "__main__":
    searcher = LiteratureSearch()
    query = "social comparison OR upward comparison OR downward comparison motivation OR achievement OR behavior OR performance OR social media OR communication OR digital"
    records = searcher.search_all(query, crossref_max=50)
    
    import json
    with open("data/step1_raw_records.json", "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)
    print(f"\nResults saved to data/step1_raw_records.json")
