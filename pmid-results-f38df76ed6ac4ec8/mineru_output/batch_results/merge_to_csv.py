import json
import csv
import os
import glob
import re

batch_dir = r"C:\bbb\liuxiang\pmid-results-f38df76ed6ac4ec8\mineru_output\batch_results"
output_csv = os.path.join(batch_dir, "extracted_clinical_data.csv")
stats_file = os.path.join(batch_dir, "statistics.txt")

fields = [
    "pmid", "title",
    "age", "age_source",
    "gender", "gender_source",
    "grade", "grade_source",
    "stage", "stage_source",
    "ihc", "ihc_source",
    "treatment", "treatment_source",
    "tumor_size_change", "tumor_size_change_source",
    "metastasis", "metastasis_source",
    "recurrence", "recurrence_source"
]

all_rows = []
batch_files = sorted(glob.glob(os.path.join(batch_dir, "batch_*.json")))

print(f"Found {len(batch_files)} batch files")

for bf in batch_files:
    print(f"Processing {os.path.basename(bf)}...")
    with open(bf, "r", encoding="utf-8") as f:
        articles = json.load(f)
    for article in articles:
        row = {
            "pmid": article.get("pmid", ""),
            "title": article.get("title", ""),
            "age": article.get("age", {}).get("value", ""),
            "age_source": article.get("age", {}).get("source", ""),
            "gender": article.get("gender", {}).get("value", ""),
            "gender_source": article.get("gender", {}).get("source", ""),
            "grade": article.get("grade", {}).get("value", ""),
            "grade_source": article.get("grade", {}).get("source", ""),
            "stage": article.get("stage", {}).get("value", ""),
            "stage_source": article.get("stage", {}).get("source", ""),
            "ihc": article.get("ihc", {}).get("value", ""),
            "ihc_source": article.get("ihc", {}).get("source", ""),
            "treatment": article.get("treatment", {}).get("value", ""),
            "treatment_source": article.get("treatment", {}).get("source", ""),
            "tumor_size_change": article.get("tumor_size_change", {}).get("value", ""),
            "tumor_size_change_source": article.get("tumor_size_change", {}).get("source", ""),
            "metastasis": article.get("metastasis", {}).get("value", ""),
            "metastasis_source": article.get("metastasis", {}).get("source", ""),
            "recurrence": article.get("recurrence", {}).get("value", ""),
            "recurrence_source": article.get("recurrence", {}).get("source", ""),
        }
        all_rows.append(row)

# Sort by PMID
all_rows.sort(key=lambda x: x["pmid"])

# ==================== STATISTICS ====================
# Helper functions to classify each article into categories
def classify_field(value_text):
    """Classify a field value into: yes, no, not_mentioned, unclear, cohort_data"""
    v = value_text.lower().strip()
    if v == "not mentioned" or v == "":
        return "not_mentioned"

    # Check for cohort/aggregate data (not individual patient)
    cohort_keywords = ["cohort", "retrospective study", "case series", "aggregate", "population study",
                       "seer", "ncdb", "radiomics", "imaging study", "diagnostic study",
                       "review article", "comparative study", "gene expression", "methylation",
                       "not applicable", "n/a"]
    for kw in cohort_keywords:
        if kw in v:
            return "cohort_data"

    # Positive indicators (has metastasis/recurrence)
    yes_patterns = [
        r'\b(yes|confirmed|present|found|detected|identified|diagnosed|occurred|developed|noted|reported)\b',
        r'\b(metasta\w+|recurr\w+|relaps\w+|spread|disseminat\w+)\b',
        r'\b(liver|lung|bone|spine|brain|pancreas|kidney|peritoneal|cardiac|chest|lymph|skeletal|systemic|distant|extraneural|intracranial|multiorgan|widespread)\s+(metasta|lesion|deposit|spread|involvement)',
        r'\b(metasta\w+)\s+(to|at|in|of)',
        r'\b(recurr\w+|relaps\w+)\s+(at|in|after|within)',
        r'\b(died|death|deceased|fatal|progression|progressed)',
    ]

    no_patterns = [
        r'\b(no\s+(evidence\s+of\s+)?(metasta|recurrence|relapse|progression|disease))',
        r'\b(free\s+of\s+(metasta|recurrence|relapse|disease))',
        r'\b(without\s+(metasta|recurrence|relapse|evidence))',
        r'\b(NED|disease[\s-]free|metastasis[\s-]free|recurrence[\s-]free)',
        r'\b(no\s+(local\s+)?(recurr|relaps|metasta|distant|systemic))',
        r'\b(negative\s+for\s+(metasta|recurrence))',
    ]

    # Check for "no" patterns first (more specific)
    for pat in no_patterns:
        if re.search(pat, v, re.IGNORECASE):
            return "no"

    # Check for "yes" patterns
    for pat in yes_patterns:
        if re.search(pat, v, re.IGNORECASE):
            return "yes"

    return "unclear"

def classify_cohort_field(value_text):
    """For cohort data, check if the aggregate mention includes rates"""
    v = value_text.lower().strip()
    if v == "not mentioned" or v == "":
        return "not_mentioned"

    # Cohort with mention of rate
    if re.search(r'\b(\d+[\.,]?\d*\s*%|\d+\s*out\s*of\s*\d+|rate\s*of)', v):
        return "cohort_with_rate"
    return "cohort_no_rate"

