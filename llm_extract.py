#!/usr/bin/env python3
"""
Use Claude API (DeepSeek compatible) to accurately extract data from each paper.
Processes in batches, saves results incrementally.
"""

import os
import csv
import json
import re
import time
from anthropic import Anthropic

# === CONFIG ===
BASE_DIR = r"C:\bbb\liuxiang\pmid-results-f38df76ed6ac4ec8"
MINERU_DIR = os.path.join(BASE_DIR, "mineru_output")
OUTPUT_CSV = os.path.join(BASE_DIR, "extracted_data_llm.csv")
CHECKPOINT_FILE = os.path.join(BASE_DIR, ".extract_checkpoint.json")
BATCH_SIZE = 3  # papers per API call
MAX_RETRIES = 3

# === API ===
client = Anthropic(
    api_key=os.environ.get("ANTHROPIC_AUTH_TOKEN", ""),
    base_url=os.environ.get("ANTHROPIC_BASE_URL", "https://api.deepseek.com/anthropic"),
)
MODEL = "deepseek-v4-flash"

EXTRACTION_PROMPT = """You are a medical data extraction specialist. Analyze the following case report and extract structured information.

First decide EXCLUSION criteria (if ANY applies, mark as excluded and explain why):
1. Is this a REVIEW article (systematic review, literature review, meta-analysis) with NO original case data?
2. Does it lack individual patient information (no specific patient described)?
3. Is it clearly a DUPLICATE report of a previously published case?

If NOT excluded, extract these fields from the CASE REPORT only (not from general discussion/background):
- Age: patient age (if reported; use "NR" if not)
- Sex: Male/Female/NR
- Tumor_Type: specific diagnosis
- Grade: WHO grade or tumor grade if mentioned (use "NR" if not)
- Stage: tumor stage if mentioned (use "NR" if not)
- IHC_Markers: list all IHC markers mentioned with +/- results (use "NR" if none)
- Treatment: all treatment modalities used (surgery, radiotherapy, chemotherapy, etc.)
- Tumor_Size_Change: whether the tumor changed in size (growth, shrinkage, stable); answer Yes/No
- Metastasis: did this patient have metastasis? Base ONLY on what happened to THIS patient, not general tumor behavior. Answer: Yes/No
- Recurrence: did this patient have tumor recurrence/progression? Base ONLY on what happened to THIS patient, not general tumor behavior. Answer: Yes/No (include regrowth/residual as Yes)

Respond ONLY with a valid JSON object. Example format:
{"excluded": false, "reason": "", "Age": "45", "Sex": "Male", "Tumor_Type": "meningioma", "Grade": "WHO I", "Stage": "NR", "IHC_Markers": "EMA+, Vimentin+, S100-", "Treatment": "Surgery (GTR)", "Tumor_Size_Change": "Yes", "Metastasis": "No", "Recurrence": "No"}

If excluded:
{"excluded": true, "reason": "review/no individual info/duplicate - explain why", "Age": "NR", ...}

CASE REPORT TEXT:
"""


def read_markdown(pmid_dir):
    auto_dir = os.path.join(pmid_dir, "auto")
    if not os.path.isdir(auto_dir):
        return None
    for f in os.listdir(auto_dir):
        if f.endswith(".md"):
            with open(os.path.join(auto_dir, f), "r", encoding="utf-8", errors="replace") as fh:
                return fh.read()
    return None


def extract_json(text):
    """Extract JSON from response text (handles markdown fences)."""
    # Try to find JSON between ```json and ``` or ``` and ```
    json_match = re.search(r'```(?:json)?\s*\n?(.*?)\n?```', text, re.DOTALL)
    if json_match:
        text = json_match.group(1)
    text = text.strip()

    # Case 1: Response is an array [{...}]
    arr_start = text.find('[')
    arr_end = text.rfind(']')
    if arr_start >= 0 and arr_end > arr_start:
        try:
            data = json.loads(text[arr_start:arr_end+1])
            if isinstance(data, list) and len(data) > 0:
                return data[0]
        except json.JSONDecodeError:
            pass

    # Case 2: Response is a single JSON object
    start = text.find('{')
    end = text.rfind('}')
    if start >= 0 and end > start:
        candidate = text[start:end+1]
        try:
            return json.loads(candidate)
        except json.JSONDecodeError:
            pass

    return None


