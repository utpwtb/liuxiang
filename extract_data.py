#!/usr/bin/env python3
"""
Extract clinical variables from MinerU-parsed medical literature PDFs.
Processes all markdown files, applies exclusion criteria, and outputs a CSV.
"""

import os
import re
import csv
import json
from datetime import datetime

# === CONFIG ===
BASE_DIR = r"C:\bbb\liuxiang\pmid-results-f38df76ed6ac4ec8"
MINERU_DIR = os.path.join(BASE_DIR, "mineru_output")
OUTPUT_CSV = os.path.join(BASE_DIR, "extracted_data.csv")
EXCLUDED_CSV = os.path.join(BASE_DIR, "excluded_papers.csv")

# === HELPER FUNCTIONS ===

def read_markdown(pmid_dir):
    """Read the markdown file from a MinerU output directory."""
    auto_dir = os.path.join(pmid_dir, "auto")
    if not os.path.isdir(auto_dir):
        return None
    for f in os.listdir(auto_dir):
        if f.endswith(".md"):
            filepath = os.path.join(auto_dir, f)
            with open(filepath, "r", encoding="utf-8", errors="replace") as fh:
                return fh.read()
    return None


def extract_age(text):
    """Extract patient age from text."""
    # Common patterns: "X-year-old", "age X", "aged X", "X years old", "X-year-old"
    patterns = [
        r'(\d+)[\- ]year[\- ]old',
        r'aged?\s+(\d+)\s*(?:years?|y\.?o\.?)',
        r'ag[ée]\s+(?:de\s+)?(\d+)\s*(?:anos|años)',
        r'(\d+)\s*(?:years?|y\.?o\.?)\s+(?:old|of\s+age|aged)',
        r'age\s+(?:of\s+)?(\d+)',
        r'patient\s+(?:is\s+)?(?:a\s+)?(\d+)[\-\s]year',
        r'(\d+)[\-\s]year[\-\s]old\s+(?:boy|girl|man|woman|male|female|patient)',
        r'(\d+)\s*(?:y\.?|yr)\s*(?:/?\s*o|old)?[,\s]',
    ]
    ages = set()
    for pat in patterns:
        matches = re.finditer(pat, text, re.IGNORECASE)
        for m in matches:
            age = int(m.group(1))
            if 0 < age < 120:  # sanity check
                ages.add(age)

    # Also check structured sections for age
    # Look for "Age:" or "Idade:" patterns in structured text
    age_section = re.findall(r'(?:年龄|Age|Idade|A[a-z]g[ée])\s*[:：]\s*(\d+)', text, re.IGNORECASE)
    for a in age_section:
        age = int(a)
        if 0 < age < 120:
            ages.add(age)

    if ages:
        # Return the most commonly mentioned age (mode) or the unique one
        return str(max(ages))  # Usually the older age if multiple mentions (e.g. "12-year history" vs actual patient age of 50)
    return "NR"


def extract_sex(text):
    """Extract patient sex from text."""
    text_lower = text.lower()

    # Check for explicit sex indicators
    male_indicators = [
        r'\b(male|man|boy|gentleman|masculino|homem|menino)\b',
        r'\b(s\s*[.:]?\s*M[ale]?|sexo\s*masculino|g[eé]nero\s*masculino)\b',
        r'\bpatient\s+is\s+a\s+\d+[- ]year[- ]old\s+(?:man|boy|male|gentleman)\b',
        r'\b(?:man|male|boy)\s+aged?\b',
        r'\b(Sex|Gender|Sexo|G[eé]nero)\s*[:：]\s*[Mm](?:ale|asculino)?\b',
    ]
    female_indicators = [
        r'\b(female|woman|girl|lady|feminina|mulher|menina)\b',
        r'\b(Sex|Gender|Sexo|G[eé]nero)\s*[:：]\s*[Ff](?:emale|eminina|eminino)?\b',
        r'\b(s\s*[.:]?\s*F[emale]?|sexo\s*feminino|g[eé]nero\s*feminino)\b',
        r'\bpatient\s+is\s+a\s+\d+[- ]year[- ]old\s+(?:woman|girl|female|lady)\b',
        r'\b(?:woman|female|girl)\s+aged?\b',
    ]

    # He/his/him strongly suggest male, she/her strongly suggest female
    # But be careful with general text

    male_score = 0
    female_score = 0

    for pat in male_indicators:
        if re.search(pat, text, re.IGNORECASE):
            male_score += 1

    for pat in female_indicators:
        if re.search(pat, text, re.IGNORECASE):
            female_score += 1

    # Strong personal pronoun signals
    if re.search(r'\bhe\b', text_lower) and not re.search(r'\bshe\b', text_lower):
        male_score += 2

    if re.search(r'\bshe\b', text_lower) and not re.search(r'\bhe\b', text_lower):
        female_score += 2

    if re.search(r'\bhis\b', text_lower) and not re.search(r'\bher\b', text_lower):
        male_score += 1

    if re.search(r'\bher\b', text_lower) and not re.search(r'\bhis\b', text_lower):
        female_score += 1

    if male_score > female_score:
        return "Male"
    elif female_score > male_score:
        return "Female"
    else:
        return "NR"


