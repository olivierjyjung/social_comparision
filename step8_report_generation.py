"""
Step 8: Report Generation
Automatically generate 5 files
"""
import json
import pandas as pd
from typing import Dict, List
import os
from step7_prisma_flow import PRISMAFlow


class ReportGenerator:
    def __init__(self, output_dir: str = "output"):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
    
    def generate_summary_statistics(self, prisma_stats: Dict) -> pd.DataFrame:
        """Generate 01_summary_statistics.csv"""
        data = {
            "Step": [
                "1. Identification - Total records",
                "2. Deduplication - Duplicates removed",
                "2. Deduplication - Records after dedup",
                "3. Title/Abstract Screening - Records screened",
                "3. Title/Abstract Screening - Records excluded",
                "3. Title/Abstract Screening - Records for full-text",
                "4. Full-text Screening - Full-text assessed",
                "4. Full-text Screening - Full-text excluded",
                "5. Included - Studies included"
            ],
            "Count": [
                prisma_stats["step1_identification"]["total_records"],
                prisma_stats["step2_deduplication"]["duplicates_removed"],
                prisma_stats["step2_deduplication"]["records_after_dedup"],
                prisma_stats["step3_screening"]["records_screened"],
                prisma_stats["step3_screening"]["records_excluded"],
                prisma_stats["step3_screening"]["records_included_maybe"],
                prisma_stats["step4_fulltext"]["fulltext_assessed"],
                prisma_stats["step4_fulltext"]["fulltext_excluded"],
                prisma_stats["step4_fulltext"]["studies_included"]
            ]
        }
        
        df = pd.DataFrame(data)
        return df
    
    def generate_characteristics(self, extracted_data: List[Dict]) -> pd.DataFrame:
        """Generate 02_characteristics_of_included_studies.csv"""
        df = pd.DataFrame(extracted_data)
        
        columns_order = [
            "authors", "year", "title", "doi", "pmid",
            "sample_size", "design_type",
            "comparison_directions", "outcome_variables"
        ]
        
        available_columns = [col for col in columns_order if col in df.columns]
        df = df[available_columns]
        
        return df
    
    def generate_prisma_flow_diagram(self, prisma_stats: Dict) -> str:
        """Generate 03_PRISMA_flow_diagram.txt"""
        prisma = PRISMAFlow()
        prisma.stats = prisma_stats
        return prisma.generate_flow_diagram_text()
    
    def generate_prisma_checklist(self) -> str:
        """Generate 04_PRISMA_2020_Checklist.txt"""
        checklist = """PRISMA 2020 Checklist

TITLE
□ 1. Title: Identify the report as a systematic review.

ABSTRACT
□ 2. Abstract: See the PRISMA 2020 for Abstracts checklist.

INTRODUCTION
□ 3. Rationale: Describe the rationale for the review in the context of existing knowledge.
□ 4. Objectives: Provide an explicit statement of the objective(s) or question(s) the review addresses.

METHODS
□ 5. Eligibility criteria: Specify the inclusion and exclusion criteria for the review and how studies were grouped for the syntheses.
□ 6. Information sources: Specify all databases, registers, websites, organisations, reference lists and other sources searched or consulted to identify studies. Specify the date when each source was last searched or consulted.
□ 7. Search strategy: Present the full search strategies for all databases, registers and websites, including any filters and limits used.
□ 8. Selection process: Specify the methods used to decide whether a study met the inclusion criteria of the review, including how many reviewers screened each record and each report retrieved, whether they worked independently, and if applicable, details of automation tools used in the process.
□ 9. Data collection process: Specify the methods used to collect data from reports, including how many reviewers collected data from each report, whether they worked independently, any processes for obtaining or confirming data from study investigators, and if applicable, details of automation tools used in the process.
□ 10. Data items: List and define all outcomes for which data were sought. Specify whether all results that were compatible with each outcome domain in each study were sought (e.g. for all measures, time points, analyses), and if not, the methods used to decide which ones to collect.
□ 11. Study risk of bias assessment: Specify the methods used to assess risk of bias in the included studies, including details of the tool(s) used, how many reviewers assessed each study and whether they worked independently.
□ 12. Effect measures: Specify for each outcome the effect measure(s) (e.g. risk ratio, mean difference) used in the synthesis or presentation of results.
□ 13. Synthesis methods: Describe the processes used to decide which studies were eligible for each synthesis (e.g. tabulating the study characteristics, comparing the intervention and outcomes in each study); any methods required to prepare the data for synthesis; any methods used to statistically combine and summarise results; and which method(s) were used to explore possible causes of heterogeneity among study results.
□ 14. Reporting bias assessment: Describe any methods used to assess risk of bias due to missing results in a synthesis (arising from reporting biases).
□ 15. Certainty assessment: Describe any methods used to assess certainty (or confidence) in the body of evidence for an outcome.

RESULTS
□ 16. Study selection: Describe the results of the search and selection process, from the number of records identified in the search to the number of studies included in the review, ideally using a flow diagram.
□ 17. Study characteristics: Cite each included study and present its characteristics.
□ 18. Risk of bias in studies: Present assessments of risk of bias for each included study.
□ 19. Results of individual studies: For all outcomes, present, for each study: (a) summary statistics for each group (where applicable) and (b) an effect estimate and its precision (e.g. confidence/credible interval), ideally using structured tables or plots.
□ 20. Results of syntheses: For each synthesis, briefly summarise the characteristics and risk of bias among contributing studies.
□ 21. Reporting biases: Present assessments of risk of bias due to missing results (arising from reporting biases) for each synthesis assessed.
□ 22. Certainty of evidence: Present assessments of certainty (or confidence) in the body of evidence for each outcome assessed.

DISCUSSION
□ 23. Discussion: Provide a general interpretation of the results in the context of other evidence.
□ 24. Limitations: Discuss limitations of the review process.
□ 25. Conclusions: Provide a general interpretation of the results in the context of other evidence, and implications for future research.

OTHER INFORMATION
□ 26. Registration: Provide registration information for the review, including register name and registration number, or state that the review was not registered.
□ 27. Support: Describe sources of financial or non-financial support for the review, and the role of the funders or sponsors in the review.
"""
        return checklist
    
    def generate_narrative_synthesis(self, extracted_data: List[Dict]) -> str:
        """Generate 05_Narrative_Synthesis.txt"""
        text = "=" * 60 + "\n"
        text += "Narrative Synthesis\n"
        text += "=" * 60 + "\n\n"
        
        text += "STUDIES INCLUDED\n"
        text += f"A total of {len(extracted_data)} studies were included in this systematic review.\n\n"
        
        upward_count = 0
        downward_count = 0
        lateral_count = 0
        
        for study in extracted_data:
            directions = study.get("comparison_directions", "")
            if "upward" in directions.lower():
                upward_count += 1
            if "downward" in directions.lower():
                downward_count += 1
            if "lateral" in directions.lower():
                lateral_count += 1
        
        text += "STUDIES BY COMPARISON DIRECTION\n\n"
        text += f"Upward Comparison: {upward_count} studies\n"
        text += f"Downward Comparison: {downward_count} studies\n"
        text += f"Lateral Comparison: {lateral_count} studies\n\n"
        
        text += "SUMMARY\n"
        text += f"This systematic review identified {len(extracted_data)} studies examining "
        text += "the relationship between social comparison and motivation/performance/behavior outcomes. "
        text += "Due to the limitations of abstract-based data extraction, "
        text += "detailed statistical analyses and effect size calculations were not performed. "
        text += "Full-text access would be required for comprehensive quantitative synthesis.\n"
        
        return text
    
    def generate_all_reports(self, 
                            prisma_stats: Dict,
                            extracted_data: List[Dict]):
        """Generate all reports"""
        print("\nReport generation started...")
        
        df1 = self.generate_summary_statistics(prisma_stats)
        df1.to_csv(f"{self.output_dir}/01_summary_statistics.csv", index=False, encoding="utf-8-sig")
        print("  ✓ 01_summary_statistics.csv generated")
        
        df2 = self.generate_characteristics(extracted_data)
        df2.to_csv(f"{self.output_dir}/02_characteristics_of_included_studies.csv", index=False, encoding="utf-8-sig")
        print("  ✓ 02_characteristics_of_included_studies.csv generated")
        
        flow_text = self.generate_prisma_flow_diagram(prisma_stats)
        with open(f"{self.output_dir}/03_PRISMA_flow_diagram.txt", "w", encoding="utf-8") as f:
            f.write(flow_text)
        print("  ✓ 03_PRISMA_flow_diagram.txt generated")
        
        checklist = self.generate_prisma_checklist()
        with open(f"{self.output_dir}/04_PRISMA_2020_Checklist.txt", "w", encoding="utf-8") as f:
            f.write(checklist)
        print("  ✓ 04_PRISMA_2020_Checklist.txt generated")
        
        narrative = self.generate_narrative_synthesis(extracted_data)
        with open(f"{self.output_dir}/05_Narrative_Synthesis.txt", "w", encoding="utf-8") as f:
            f.write(narrative)
        print("  ✓ 05_Narrative_Synthesis.txt generated")
        
        print(f"\nAll reports generated in {self.output_dir}/ directory.")


if __name__ == "__main__":
    with open("data/step7_prisma_stats.json", "r", encoding="utf-8") as f:
        prisma_stats = json.load(f)
    
    with open("data/step5_extracted_data.json", "r", encoding="utf-8") as f:
        extracted_data = json.load(f)
    
    generator = ReportGenerator()
    generator.generate_all_reports(prisma_stats, extracted_data)