def process_batch(papers):
    """Send a batch of papers to the API for extraction."""
    batch_text = ""
    for pmid, text in papers:
        # Truncate very long papers to fit context (keep first ~8000 chars which contains case info)
        if len(text) > 8000:
            text = text[:8000]
        batch_text += f"\n===== PAPER: {pmid} =====\n{text}\n===== END =====\n"

    prompt = EXTRACTION_PROMPT + batch_text

    for attempt in range(MAX_RETRIES):
        try:
            response = client.messages.create(
                model=MODEL,
                max_tokens=4096,
                system="You extract structured medical data from case reports. Always respond with valid JSON.",
                messages=[{"role": "user", "content": prompt}],
            )
            # Handle both TextBlock and ThinkingBlock responses
            result_text = ""
            for block in response.content:
                if hasattr(block, 'text'):
                    result_text = block.text
                    break
                elif hasattr(block, 'thinking'):
                    continue  # Skip thinking blocks
            if not result_text:
                raise ValueError("No text block found in response")
            return result_text
        except Exception as e:
            print(f"  API error (attempt {attempt+1}): {e}")
            if attempt < MAX_RETRIES - 1:
                time.sleep(5)
            else:
                return None


def parse_batch_result(result_text, pmids):
    """Parse batch API response into individual paper results."""
    results = {}
    if not result_text:
        return results

    data = extract_json(result_text)
    if data and isinstance(data, dict):
        # Single paper result (batch didn't work well, fallback)
        if "excluded" in data:
            # Check which PMID this likely corresponds to
            if data.get("_pmid"):
                results[data["_pmid"]] = data
            elif pmids:
                results[pmids[0]] = data
            return results

    # Try to find multiple JSON objects in the response
    # Look for PMID_PATTERN: {...json...}
    for pmid in pmids:
        pattern = rf'({pmid}\s*[:=]?\s*(\{{.*?\}}))'
        m = re.search(pattern, result_text, re.DOTALL)
        if m:
            data = extract_json(m.group(0))
            if data:
                results[pmid] = data

    return results