def extract_grade(text):
    """Extract tumor grade (WHO grade or similar)."""
    # WHO grade patterns
    patterns = [
        r'(?:WHO|World\s+Health\s+Organization)\s*(?:grade|classification|class|Gr[.]?)\s*(IV|III|II|I|4|3|2|1|four|three|two|one)',
        r'(?:Grade|Gr[.]?|grading)\s*(IV|III|II|I|4|3|2|1)\b',
        r'(?:high[\s-]grade|low[\s-]grade|intermediate[\s-]grade|malignant|benign)',
    ]
    grades = []
    for pat in patterns:
        matches = re.findall(pat, text, re.IGNORECASE)
        grades.extend(matches)

    if grades:
        return "; ".join(set(grades))

    # Check for high-grade/low-grade descriptions
    if re.search(r'high[\s-]grade', text, re.IGNORECASE):
        return "High-grade"
    if re.search(r'low[\s-]grade', text, re.IGNORECASE):
        return "Low-grade"
    if re.search(r'malignant', text, re.IGNORECASE) and not re.search(r'benign', text, re.IGNORECASE):
        return "Malignant (mentioned)"

    return "NR"


def extract_stage(text):
    """Extract tumor stage."""
    patterns = [
        r'(?:Stage|Staging|stage|estadiamento|esta[dg]io)\s*(IV|IIIB|IIIA|IIB|IIA|IB|IA|III|II|I|4|3|2|1|four|three|two|one)\b',
        r'(?:TNM|T\s*N\s*M)\s*(?:\s*:\s*)?[Tt]\d[Nn]\d[Mm]\d',
        r'(?:T\s*\d\s*N\s*\d\s*M\s*\d)',
        r'(?:clinical\s+stage|pathologic\s+stage|cStage|pStage)\s*(IV|III|II|I|4|3|2|1)\b',
    ]
    stages = []
    for pat in patterns:
        matches = re.findall(pat, text, re.IGNORECASE)
        stages.extend(matches)

    if stages:
        return "; ".join(set(stages))
    return "NR"


