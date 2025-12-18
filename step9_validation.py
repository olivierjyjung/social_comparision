"""
Step 9: Validation
Compare current workflow results with original text numbers
"""
import json
import pandas as pd
from typing import Dict


class Validation:
    def __init__(self):
        self.original_numbers = {
            "initial_records": 892,
            "after_deduplication": 805,
            "duplicates_removed": 87,
            "abstract_screened": 805,
            "abstract_excluded": 412,
            "abstract_included_maybe": 393,
            "fulltext_assessed": 393,
            "fulltext_excluded": 346,
            "studies_included": 47
        }
    
    def compare_with_original(self, prisma_stats: Dict) -> pd.DataFrame:
        """
        Compare current results with original
        
        Args:
            prisma_stats: PRISMA statistics dictionary
            
        Returns:
            Comparison result DataFrame
        """
        current_numbers = {
            "initial_records": prisma_stats["step1_identification"]["total_records"],
            "after_deduplication": prisma_stats["step2_deduplication"]["records_after_dedup"],
            "duplicates_removed": prisma_stats["step2_deduplication"]["duplicates_removed"],
            "abstract_screened": prisma_stats["step3_screening"]["records_screened"],
            "abstract_excluded": prisma_stats["step3_screening"]["records_excluded"],
            "abstract_included_maybe": prisma_stats["step3_screening"]["records_included_maybe"],
            "fulltext_assessed": prisma_stats["step4_fulltext"]["fulltext_assessed"],
            "fulltext_excluded": prisma_stats["step4_fulltext"]["fulltext_excluded"],
            "studies_included": prisma_stats["step4_fulltext"]["studies_included"]
        }
        
        comparison_data = []
        for key, original_value in self.original_numbers.items():
            current_value = current_numbers.get(key, 0)
            difference = current_value - original_value
            percentage_diff = (difference / original_value * 100) if original_value > 0 else 0
            
            comparison_data.append({
                "Step": key.replace("_", " ").title(),
                "Original": original_value,
                "Current": current_value,
                "Difference": difference,
                "Percentage_Difference": round(percentage_diff, 2),
                "Status": "Match" if difference == 0 else "Different"
            })
        
        df = pd.DataFrame(comparison_data)
        return df
    
    def analyze_differences(self, comparison_df: pd.DataFrame) -> str:
        """Generate difference analysis report"""
        analysis = "=" * 60 + "\n"
        analysis += "Comparison with Original Text\n"
        analysis += "=" * 60 + "\n\n"
        
        analysis += "SUMMARY\n"
        matches = len(comparison_df[comparison_df["Status"] == "Match"])
        total = len(comparison_df)
        analysis += f"Exact matches: {matches}/{total}\n\n"
        
        analysis += "DIFFERENCES\n"
        different = comparison_df[comparison_df["Status"] == "Different"]
        if len(different) > 0:
            for _, row in different.iterrows():
                analysis += f"\n{row['Step']}:\n"
                analysis += f"  Original: {row['Original']}\n"
                analysis += f"  Current: {row['Current']}\n"
                analysis += f"  Difference: {row['Difference']} ({row['Percentage_Difference']:.2f}%)\n"
        else:
            analysis += "No differences found.\n"
        
        analysis += "\n\nPOSSIBLE REASONS FOR DIFFERENCES\n"
        analysis += "1. API Search Scope: Different databases or search parameters may yield different results.\n"
        analysis += "2. Filter Settings: Keyword matching and filtering criteria may differ.\n"
        analysis += "3. Deduplication Algorithm: Similarity threshold and matching logic may vary.\n"
        analysis += "4. Data Availability: Some records may lack abstracts or full-text information.\n"
        analysis += "5. Temporal Differences: Database updates between original and current search.\n"
        
        return analysis


if __name__ == "__main__":
    with open("data/step7_prisma_stats.json", "r", encoding="utf-8") as f:
        prisma_stats = json.load(f)
    
    validator = Validation()
    comparison_df = validator.compare_with_original(prisma_stats)
    
    comparison_df.to_csv("output/00_comparison_with_original.csv", index=False, encoding="utf-8-sig")
    print("✓ 00_comparison_with_original.csv generated")
    
    analysis = validator.analyze_differences(comparison_df)
    print("\n" + analysis)