def main():
    # Collect all papers
    dirs = sorted([d for d in os.listdir(MINERU_DIR) if os.path.isdir(os.path.join(MINERU_DIR, d))])

    # Load checkpoint
    checkpoint = {}
    if os.path.exists(CHECKPOINT_FILE):
        with open(CHECKPOINT_FILE, "r", encoding="utf-8") as f:
            checkpoint = json.load(f)
        print(f"Loaded checkpoint with {len(checkpoint)} completed papers")

    all_results = dict(checkpoint)

    papers_to_process = []
    for d in dirs:
        pmid_match = re.match(r'(PMID_\d+)', d)
        pmid = pmid_match.group(1) if pmid_match else d
        if pmid in all_results:
            continue
        pmid_dir = os.path.join(MINERU_DIR, d)
        text = read_markdown(pmid_dir)
        if text:
            papers_to_process.append((pmid, text, d))

    print(f"Total papers: {len(dirs)}")
    print(f"Already processed: {len(all_results)}")
    print(f"Remaining: {len(papers_to_process)}")

    if not papers_to_process:
        print("All papers already processed!")
    else:
        # Process in batches
        for i in range(0, len(papers_to_process), BATCH_SIZE):
            batch = papers_to_process[i:i+BATCH_SIZE]
            batch_pmids = [p[0] for p in batch]
            print(f"\nBatch {i//BATCH_SIZE + 1}/{(len(papers_to_process)-1)//BATCH_SIZE + 1}: {batch_pmids}")

            # Send individually for reliability
            for pmid, text, dirname in batch:
                print(f"  Processing {pmid}...", end=" ", flush=True)
                result_text = process_batch([(pmid, text)])

                data = None
                if result_text:
                    data = extract_json(result_text)

                if data and isinstance(data, dict):
                    data["_dir"] = dirname
                    all_results[pmid] = data
                    excluded = data.get("excluded", False)
                    status = f"EXCLUDED({data.get('reason','')[:30]})" if excluded else "OK"
                    print(status)
                else:
                    print(f"FAILED to parse")
                    if result_text:
                        print(f"    Raw response: {result_text[:200]}")
                    all_results[pmid] = {"excluded": False, "error": "parse_failed", "_dir": dirname}

                # Save checkpoint after each paper
                with open(CHECKPOINT_FILE, "w", encoding="utf-8") as f:
                    json.dump(all_results, f, ensure_ascii=False, indent=2)

                time.sleep(1)  # Rate limiting

    # === Generate CSV ===
    fieldnames = ["PMID", "Title_Dir", "Tumor_Type", "Age", "Sex", "Grade", "Stage",
                  "IHC_Markers", "Treatment", "Tumor_Size_Change", "Metastasis", "Recurrence", "Excluded", "Exclude_Reason"]

    rows = []
    excluded_rows = []
    for d in dirs:
        pmid_match = re.match(r'(PMID_\d+)', d)
        pmid = pmid_match.group(1) if pmid_match else d
        r = all_results.get(pmid, {})

        if r.get("excluded"):
            excluded_rows.append({
                "PMID": pmid,
                "Title_Dir": d,
                "Excluded": "Yes",
                "Exclude_Reason": r.get("reason", ""),
            })
        else:
            rows.append({
                "PMID": pmid,
                "Title_Dir": d,
                "Tumor_Type": r.get("Tumor_Type", "NR"),
                "Age": r.get("Age", "NR"),
                "Sex": r.get("Sex", "NR"),
                "Grade": r.get("Grade", "NR"),
                "Stage": r.get("Stage", "NR"),
                "IHC_Markers": r.get("IHC_Markers", "NR"),
                "Treatment": r.get("Treatment", "NR"),
                "Tumor_Size_Change": r.get("Tumor_Size_Change", "NR"),
                "Metastasis": r.get("Metastasis", "NR"),
                "Recurrence": r.get("Recurrence", "NR"),
                "Excluded": "No",
                "Exclude_Reason": "",
            })

    # Write included
    with open(OUTPUT_CSV, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    # Write excluded
    excl_csv = os.path.join(BASE_DIR, "excluded_papers_llm.csv")
    with open(excl_csv, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=["PMID", "Title_Dir", "Excluded", "Exclude_Reason"])
        writer.writeheader()
        writer.writerows(excluded_rows)

    # === STATS ===
    print(f"\n{'='*60}")
    print("RESULTS SUMMARY")
    print(f"{'='*60}")
    print(f"Total: {len(dirs)}")
    print(f"Excluded: {len(excluded_rows)}")
    print(f"Included: {len(rows)}")

    if rows:
        ages = []
        for r in rows:
            try:
                a = int(r["Age"])
                if 0 < a < 120:
                    ages.append(a)
            except: pass
        if ages:
            print(f"\nAge (n={len(ages)}): Mean={sum(ages)/len(ages):.1f}, Median={sorted(ages)[len(ages)//2]}, Range={min(ages)}-{max(ages)}")

        males = sum(1 for r in rows if r["Sex"] == "Male")
        females = sum(1 for r in rows if r["Sex"] == "Female")
        print(f"Sex: Male={males}, Female={females}, NR={len(rows)-males-females}")

        meta_yes = sum(1 for r in rows if r["Metastasis"] == "Yes")
        meta_no = sum(1 for r in rows if r["Metastasis"] == "No")
        print(f"Metastasis: Yes={meta_yes}, No={meta_no}, NR={len(rows)-meta_yes-meta_no}")

        recur_yes = sum(1 for r in rows if r["Recurrence"] == "Yes")
        recur_no = sum(1 for r in rows if r["Recurrence"] == "No")
        print(f"Recurrence: Yes={recur_yes}, No={recur_no}, NR={len(rows)-recur_yes-recur_no}")

    print(f"\nCSV: {OUTPUT_CSV}")


if __name__ == "__main__":
    main()
