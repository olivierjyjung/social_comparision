"""
Step 4: Full-text Screening
Extract design type and comparison direction to determine final included papers
"""
import json
from typing import List, Dict, Tuple


class FullTextScreening:
    def __init__(self):
        self.included_designs = [
            "experimental", "experiment",
            "longitudinal", "long-term",
            "experience sampling", "diary study", "daily diary",
            "randomized", "randomised", "rct", "randomized controlled trial"
        ]
        
        self.excluded_designs = [
            "cross-sectional", "cross sectional",
            "correlational", "correlation"
        ]
        
        self.comparison_directions = {
            "upward": ["upward", "better", "superior", "higher", "above"],
            "downward": ["downward", "worse", "inferior", "lower", "below"],
            "lateral": ["lateral", "similar", "equal", "same", "peer"]
        }
        
        self.outcome_keywords = {
            "performance": ["performance", "perform", "achievement", "productivity"],
            "motivation": ["motivation", "motivational", "motivate", "intrinsic", "extrinsic"],
            "behavior": ["behavior", "behaviour", "behavioral", "behavioural", "action"]
        }
        
        self.exclude_criteria = {
            "affective_only": ["affect", "emotion", "feeling", "mood", "sentiment"],
            "clinical": ["clinical", "patient", "therapy", "treatment", "diagnosis", "disorder"]
        }
    
    def extract_design(self, record: Dict) -> str:
        """Extract design type"""
        title = record.get("title", "").lower()
        abstract = record.get("abstract", "").lower()
        text = f"{title} {abstract}"
        
        for design in self.excluded_designs:
            if design in text:
                return "cross-sectional"
        
        for design in self.included_designs:
            if design in text:
                if "experimental" in design or "randomized" in design:
                    return "experimental"
                elif "longitudinal" in design:
                    return "longitudinal"
                elif "experience sampling" in design or "diary" in design:
                    return "experience_sampling"
        
        return "unknown"
    
    def extract_comparison_direction(self, record: Dict) -> List[str]:
        """Extract comparison direction"""
        title = record.get("title", "").lower()
        abstract = record.get("abstract", "").lower()
        text = f"{title} {abstract}"
        
        directions = []
        for direction, keywords in self.comparison_directions.items():
            for keyword in keywords:
                if keyword in text:
                    if direction not in directions:
                        directions.append(direction)
                    break
        
        return directions
    
    def extract_outcomes(self, record: Dict) -> List[str]:
        """Extract outcome variables"""
        title = record.get("title", "").lower()
        abstract = record.get("abstract", "").lower()
        text = f"{title} {abstract}"
        
        outcomes = []
        for outcome, keywords in self.outcome_keywords.items():
            for keyword in keywords:
                if keyword in text:
                    if outcome not in outcomes:
                        outcomes.append(outcome)
                    break
        
        return outcomes
    
    def check_exclusion_criteria(self, record: Dict) -> List[str]:
        """Check exclusion criteria"""
        title = record.get("title", "").lower()
        abstract = record.get("abstract", "").lower()
        text = f"{title} {abstract}"
        
        exclusion_reasons = []
        
        has_affective = any(kw in text for kw in self.exclude_criteria["affective_only"])
        has_behavioral_outcome = any(
            kw in text for kw in self.outcome_keywords["performance"] + 
            self.outcome_keywords["motivation"] + self.outcome_keywords["behavior"]
        )
        
        if has_affective and not has_behavioral_outcome:
            exclusion_reasons.append("affective_only")
        
        if any(kw in text for kw in self.exclude_criteria["clinical"]):
            clinical_count = sum(1 for kw in self.exclude_criteria["clinical"] if kw in text)
            if clinical_count >= 2:
                exclusion_reasons.append("clinical_population")
        
        return exclusion_reasons
    
    def screen_record(self, record: Dict) -> Tuple[bool, Dict]:
        """
        Screen single record
        
        Returns:
            (is_included, record_with_metadata) tuple
        """
        design = self.extract_design(record)
        comparison_directions = self.extract_comparison_direction(record)
        outcomes = self.extract_outcomes(record)
        exclusion_reasons = self.check_exclusion_criteria(record)
        
        record["extracted_design"] = design
        record["extracted_comparison_directions"] = comparison_directions
        record["extracted_outcomes"] = outcomes
        record["exclusion_reasons"] = exclusion_reasons
        
        is_included = True
        
        if design == "cross-sectional":
            is_included = False
            record["exclusion_reasons"].append("cross_sectional_design")
        
        if not comparison_directions:
            is_included = False
            record["exclusion_reasons"].append("no_comparison_direction")
        
        if not outcomes:
            is_included = False
            record["exclusion_reasons"].append("no_outcome_measure")
        
        if exclusion_reasons:
            is_included = False
        
        record["final_inclusion"] = is_included
        
        return is_included, record
    
    def screen_records(self, records: List[Dict]) -> Tuple[List[Dict], List[Dict]]:
        """
        Screen all records
        
        Args:
            records: List of paper records (INCLUDE + MAYBE)
            
        Returns:
            (included, excluded) tuple
        """
        print(f"\nFull-text screening started: {len(records)} records")
        
        included = []
        excluded = []
        
        for record in records:
            is_included, record_with_metadata = self.screen_record(record)
            
            if is_included:
                included.append(record_with_metadata)
            else:
                excluded.append(record_with_metadata)
        
        print(f"Full-text screening completed:")
        print(f"  Included: {len(included)}")
        print(f"  Excluded: {len(excluded)}")
        
        exclusion_stats = {}
        for record in excluded:
            for reason in record.get("exclusion_reasons", []):
                exclusion_stats[reason] = exclusion_stats.get(reason, 0) + 1
        
        print(f"\nExclusion reasons:")
        for reason, count in sorted(exclusion_stats.items(), key=lambda x: -x[1]):
            print(f"  {reason}: {count}")
        
        return included, excluded


if __name__ == "__main__":
    with open("data/step3_abstract_screened.json", "r", encoding="utf-8") as f:
        data = json.load(f)
    
    full_text_candidates = data["full_text_candidates"]
    
    screener = FullTextScreening()
    included, excluded = screener.screen_records(full_text_candidates)
    
    with open("data/step4_fulltext_screened.json", "w", encoding="utf-8") as f:
        json.dump({
            "included": included,
            "excluded": excluded
        }, f, ensure_ascii=False, indent=2)
    
    print(f"\nResults saved to data/step4_fulltext_screened.json")
