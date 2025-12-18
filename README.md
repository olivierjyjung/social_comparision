# Systematic Review Workflow: Social Comparison and Motivation

Systematic review workflow based on "social comparison" and "motivation" keywords

## 8-Step Workflow

1. **Literature Search**: CrossRef API
   - Search query: ("social comparison" OR "upward comparison" OR "downward comparison") 
            AND ("motivation" OR "achievement" OR "behavior" OR "performance" 
            OR "social media" OR "communication" OR "digital")
   - Search papers through CrossRef API
   - Extract title, abstract, authors, year, DOI
   - **Note**: Due to time and cost constraints, access to full-text articles was limited. Therefore, screening and data extraction were performed based only on title and abstract information.

2. **Deduplication**: Remove duplicates based on title similarity
   - Similarity threshold: 0.85
   - Execution results: 300 → 276 (24 removed)

3. **Title/Abstract Screening**: Keyword-based filtering
   - Include keywords: "upward", "downward", "motivation", "performance", "behavior"
   - Exclude keywords: "case report", "review", "opinion"
   - Classification: INCLUDE / MAYBE / EXCLUDE
   - Execution results: 276 → 174 (INCLUDE: 89, MAYBE: 85)

4. **Full-text Screening**: Extract design type and comparison direction
   - Included: Experimental / Longitudinal / Experience sampling
   - Exclusion criteria:
     * Affective outcomes only without behavioral measures (affective_only)
     * Pure cross-sectional correlational design (cross_sectional_design)
     * No comparison direction specified (no_comparison_direction)
     * No outcome variables (no_outcome_measure)
   - Execution results: 174 → 66 included
   - **Note**: Full-text screening was performed based only on abstract information.

5. **Data Extraction**: Extract structured information
   - Authors, year, sample size, design type
   - Comparison directions, outcome variables
   - Execution results: 66 studies

6. **PRISMA Flow Diagram**: Generate statistics for each step
   - Specify exclusion reasons for each step

7. **Report Generation**: Automatically generate 5 files
   - Statistics, characteristics, PRISMA flow diagram, checklist, narrative synthesis

8. **Validation**: Compare and analyze differences
   - Compare with numbers from original text

## Execution Results Summary

- **Initial Search**: Collected 300 records from CrossRef
- **Deduplication**: 300 → 276 (24 removed)
- **Title/Abstract Screening**: 276 → 174 (102 excluded)
- **Full-text Screening**: 174 → 66 included (108 excluded)
- **Final Included Studies**: 66

## Installation

```bash
pip install -r requirements.txt
```

## Configuration

Modify `config.py` to change search query and maximum results.
- `SEARCH_QUERY`: Search query 
  - Default: "social comparison OR upward comparison OR downward comparison motivation OR achievement OR behavior OR performance OR social media OR communication OR digital"
  - Format: ("social comparison" OR "upward comparison" OR "downward comparison") 
          AND ("motivation" OR "achievement" OR "behavior" OR "performance" 
          OR "social media" OR "communication" OR "digital")
- `CROSSREF_MAX_RESULTS`: CrossRef maximum results

## Execution

```bash
python main.py
```

**Notes:**
- Network connection is required for execution
- This workflow is performed based only on title and abstract information
- Due to time and cost constraints, access to full-text articles was limited
- Meta-analysis is not performed; only characteristics of included studies are summarized

## Output Files

- `output/01_summary_statistics.csv` - Record count for each step
- `output/02_characteristics_of_included_studies.csv` - Detailed characteristics of included papers
- `output/03_PRISMA_flow_diagram.txt` - PRISMA flow diagram text
- `output/04_PRISMA_2020_Checklist.txt` - PRISMA 27-item checklist template
- `output/05_Narrative_Synthesis.txt` - Narrative synthesis
- `output/00_comparison_with_original.csv` - Comparison results with original

## Project Structure

```
systematic_review_workflow/
├── main.py                    Main execution script
├── config.py                  Configuration file
├── step1_literature_search.py    Step 1: Literature search (CrossRef)
├── step2_deduplication.py       Step 2: Deduplication
├── step3_abstract_screening.py  Step 3: Title/Abstract screening
├── step4_fulltext_screening.py  Step 4: Full-text screening (abstract-based)
├── step5_data_extraction.py     Step 5: Data extraction
├── step7_prisma_flow.py         Step 6: PRISMA flow diagram
├── step8_report_generation.py   Step 7: Report generation
├── step9_validation.py          Step 8: Validation
├── requirements.txt
├── README.md
├── data/                       Intermediate data storage
└── output/                     Final output files
```

## Limitations

This study has the following limitations:

1. **Data Source Limitation**: Only CrossRef API was used to search for papers.
2. **Abstract-based Analysis**: Due to time and cost constraints, access to full-text articles was limited. Screening and data extraction were performed based only on title and abstract information.
3. **No Meta-analysis**: This study does not perform meta-analysis and provides only characteristics and narrative synthesis of included studies. Full-text access would be required for quantitative synthesis.