# Classify each article
met_stats = {"yes": 0, "no": 0, "not_mentioned": 0, "unclear": 0, "cohort_data": 0}
rec_stats = {"yes": 0, "no": 0, "not_mentioned": 0, "unclear": 0, "cohort_data": 0}

met_yes_pmids = []
met_no_pmids = []
rec_yes_pmids = []
rec_no_pmids = []

for row in all_rows:
    met_class = classify_field(row["metastasis"])
    rec_class = classify_field(row["recurrence"])

    met_stats[met_class] = met_stats.get(met_class, 0) + 1
    rec_stats[rec_class] = rec_stats.get(rec_class, 0) + 1

    if met_class == "yes":
        met_yes_pmids.append(row["pmid"])
    elif met_class == "no":
        met_no_pmids.append(row["pmid"])

    if rec_class == "yes":
        rec_yes_pmids.append(row["pmid"])
    elif rec_class == "no":
        rec_no_pmids.append(row["pmid"])

# Calculate statistics on evaluable articles only
total_articles = len(all_rows)
met_evaluable = met_stats["yes"] + met_stats["no"]
rec_evaluable = rec_stats["yes"] + rec_stats["no"]

stats_lines = []
stats_lines.append("=" * 70)
stats_lines.append("CLINICAL DATA EXTRACTION STATISTICS")
stats_lines.append("=" * 70)
stats_lines.append(f"\nTotal articles processed: {total_articles}")
stats_lines.append(f"\n{'='*40}")
stats_lines.append("METASTASIS (转移) STATISTICS")
stats_lines.append(f"{'='*40}")
stats_lines.append(f"  Yes (有转移):        {met_stats['yes']:>4} ({met_stats['yes']/max(met_evaluable,1)*100:.1f}% of evaluable)")
stats_lines.append(f"  No (无转移):         {met_stats['no']:>4} ({met_stats['no']/max(met_evaluable,1)*100:.1f}% of evaluable)")
stats_lines.append(f"  ---")
stats_lines.append(f"  Evaluable total:     {met_evaluable:>4}")
stats_lines.append(f"  Not mentioned:       {met_stats['not_mentioned']:>4}")
stats_lines.append(f"  Unclear:             {met_stats['unclear']:>4}")
stats_lines.append(f"  Cohort/population data: {met_stats['cohort_data']:>4}")
stats_lines.append(f"\n  Metastasis rate (among evaluable articles): {met_stats['yes']}/{met_evaluable} = {met_stats['yes']/max(met_evaluable,1)*100:.1f}%")

stats_lines.append(f"\n{'='*40}")
stats_lines.append("RECURRENCE (复发) STATISTICS")
stats_lines.append(f"{'='*40}")
stats_lines.append(f"  Yes (有复发):        {rec_stats['yes']:>4} ({rec_stats['yes']/max(rec_evaluable,1)*100:.1f}% of evaluable)")
stats_lines.append(f"  No (无复发):         {rec_stats['no']:>4} ({rec_stats['no']/max(rec_evaluable,1)*100:.1f}% of evaluable)")
stats_lines.append(f"  ---")
stats_lines.append(f"  Evaluable total:     {rec_evaluable:>4}")
stats_lines.append(f"  Not mentioned:       {rec_stats['not_mentioned']:>4}")
stats_lines.append(f"  Unclear:             {rec_stats['unclear']:>4}")
stats_lines.append(f"  Cohort/population data: {rec_stats['cohort_data']:>4}")
stats_lines.append(f"\n  Recurrence rate (among evaluable articles): {rec_stats['yes']}/{rec_evaluable} = {rec_stats['yes']/max(rec_evaluable,1)*100:.1f}%")

stats_lines.append(f"\n{'='*40}")
stats_lines.append("ARTICLES WITH METASTASIS:")
stats_lines.append(f"{'='*40}")
for pmid in met_yes_pmids:
    matching = [r for r in all_rows if r["pmid"] == pmid]
    if matching:
        stats_lines.append(f"  {pmid}: {matching[0]['title'][:80]}")

stats_lines.append(f"\n{'='*40}")
stats_lines.append("ARTICLES WITH RECURRENCE:")
stats_lines.append(f"{'='*40}")
for pmid in rec_yes_pmids:
    matching = [r for r in all_rows if r["pmid"] == pmid]
    if matching:
        stats_lines.append(f"  {pmid}: {matching[0]['title'][:80]}")

stats_lines.append(f"\n{'='*40}")
stats_lines.append("ARTICLES WITHOUT METASTASIS:")
stats_lines.append(f"{'='*40}")
for pmid in met_no_pmids:
    matching = [r for r in all_rows if r["pmid"] == pmid]
    if matching:
        stats_lines.append(f"  {pmid}: {matching[0]['title'][:80]}")

stats_lines.append(f"\n{'='*40}")
stats_lines.append("ARTICLES WITHOUT RECURRENCE:")
stats_lines.append(f"{'='*40}")
for pmid in rec_no_pmids:
    matching = [r for r in all_rows if r["pmid"] == pmid]
    if matching:
        stats_lines.append(f"  {pmid}: {matching[0]['title'][:80]}")

# Print stats
for line in stats_lines:
    print(line)

# Write stats to file
with open(stats_file, "w", encoding="utf-8") as f:
    f.write("\n".join(stats_lines))

# Write CSV
with open(output_csv, "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(all_rows)

print(f"\nDone! {len(all_rows)} articles written to {output_csv}")
print(f"Statistics written to {stats_file}")