def extract_ihc(text):
    """Extract immunohistochemistry (IHC) markers."""
    # Common IHC markers for brain tumors/sellar lesions
    markers = [
        'Ki-67', 'Ki67', 'MIB-1', 'MIB1',
        'GFAP', 'S-100', 'S100', 'Synaptophysin', 'Syn',
        'Chromogranin', 'CgA', 'CK', 'Cytokeratin', 'AE1/AE3',
        'EMA', 'Vimentin', 'VIM',
        'CD34', 'CD31', 'CD56', 'CD99', 'CD68', 'CD45', 'CD20', 'CD3', 'CD4', 'CD8',
        'TTF-1', 'p53', 'p63', 'p40',
        'ER', 'PR', 'HER2', 'HER-2', 'Her2/neu',
        'PAS', 'PAS-diastase',
        'ACTH', 'LH', 'FSH', 'TSH', 'GH', 'PRL', 'Prolactin',
        'MUC1', 'MUC2', 'MUC4',
        'Cox-2', 'COX-2',
        'EGFR', 'VEGF',
        'HMB-45', 'Melan-A', 'MART-1',
        'Desmin', 'MyoD1', 'Myogenin',
        'NF', 'Neurofilament', 'NFP',
        'Olig-2', 'Olig2', 'IDH1', 'IDH-1', 'IDH2', 'IDH-2',
        'ATRX', 'p16', 'p21', 'p27',
        'BCL-2', 'BCL2', 'Bcl-2',
        'c-kit', 'CD117', 'PDGFRA',
        'NSE', 'CEA', 'CA19-9', 'CA125',
        'LCA', 'CD45RB',
        'Factor VIII', 'FVIII',
        'SMA', 'α-SMA', 'alpha-SMA',
        'HMWK', 'Cytokeratin 7', 'CK7', 'CK20',
        'Hepatocyte', 'HepPar1',
        'PLAP', 'AFP', 'β-HCG', 'Beta-hCG',
        'E-cadherin', 'E-Cadherin',
        'MLH1', 'MSH2', 'MSH6', 'PMS2',
        'INI1', 'BRG1', 'SMARCB1',
        'CD1a', 'CD10', 'CD15', 'CD30', 'CD138',
        'IgG4', 'IgG',
        'PIT-1', 'SF-1', 'T-PIT',
        'CAM5.2', 'CAM 5.2',
        'PD-L1', 'PDL1',
    ]

    # Also look for IHC keyword sections
    has_ihc_section = bool(re.search(r'(?:immunohistochem|IHC|immunostain|immunoreact)', text, re.IGNORECASE))

    found_markers = []
    for marker in markers:
        if re.search(r'\b' + re.escape(marker) + r'\b', text, re.IGNORECASE):
            found_markers.append(marker)

    if found_markers:
        result = "; ".join(found_markers)
        if has_ihc_section:
            return result
        else:
            return result  # Markers found even without explicit IHC section

    if has_ihc_section:
        return "IHC performed (markers NR)"

    return "NR"


def extract_treatment(text):
    """Extract treatment modalities."""
    treatments = []

    # Surgery
    surgery_pats = [
        r'(?:surgical\s+resection|surgery|operation|craniotomy|tumor\s+resection|gross\s+total\s+resection|GTR|subtotal\s+resection|STR|complete\s+resection|partial\s+resection|debulking|excision|tumor\s+excision|transsphenoidal|endoscopic\s+resection|microsurgical|radical\s+resection)',
    ]
    for pat in surgery_pats:
        if re.search(pat, text, re.IGNORECASE):
            treatments.append("Surgery")
            break

    # Radiotherapy
    rt_pats = [
        r'(?:radiotherapy|radiation\s+therapy|irradiation|radiosurgery|Gamma\s*Knife|CyberKnife|IMRT|SRS|fractionated\s+stereotactic|proton\s+therapy|XRT|radiation|postoperative\s+radiation)',
    ]
    for pat in rt_pats:
        if re.search(pat, text, re.IGNORECASE):
            treatments.append("Radiotherapy")
            break

    # Chemotherapy
    ct_pats = [
        r'(?:chemotherapy|chemotherapeutic|chemoradiation|chemoradiotherapy|adjuvant\s+chemo|systemic\s+therapy|cytotoxic)',
        r'\b(temozolomide|TMZ|carboplatin|cisplatin|vincristine|cyclophosphamide|etoposide|doxorubicin|methotrexate|ifosfamide|bleomycin|dactinomycin|actinomycin|vepeside|VP-16|avastin|bevacizumab|sunitinib|pazopanib|sorafenib|capecitabine|5-FU|paclitaxel|docetaxel|gemcitabine|oxaliplatin|irinotecan|topotecan|lenvatinib|everolimus|sirolimus|temsirolimus|vandetanib|cabozantinib)',
    ]
    for pat in ct_pats:
        if re.search(pat, text, re.IGNORECASE):
            treatments.append("Chemotherapy")
            break

    # Other therapies
    if re.search(r'(?:hormone\s+therapy|hormonal|endocrine\s+therapy|tamoxifen|letrozole|anastrozole)', text, re.IGNORECASE):
        treatments.append("Hormone therapy")
    if re.search(r'(?:immunotherapy|immune\s+checkpoint|nivolumab|pembrolizumab|ipilimumab|avelumab|atezolizumab|CAR-T)', text, re.IGNORECASE):
        treatments.append("Immunotherapy")
    if re.search(r'(?:targeted\s+therapy|targeted\s+agent|imatinib|gefitinib|erlotinib|afatinib|osimertinib|crizotinib|alectinib|ceritinib|lorlatinib|vemurafenib|dabrafenib|trametinib)', text, re.IGNORECASE):
        treatments.append("Targeted therapy")

    if not treatments:
        if re.search(r'(?:treatment|therapy|management)', text, re.IGNORECASE):
            return "Treatment mentioned (details NR)"
        return "NR"

    return "; ".join(treatments)


