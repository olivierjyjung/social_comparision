"""
Systematic Review Workflow Main Script
8-step process execution
"""
import json
import os
from step1_literature_search import LiteratureSearch
from step2_deduplication import Deduplication
from step3_abstract_screening import AbstractScreening
from step4_fulltext_screening import FullTextScreening
from step5_data_extraction import DataExtraction
from step7_prisma_flow import PRISMAFlow
from step8_report_generation import ReportGenerator
from step9_validation import Validation


def main():
    """Main workflow execution"""
    print("=" * 60)
    print("Systematic Review Workflow Started")
    print("=" * 60)
    
    os.makedirs("data", exist_ok=True)
    os.makedirs("output", exist_ok=True)
    os.makedirs("logs", exist_ok=True)
    
    query = "social comparison OR upward comparison OR downward comparison motivation OR achievement OR behavior OR performance OR social media OR communication OR digital"
    
    print("\n[Step 1] Literature Search")
    print("-" * 60)
    searcher = LiteratureSearch()
    all_records = searcher.search_all(query, crossref_max=300)
    
    crossref_count = len(searcher.crossref_records)
    
    with open("data/step1_raw_records.json", "w", encoding="utf-8") as f:
        json.dump(all_records, f, ensure_ascii=False, indent=2)
    
    print("\n[Step 2] Deduplication")
    print("-" * 60)
    dedup = Deduplication(similarity_threshold=0.85)
    unique_records = dedup.remove_duplicates(all_records)
    
    with open("data/step2_deduplicated_records.json", "w", encoding="utf-8") as f:
        json.dump(unique_records, f, ensure_ascii=False, indent=2)
    
    print("\n[Step 3] Title/Abstract Screening")
    print("-" * 60)
    screener = AbstractScreening()
    included, maybe, excluded = screener.screen_records(unique_records)
    full_text_candidates = included + maybe
    
    with open("data/step3_abstract_screened.json", "w", encoding="utf-8") as f:
        json.dump({
            "included": included,
            "maybe": maybe,
            "excluded": excluded,
            "full_text_candidates": full_text_candidates
        }, f, ensure_ascii=False, indent=2)
    
    print("\n[Step 4] Full-text Screening")
    print("-" * 60)
    fulltext_screener = FullTextScreening()
    final_included, final_excluded = fulltext_screener.screen_records(full_text_candidates)
    
    with open("data/step4_fulltext_screened.json", "w", encoding="utf-8") as f:
        json.dump({
            "included": final_included,
            "excluded": final_excluded
        }, f, ensure_ascii=False, indent=2)
    
    print("\n[Step 5] Data Extraction")
    print("-" * 60)
    extractor = DataExtraction()
    extracted_data = extractor.extract_all(final_included)
    
    with open("data/step5_extracted_data.json", "w", encoding="utf-8") as f:
        json.dump(extracted_data, f, ensure_ascii=False, indent=2)
    
    print("\n[Step 6] PRISMA Flow Diagram")
    print("-" * 60)
    prisma = PRISMAFlow()
    prisma_stats = prisma.calculate_flow_statistics(
        len(all_records),
        len(unique_records),
        {
            "included": included,
            "maybe": maybe,
            "excluded": excluded
        },
        {
            "included": final_included,
            "excluded": final_excluded
        }
    )
    prisma_stats["step1_identification"]["crossref_records"] = crossref_count
    
    with open("data/step7_prisma_stats.json", "w", encoding="utf-8") as f:
        json.dump(prisma_stats, f, ensure_ascii=False, indent=2)
    
    print("\n[Step 7] Report Generation")
    print("-" * 60)
    generator = ReportGenerator()
    generator.generate_all_reports(prisma_stats, extracted_data)
    
    print("\n[Step 8] Validation")
    print("-" * 60)
    validator = Validation()
    comparison_df = validator.compare_with_original(prisma_stats)
    comparison_df.to_csv("output/00_comparison_with_original.csv", index=False, encoding="utf-8-sig")
    
    analysis = validator.analyze_differences(comparison_df)
    with open("output/00_comparison_analysis.txt", "w", encoding="utf-8") as f:
        f.write(analysis)
    
    print("\n" + "=" * 60)
    print("Workflow Completed!")
    print("=" * 60)
    print(f"\nOutput Files:")
    print("  - output/01_summary_statistics.csv")
    print("  - output/02_characteristics_of_included_studies.csv")
    print("  - output/03_PRISMA_flow_diagram.txt")
    print("  - output/04_PRISMA_2020_Checklist.txt")
    print("  - output/05_Narrative_Synthesis.txt")
    print("  - output/00_comparison_with_original.csv")
    print("  - output/00_comparison_analysis.txt")


if __name__ == "__main__":
    main()