def extract_tumor_change(text):
    """Extract whether tumor size change is reported."""
    # Look for descriptions of tumor growth, regression, stable, recurrence
    change_indicators = [
        r'(?:increased?\s+in\s+size|enlarged|enlargement|growth|grew|progressive\s+growth|rapid\s+growth|significant\s+growth|tumor\s+growth|lesion\s+growth|mass\s+growth)',
        r'(?:decreased?\s+in\s+size|reduced|reduction|shrank|shrinkage|regression|regressed|decrease|decreased|partial\s+response|complete\s+response|size\s+reduction|tumor\s+shrinkage)',
        r'(?:stable\s+disease|stable\s+size|no\s+change|unchanged|no\s+significant\s+change|remained\s+stable)',
        r'(?:recurrence|recurrent|relapse|local\s+recurrence|tumor\s+recurrence|recurred)',
        r'(?:metastasis|metastatic|distant\s+metastasis|spread)',
        r'(?:cm\s*(?:×|x|by|and)\s*\d+\.?\d*\s*cm|\d+\.?\d*\s*cm\s*(?:×|x|by|in)\s*\d+\.?\d*)',  # size measurements
        r'(?:tumor\s+size|lesion\s+size|mass\s+size|dimension|diameter|measuring|measured)',
    ]

    for pat in change_indicators:
        if re.search(pat, text, re.IGNORECASE):
            return "Yes"

    return "No"


def extract_metastasis(text):
    """Extract whether metastasis is present, return (Yes/No, evidence_snippet)."""
    indicators = [
        (r'\b(?:metastasis|metastases|metastatic|distant\s+metastasis|distant\s+spread|systemic\s+spread|lymph\s+node\s+metastasis|cervical\s+metastasis|bone\s+metastasis|liver\s+metastasis|lung\s+metastasis|brain\s+metastasis|pulmonary\s+metastasis|hepatic\s+metastasis|spinal\s+metastasis)\b', "metastasis"),
        (r'(?:no\s+(?:evidence\s+of\s+)?metastasis|without\s+metastasis|metastasis[-\s]?free|without\s+metastatic|no\s+distant\s+spread)', "no_metastasis"),
    ]
    for pat, label in indicators:
        m = re.search(pat, text, re.IGNORECASE)
        if m:
            start = max(0, m.start() - 40)
            end = min(len(text), m.end() + 40)
            snippet = text[start:end].replace('\n', ' ').strip()
            return label, snippet
    return "No", ""

def extract_recurrence(text):
    """Extract whether recurrence is present, return (Yes/No, evidence_snippet)."""
    indicators = [
        (r'\b(?:recurrence|recurrent|recurred|local\s+recurrence|tumor\s+recurrence|relapse|relapsed|local\s+relapse|tumor\s+relapse)\b', "recurrence"),
        (r'(?:no\s+(?:evidence\s+of\s+)?recurrence|recurrence[-\s]?free|without\s+recurrence|no\s+relapse|disease[-\s]?free\s+survival)', "no_recurrence"),
        (r'\b(?:regrowth|residual\s+tumor|residual\s+disease|tumor\s+regrowth|local\s+regrowth|progression\s+of\s+disease)\b', "regrowth/residual"),
    ]
    for pat, label in indicators:
        m = re.search(pat, text, re.IGNORECASE)
        if m:
            start = max(0, m.start() - 40)
            end = min(len(text), m.end() + 40)
            snippet = text[start:end].replace('\n', ' ').strip()
            return label, snippet
    return "No", ""
    return "No"


def is_review(text):
    """Check if the paper is a review (not a case report with individual patient data)."""
    # Check for systematic review / literature review indicators
    review_indicators = [
        r'\b(?:systematic\s+review|literature\s+review|narrative\s+review|scoping\s+review|meta[-\s]?analysis)\b',
    ]

    # But if it's a case report with both "case report" and "review", it's still case-based
    is_case_report = bool(re.search(r'\b(?:case\s+report|case\s+study|case\s+series|case\s+description|relato\s+de\s+caso|clinical\s+case)\b', text, re.IGNORECASE))

    # Check if it mentions individual patient details
    has_individual = bool(re.search(r'(?:patient|our\s+case|we\s+report|we\s+present|we\s+describe|this\s+(?:patient|child|man|woman|boy|girl))', text, re.IGNORECASE))

    # Check for review-specific language that dominates
    review_dominated = sum(1 for pat in review_indicators if re.search(pat, text, re.IGNORECASE))

    if is_case_report and has_individual:
        return False  # It's a case report/report, not a pure review

    # If the entire text is very short (< 500 chars) and doesn't mention patient details
    if len(text) < 500 and not has_individual:
        return True

    # If it's described as a review and doesn't present a case
    if review_dominated >= 1 and not is_case_report and not has_individual:
        return True

    return False


def has_individual_info(text):
    """Check if the paper contains individual patient data."""
    indicators = [
        (r'\b(?:patient|our\s+case|we\s+report|we\s+present|we\s+describe|this\s+(?:patient|child|man|woman|boy|girl))', 2),
        (r'\b(?:male|female|man|woman|boy|girl|gentleman|lady)\b', 1),
        (r'\b(?:aged?\s+\d+|age\s+\d+|\d+[- ]year[- ]old)\b', 2),
        (r'\b(?:presented?\s+with|complained?\s+of|admitted?\s+to|diagnosed?\s+with)\b', 2),
        (r'\b(?:surgery|resection|craniotomy|treatment|therapy|chemotherapy|radiotherapy)\b', 1),
    ]

    score = 0
    for pat, weight in indicators:
        count = len(re.findall(pat, text, re.IGNORECASE))
        score += count * weight

    return score >= 3


def get_pmid_from_dir(dirname):
    """Extract PMID from directory name."""
    m = re.match(r'(PMID_\d+)', dirname)
    return m.group(1) if m else dirname


def extract_summary(text):
    """Extract a brief summary/case description."""
    # Try to find the abstract or case presentation section
    sections = re.split(r'\n#{2,3}\s+', text)
    for section in sections:
        if re.search(r'(?:case\s+report|case\s+presentation|case\s+description|abstract)', section, re.IGNORECASE):
            # Return first ~500 chars of the case section
            clean = re.sub(r'\s+', ' ', section).strip()
            return clean[:500]
    # Fallback: return first substantive paragraph
    clean = re.sub(r'\s+', ' ', text).strip()
    return clean[:500]


def extract_tumor_type(text):
    """Extract the type of tumor/diagnosis mentioned."""
    # Common sellar/suprasellar tumors
    tumor_types = [
        r'(?:pituitary\s+adenoma|pituitary\s+macroadenoma|pituitary\s+microadenoma)',
        r'(?:craniopharyngioma|adamantinomatous\s+craniopharyngioma|papillary\s+craniopharyngioma)',
        r'(?:meningioma|tuberculum\s+sella\s+meningioma|planum\s+sphenoidale\s+meningioma|sphenoid\s+wing\s+meningioma)',
        r'(?:schwannoma|vestibular\s+schwannoma|neurilemmoma)',
        r'(?:germinoma|germ\s+cell\s+tumor|teratoma|yolk\s+sac\s+tumor|choriocarcinoma|embryonal\s+carcinoma)',
        r'(?:astrocytoma|pilocytic\s+astrocytoma|anaplastic\s+astrocytoma|glioblastoma|GBM|high[\s-]grage\s+glioma|low[\s-]grade\s+glioma)',
        r'(?:ependymoma|subependymoma)',
        r'(?:medulloblastoma|PNET|primitive\s+neuroectodermal)',
        r'(?:hemangiopericytoma|solitary\s+fibrous\stumor|SFT)',
        r'(?:hemangioblastoma)',
        r'(?:lymphoma|CNS\s+lymphoma|primary\s+CNS\s+lymphoma)',
        r'(?:metastasis|metastatic\s+(?:brain\s+)?tumor|secondary\s+(?:brain\s+)?tumor)',
        r'(?:chordoma|chondrosarcoma)',
        r'(?:epidermoid|dermoid|dermoid\s+cyst|epidermoid\s+cyst)',
        r'(?:arachnoid\s+cyst|colloid\s+cyst|Rathke\'?s?\s+cleft\s+cyst)',
        r'(?:lipoma|intracranial\s+lipoma)',
        r'(?:neurocytoma|central\s+neurocytoma)',
        r'(?:ganglioglioma|ganglion\s+cell\s+tumor|DNET|dysembryoplastic)',
        r'(?:neurenteric\s+cyst|enterogenous\s+cyst)',
        r'(?:Langerhans\s+cell\s+histiocytosis|histiocytosis|LCH)',
        r'(?:sarcoidosis|neurosarcoidosis)',
        r'(?:tuberculoma|tuberculosis|intracranial\s+tuberculoma)',
        r'(?:abscess|brain\s+abscess|pituitary\s+abscess)',
        r'(?:cavernoma|cavernous\s+malformation|cavernous\s+hemangioma|cavernous\s+angioma)',
        r'(?:aneurysm|intracranial\s+aneurysm|saccular\s+aneurysm)',
        r'(?:neuroendocrine\s+tumor|NET|carcinoid)',
        r'(?:esthesioneuroblastoma|olfactory\s+neuroblastoma)',
        r'(?:plasmacytoma|multiple\s+myeloma)',
        r'(?:melanoma|primary\s+CNS\s+melanoma|meningeal\s+melanoma)',
        r'(?:sarcoid|sarcoidosis)',
        r'(?:Rathke\'?s?\s+cleft\s+cyst|RCC)',
        r'(?:pinealoma|pineocytoma|pineoblastoma|pineal\s+region\s+tumor|PTPR)',
        r'(?:hemangioma|intracranial\s+hemangioma)',
        r'(?:fibroma|desmoid|fibromatosis)',
        r'(?:leiomyoma|leiomyosarcoma)',
        r'(?:liposarcoma|myxoid\s+liposarcoma)',
        r'(?:synovial\s+sarcoma)',
        r'(?:Ewing\'?s?\s+sarcoma|EWS|PNET|Ewing\s+family)',
        r'(?:rhabdomyosarcoma|RMS)',
        r'(?:osteosarcoma|osteogenic\s+sarcoma)',
        r'(?:chondrosarcoma|myxoid\s+chondrosarcoma)',
        r'(?:angiosarcoma|hemangiosarcoma)',
        r'(?:Kaposi\'?s?\s+sarcoma)',
        r'(?:malignant\s+fibrous\s+histiocytoma|MFH|undifferentiated\s+pleomorphic\s+sarcoma|UPS)',
        r'(?:dermatofibrosarcoma\s+protuberans|DFSP)',
        r'(?:clear\s+cell\s+sarcoma|malignant\s+melanoma)',
        r'(?:GIST|gastrointestinal\s+stromal\s+tumor)',
        r'(?:paraganglioma|glomus\s+tumor|chemodectoma)',
        r'(?:pheochromocytoma)',
        r'(?:thymoma|thymic\s+carcinoma)',
        r'(?:mesothelioma|malignant\s+mesothelioma)',
        r'(?:seminoma|dysgerminoma|germinoma)',
        r'(?:hepatocellular\s+carcinoma|HCC|hepatoma)',
        r'(?:cholangiocarcinoma|bile\s+duct\s+cancer)',
        r'(?:pancreatic\s+cancer|pancreatic\s+adenocarcinoma|pancreatic\s+neuroendocrine)',
        r'(?:colorectal\s+cancer|colon\s+cancer|rectal\s+cancer|colorectal\s+adenocarcinoma)',
        r'(?:gastric\s+cancer|stomach\s+cancer|gastric\s+adenocarcinoma)',
        r'(?:esophageal\s+cancer|esophageal\s+carcinoma|esophageal\s+squamous)',
        r'(?:lung\s+cancer|NSCLC|SCLC|non[\s-]small\s+cell|small\s+cell\s+lung|bronchogenic)',
        r'(?:breast\s+cancer|breast\s+carcinoma|mammary\s+carcinoma)',
        r'(?:ovarian\s+cancer|ovarian\s+carcinoma)',
        r'(?:prostate\s+cancer|prostate\s+adenocarcinoma|prostatic\s+carcinoma)',
        r'(?:renal\s+cell\s+carcinoma|RCC|hypernephroma|kidney\s+cancer)',
        r'(?:urothelial\s+carcinoma|bladder\s+cancer|transitional\s+cell\s+carcinoma)',
        r'(?:thyroid\s+cancer|thyroid\s+carcinoma|papillary\s+thyroid|follicular\s+thyroid|medullary\s+thyroid)',
        r'(?:head\s+and\s+neck\s+cancer|HNSCC|squamous\s+cell\s+carcinoma\s+of\s+the\s+head)',
        r'(?:melanoma|malignant\s+melanoma)',
        r'(?:basal\s+cell\s+carcinoma|BCC)',
        r'(?:squamous\s+cell\s+carcinoma|SCC)',
        r'(?:adenoid\s+cystic\s+carcinoma|ACC)',
        r'(?:mucoepidermoid\s+carcinoma|MEC)',
        r'(?:acinic\s+cell\s+carcinoma)',
        r'(?:lymphoma|Hodgkin|non[\s-]Hodgkin|NHL)',
        r'(?:leukemia|leukaemia|acute\s+lymphoblastic|AML|ALL|CML|CLL)',
        r'(?:myeloma|multiple\s+myeloma|plasmacytoma)',
        r'(?:sarcoma|soft\s+tissue\s+sarcoma)',
    ]

    found = []
    for pat in tumor_types:
        m = re.search(pat, text, re.IGNORECASE)
        if m:
            found.append(m.group(0))

    if found:
        return "; ".join(set(found))
    return "NR"


# === MAIN PROCESSING ===

def main():
    results = []
    excluded = []

    # Get all directories sorted
    dirs = sorted([d for d in os.listdir(MINERU_DIR) if os.path.isdir(os.path.join(MINERU_DIR, d))])

    print(f"Found {len(dirs)} directories to process")

    for i, dirname in enumerate(dirs):
        pmid = get_pmid_from_dir(dirname)
        print(f"[{i+1}/{len(dirs)}] Processing {pmid}...", end=" ")

        pmid_dir = os.path.join(MINERU_DIR, dirname)
        text = read_markdown(pmid_dir)

        if text is None:
            print(f"NO MARKDOWN FILE")
            excluded.append({
                "PMID": pmid,
                "Title": dirname,
                "Reason": "No markdown file found"
            })
            continue

        # Exclusion criteria
        if is_review(text):
            print("EXCLUDED (review)")
            excluded.append({
                "PMID": pmid,
                "Title": dirname,
                "Reason": "Review article"
            })
            continue

        if not has_individual_info(text):
            print("EXCLUDED (no individual info)")
            excluded.append({
                "PMID": pmid,
                "Title": dirname,
                "Reason": "No individual patient data"
            })
            continue

        # Check for duplicates (by PMID)
        existing = [r for r in results if r["PMID"] == pmid]
        if existing:
            print("EXCLUDED (duplicate)")
            excluded.append({
                "PMID": pmid,
                "Title": dirname,
                "Reason": "Duplicate PMID"
            })
            continue

        # Extract variables
        age = extract_age(text)
        sex = extract_sex(text)
        grade = extract_grade(text)
        stage = extract_stage(text)
        ihc = extract_ihc(text)
        treatment = extract_treatment(text)
        tumor_change = extract_tumor_change(text)
        meta_label, meta_evidence = extract_metastasis(text)
        recur_label, recur_evidence = extract_recurrence(text)
        tumor_type = extract_tumor_type(text)
        summary = extract_summary(text)

        result = {
            "PMID": pmid,
            "Title_Dir": dirname,
            "Tumor_Type": tumor_type,
            "Age": age,
            "Sex": sex,
            "Grade": grade,
            "Stage": stage,
            "IHC_Markers": ihc,
            "Treatment": treatment,
            "Tumor_Size_Change": tumor_change,
            "Metastasis": meta_label,
            "Metastasis_Evidence": meta_evidence,
            "Recurrence": recur_label,
            "Recurrence_Evidence": recur_evidence,
            "Summary": summary,
        }
        results.append(result)
        print(f"OK (Age={age}, Sex={sex})")

    # === WRITE CSV ===
    fieldnames = ["PMID", "Title_Dir", "Tumor_Type", "Age", "Sex", "Grade", "Stage",
                  "IHC_Markers", "Treatment", "Tumor_Size_Change",
                  "Metastasis", "Metastasis_Evidence", "Recurrence", "Recurrence_Evidence", "Summary"]

    with open(OUTPUT_CSV, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)

    # Write excluded papers
    excl_fieldnames = ["PMID", "Title", "Reason"]
    with open(EXCLUDED_CSV, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=excl_fieldnames)
        writer.writeheader()
        writer.writerows(excluded)

    # Summary
    print(f"\n{'='*60}")
    print(f"Total papers processed: {len(dirs)}")
    print(f"Excluded: {len(excluded)}")
    print(f"  - Reviews: {sum(1 for e in excluded if 'Review' in e['Reason'])}")
    print(f"  - No individual info: {sum(1 for e in excluded if 'individual' in e['Reason'])}")
    print(f"  - Duplicates: {sum(1 for e in excluded if 'Duplicate' in e['Reason'])}")
    print(f"  - Other: {sum(1 for e in excluded if 'No markdown' in e['Reason'])}")
    print(f"Included: {len(results)}")
    print(f"\nOutput CSV: {OUTPUT_CSV}")
    print(f"Excluded CSV: {EXCLUDED_CSV}")

    # === DESCRIPTIVE STATISTICS ===
    print(f"\n{'='*60}")
    print("DESCRIPTIVE STATISTICS:")
    print(f"{'='*60}")

    if results:
        # Age stats
        ages_numerical = []
        for r in results:
            try:
                a = int(r["Age"])
                if 0 < a < 120:
                    ages_numerical.append(a)
            except (ValueError, TypeError):
                pass

        if ages_numerical:
            print(f"\nAge (n={len(ages_numerical)} reported):")
            print(f"  Mean: {sum(ages_numerical)/len(ages_numerical):.1f}")
            print(f"  Median: {sorted(ages_numerical)[len(ages_numerical)//2]}")
            print(f"  Range: {min(ages_numerical)} - {max(ages_numerical)}")
        print(f"  Age not reported: {sum(1 for r in results if r['Age'] == 'NR')}")

        # Sex distribution
        males = sum(1 for r in results if r["Sex"] == "Male")
        females = sum(1 for r in results if r["Sex"] == "Female")
        sex_nr = sum(1 for r in results if r["Sex"] == "NR")
        print(f"\nSex:")
        print(f"  Male: {males} ({males/len(results)*100:.1f}%)")
        print(f"  Female: {females} ({females/len(results)*100:.1f}%)")
        print(f"  Not reported: {sex_nr} ({sex_nr/len(results)*100:.1f}%)")

        # Grade reported
        grade_reported = sum(1 for r in results if r["Grade"] != "NR")
        print(f"\nGrade reported: {grade_reported}/{len(results)} ({grade_reported/len(results)*100:.1f}%)")

        # Stage reported
        stage_reported = sum(1 for r in results if r["Stage"] != "NR")
        print(f"Stage reported: {stage_reported}/{len(results)} ({stage_reported/len(results)*100:.1f}%)")

        # IHC reported
        ihc_reported = sum(1 for r in results if r["IHC_Markers"] != "NR")
        print(f"IHC reported: {ihc_reported}/{len(results)} ({ihc_reported/len(results)*100:.1f}%)")

        # Treatment
        treatment_reported = sum(1 for r in results if r["Treatment"] != "NR" and "mentioned" not in r["Treatment"])
        print(f"Treatment specified: {treatment_reported}/{len(results)} ({treatment_reported/len(results)*100:.1f}%)")

        # Tumor size change
        change_reported = sum(1 for r in results if r["Tumor_Size_Change"] == "Yes")
        print(f"Tumor size change reported: {change_reported}/{len(results)} ({change_reported/len(results)*100:.1f}%)")

        # Metastasis
        meta_yes = sum(1 for r in results if r["Metastasis"] == "metastasis")
        meta_no = sum(1 for r in results if r["Metastasis"] == "no_metastasis")
        print(f"Metastasis: Yes={meta_yes}, No={meta_no}, Total reported={meta_yes+meta_no}/{len(results)} ({(meta_yes+meta_no)/len(results)*100:.1f}%)")

        # Recurrence
        recur_yes = sum(1 for r in results if r["Recurrence"] in ("recurrence", "regrowth/residual"))
        recur_no = sum(1 for r in results if r["Recurrence"] == "no_recurrence")
        print(f"Recurrence: Yes={recur_yes}, No={recur_no}, Total reported={recur_yes+recur_no}/{len(results)} ({(recur_yes+recur_no)/len(results)*100:.1f}%)")


if __name__ == "__main__":
    main()
