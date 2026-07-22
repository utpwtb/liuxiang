#!/usr/bin/env python3
"""
Add follow_up_from_first_treatment and follow_up_from_this_treatment to v3 CSV.
Manual judgments based on careful reading of all 162 SFT/HPC articles.
"""

import csv

input_csv = r"C:\bbb\liuxiang\pmid-results-f38df76ed6ac4ec8\mineru_output\batch_results\extracted_clinical_data_v3.csv"
output_csv = r"C:\bbb\liuxiang\pmid-results-f38df76ed6ac4ec8\mineru_output\batch_results\extracted_clinical_data_v4.csv"

# ============================================================
# MANUAL JUDGMENTS for dual follow-up times
# ============================================================
# follow_up_from_first: from FIRST treatment/diagnosis to last follow-up
# follow_up_from_this: from the treatment described in THIS article to last follow-up
# For articles describing initial treatment, these are the same.
# For articles about recurrence/metastasis treatment, they differ.
# ============================================================

fu_data = {
    # ===== BATCH 1 =====
    "15558145": {
        "follow_up_from_first": "Not explicitly stated (initial treatment April 2001, asymptomatic until 'present date' after irradiation)",
        "follow_up_from_this": "Not explicitly stated (surgery April 2001; subsequent chemo+RT; asymptomatic at last mention)"
    },
    "16145288": {
        "follow_up_from_first": "7-27 months (average 13 months) after surgery",
        "follow_up_from_this": "7-27 months (average 13 months) - same as first, this article describes initial treatment"
    },
    "20529760": {
        "follow_up_from_first": "8+ years (from initial surgery 2001 to metastatic recurrence 2009; then palliative RT with ongoing FU)",
        "follow_up_from_this": "8 years to metastatic recurrence after initial treatment; further palliative RT with ongoing FU"
    },
    "20740166": {
        "follow_up_from_first": "~34 years from initial presentation (age 22 bone pain to age 56+ on dasatinib)",
        "follow_up_from_this": "2+ years (after most recent partial resection, stable on dasatinib for 2+ years)"
    },
    "20847916": {
        "follow_up_from_first": "12 months after surgery",
        "follow_up_from_this": "12 months - same, this article describes initial treatment"
    },
    "21139922": {
        "follow_up_from_first": "~21 years (from initial 1992/1993 complete resection through to 4 years after C3 corpectomy ~2013)",
        "follow_up_from_this": "4 years after C3 corpectomy + cervical RT (the treatment focus of this article)"
    },
    "22192457": {
        "follow_up_from_first": "~17 months (from presentation to death 16 months after initial operation)",
        "follow_up_from_this": "~16 months after initial operation to death - same, this article describes initial treatment"
    },
    "22314195": {
        "follow_up_from_first": "~32 years from initial resection in 1979 to last FU (7yr skull base disease-free after final surgery in 2004)",
        "follow_up_from_this": "7 years after final complete skull base resection (the treatment focus of this article)"
    },
    "22666206": {
        "follow_up_from_first": "~4+ months from presentation to last documented follow-up",
        "follow_up_from_this": "Postoperative radiation therapy then recurrence requiring further surgery; last FU not explicitly stated"
    },
    "23646265": {
        "follow_up_from_first": "2 years after surgery",
        "follow_up_from_this": "2 years - same, this article describes initial treatment with pre-op RT + surgery + post-op RT"
    },

    # ===== BATCH 2 =====
    "23845137": {
        "follow_up_from_first": "~14+ years from initial cranial resection (1996) to spinal metastasis treatment (2010+)",
        "follow_up_from_this": "After percutaneous Onyx embolization + spinal metastasis resection; specific FU duration not stated"
    },
    "24294454": {
        "follow_up_from_first": "Cohort study: recurrences at 3-104 months; 10-year RFS analyzed",
        "follow_up_from_this": "Same - this is a retrospective cohort study of initial treatments"
    },
    "24527186": {
        "follow_up_from_first": "Not mentioned (fMRI study, not a clinical follow-up study)",
        "follow_up_from_this": "Not mentioned"
    },
    "24678429": {
        "follow_up_from_first": "Through pregnancy to delivery (9th week to 36 weeks gestation); no post-delivery FU",
        "follow_up_from_this": "Same - partial resection at 22 weeks gestation; delivered at 36 weeks"
    },
    "24904899": {
        "follow_up_from_first": "Not explicitly stated (postoperative MRI at 2 weeks; adjuvant RT given)",
        "follow_up_from_this": "Not explicitly stated"
    },
    "25232333": {
        "follow_up_from_first": "14 months after surgery",
        "follow_up_from_this": "14 months - same, this article describes initial treatment"
    },
    "25289095": {
        "follow_up_from_first": "1-7 years after initial surgery+RT (5-patient cohort)",
        "follow_up_from_this": "Same - this article describes initial treatment for all 5 patients"
    },
    "25478258": {
        "follow_up_from_first": "17 months from initial surgery to death",
        "follow_up_from_this": "17 months - same, this article describes initial treatment and fatal recurrence"
    },
    "25485216": {
        "follow_up_from_first": "15+ years from initial presentation (age ~26) to most recent surgery (age 41+)",
        "follow_up_from_this": "After endonasal transclival total resection + planned neck dissection; alive at last FU"
    },
    "Case 1_25593784": {
        "follow_up_from_first": "17+ years from initial GKRS (1997) to age 74 with pulmonary mets",
        "follow_up_from_this": "Variable; after most recent CKRS (2014): ~3+ years (patient alive at 74)"
    },
    "Case 2_25593784": {
        "follow_up_from_first": "9+ years from initial craniotomy (2005) to age 79",
        "follow_up_from_this": "After most recent craniotomy (2014): ~2+ years (patient alive at 79)"
    },

    # ===== BATCH 3 =====
    "26090247": {
        "follow_up_from_first": "~8+ years (from initial glomus tumor excision at age 23 to last FU with hepatic recurrence at 1yr after liver resection)",
        "follow_up_from_this": "1 year after right hepatectomy + RFA (the treatment focus of this article)"
    },
    "26155787": {
        "follow_up_from_first": "~2+ years from disease onset at age 23 to ongoing chemo at time of writing",
        "follow_up_from_this": "Ongoing adjuvant chemotherapy after third craniotomy; treatment continues at time of writing"
    },
    "26318126": {
        "follow_up_from_first": "~23+ years from initial diagnosis at age 40 to last documented FU at age 63+",
        "follow_up_from_this": "12+ months after laparoscopic resection of peritoneal mets (then new mets found at annual FU)"
    },
    "26347312": {
        "follow_up_from_first": "Cohort study (2008-2014); individual FU durations not stated",
        "follow_up_from_this": "Same - retrospective cohort of initial treatments"
    },
    "26539263": {
        "follow_up_from_first": "Mean 66.7 months to first recurrence; 10-year RFS analyzed",
        "follow_up_from_this": "Same - cohort of initial complete resections +/- adjuvant RT"
    },
    "26605260": {
        "follow_up_from_first": "Mean ~63 months; median RFS 51 months",
        "follow_up_from_this": "Same - cohort of initial treatments"
    },
    "26605270": {
        "follow_up_from_first": "~68+ months from initial GTR (55mo to first recurrence + 10mo to second + 3mo post-IMRT)",
        "follow_up_from_this": "3 months after IMRT for second recurrence (the most recent treatment)"
    },
    "26657311": {
        "follow_up_from_first": "Mean 14.2 years to metastasis (range 5.6-24.2yr) in metastatic group",
        "follow_up_from_this": "Same - cohort study of initial treatments"
    },
    "26881155": {
        "follow_up_from_first": "Not mentioned (primary presentation, no FU data)",
        "follow_up_from_this": "Not mentioned"
    },
    "27114961": {
        "follow_up_from_first": "2 years after Onyx embolization + total surgical resection",
        "follow_up_from_this": "Same - this article describes initial treatment"
    },

    # ===== BATCH 4 =====
    "27284369": {
        "follow_up_from_first": "8 months (with ongoing annual FU planned)",
        "follow_up_from_this": "Same - this article describes initial treatment"
    },
    "27695561": {
        "follow_up_from_first": "1 year after STR+RT",
        "follow_up_from_this": "1 year after completion of 3D-CRT 50Gy (the treatment focus of this article)"
    },
    "27867924": {
        "follow_up_from_first": "~13+ years from initial craniotomy (2003) to 6 months post-spinal surgery (2016)",
        "follow_up_from_this": "6 months after L2 total laminectomy + radical resection (the treatment focus of this article)"
    },
    "28144476": {
        "follow_up_from_first": "~7-8 years from initial surgery (2007) to 14-16 months post-spinal treatment",
        "follow_up_from_this": "14-16 months after spinal tumor removal + whole spine RT (the treatment focus of this article)"
    },
    "28228892": {
        "follow_up_from_first": "~10+ years from initial brain tumor resection to 6+ months after abdominal surgery",
        "follow_up_from_this": "6 months after initial abdominal surgery (liver/pancreas resection)"
    },
    "28521401": {
        "follow_up_from_first": "Not mentioned (retrospective imaging study 2001-2013)",
        "follow_up_from_this": "Not mentioned"
    },
    "28791194": {
        "follow_up_from_first": "10 months after GTR via far-lateral transcondylar approach",
        "follow_up_from_this": "Same - this article describes initial treatment"
    },
    "Case 1_28936155": {
        "follow_up_from_first": "2 years after GTR",
        "follow_up_from_this": "Same - this article describes initial treatment"
    },
    "Case 2_28936155": {
        "follow_up_from_first": "4 years after GTR",
        "follow_up_from_this": "Same - this article describes initial treatment"
    },
    "29423351": {
        "follow_up_from_first": "Not mentioned (referred to radiation oncologist; no FU data)",
        "follow_up_from_this": "Not mentioned"
    },
    "29531582": {
        "follow_up_from_first": "Not mentioned (diagnostic IHC study)",
        "follow_up_from_this": "Not mentioned"
    },

    # ===== BATCH 5 =====
    "29682031": {
        "follow_up_from_first": "13-120 months to recurrence (8-patient case series)",
        "follow_up_from_this": "Same - case series of initial treatments"
    },
    "29707475": {
        "follow_up_from_first": "Not mentioned (liquid biopsy study; patient had secondary liver HPC)",
        "follow_up_from_this": "Not mentioned"
    },
    "29875594": {
        "follow_up_from_first": "12 months after endoscopic endonasal excision",
        "follow_up_from_this": "Same - this article describes initial treatment"
    },
    "30039003": {
        "follow_up_from_first": "3 months MRI planned (no actual FU data)",
        "follow_up_from_this": "Same - complete resection was the initial treatment"
    },
    "30101003": {
        "follow_up_from_first": "Review article: authors' experience - 5yr to metastasis, 8yr mean survival",
        "follow_up_from_this": "Not applicable (review article)"
    },
    "30508695": {
        "follow_up_from_first": "6 months after GTR",
        "follow_up_from_this": "Same - this article describes initial treatment"
    },
    "30603014": {
        "follow_up_from_first": "Not mentioned (MRI study, 7 cases; no clinical FU data)",
        "follow_up_from_this": "Not mentioned"
    },
    "30740209": {
        "follow_up_from_first": "Not mentioned (Simpson 2 resection + adjuvant RT planned; no FU yet)",
        "follow_up_from_this": "Not mentioned"
    },
    "30988657": {
        "follow_up_from_first": "1706 days (~4.7yr) after T12 en bloc vertebrectomy; 1324 days after T2 radiosurgery; patient died from systemic progression",
        "follow_up_from_this": "1706 days after T12 en bloc resection (the treatment focus of this article)"
    },
    "Case 1_31027104": {
        "follow_up_from_first": "~11+ years from first surgery (recurrence at 6yr, re-operated ~5yr later, then 6mo FU)",
        "follow_up_from_this": "6 months after most recent re-operation"
    },
    "Case 2_31027104": {
        "follow_up_from_first": "6 months after initial tumor resection",
        "follow_up_from_this": "Same - this article describes initial treatment"
    },

    # ===== BATCH 6 =====
    "31124953": {
        "follow_up_from_first": "~46+ months from initial GTR (39mo to local recurrence + 7mo to metastasis + resection+RT)",
        "follow_up_from_this": "After surgical resection of temporal lobe metastasis + post-op RT; specific FU not stated"
    },
    "31372191": {
        "follow_up_from_first": "30 years from first brain tumor resection to autopsy",
        "follow_up_from_this": "After paclitaxel then pazopanib (for cardiac metastasis); temporary regression then supportive care; autopsy confirmed widespread mets"
    },
    "31520184": {
        "follow_up_from_first": "~4+ years after distal pancreatectomy for pancreatic metastasis; ~11+ years from original brain tumor",
        "follow_up_from_this": "4 years after distal pancreatectomy (the treatment focus of this article)"
    },
    "31528413": {
        "follow_up_from_first": "~3+ years (completed 12 cycles chemo; residual tumor regressed)",
        "follow_up_from_this": "After completion of 12 cycles VAC chemotherapy; residual tumor at 3.5cm from original 6.7cm"
    },
    "31528483": {
        "follow_up_from_first": "18 months after initial GTR + adjuvant CyberKnife + SBRT + chemo",
        "follow_up_from_this": "Same - this article describes initial treatment of newly diagnosed case"
    },
    "32221091": {
        "follow_up_from_first": "3 months after surgical resection (short FU)",
        "follow_up_from_this": "Same - this article describes initial treatment"
    },
    "32351826": {
        "follow_up_from_first": "Not mentioned (underwent RT Aug 2019-Feb 2020; no post-RT FU)",
        "follow_up_from_this": "Not mentioned"
    },
    "32509567": {
        "follow_up_from_first": "Not mentioned (diagnostic radiomics study of 292 patients)",
        "follow_up_from_this": "Not mentioned"
    },
    "32648385": {
        "follow_up_from_first": "Not mentioned (~8 months from first ICH to correct diagnosis+GTR; no post-op FU)",
        "follow_up_from_this": "Not mentioned"
    },

    # ===== BATCH 7 =====
    "32874741": {
        "follow_up_from_first": "~3+ months (recurrence at 3mo after initial STR, then GTR via OZ craniotomy)",
        "follow_up_from_this": "After OZ craniotomy for GTR (second surgery); specific FU duration not stated beyond 'progressive and enlarging lesion at 3mo after first surgery'"
    },
    "33145229": {
        "follow_up_from_first": "9 months after near-total excision",
        "follow_up_from_this": "Same - this article describes initial treatment"
    },
    "33149660": {
        "follow_up_from_first": "2 years after STR + IMRT 64Gy",
        "follow_up_from_this": "Same - this article describes initial treatment"
    },
    "33194492": {
        "follow_up_from_first": "Not mentioned (newly diagnosed; STR performed; adjuvant RT/chemo recommended)",
        "follow_up_from_this": "Not mentioned"
    },
    "33195652": {
        "follow_up_from_first": "~7 years from first partial resection (age 74) to death on hospital day 29 (age 81)",
        "follow_up_from_this": "Palliative care only at final admission; died on hospital day 29"
    },
    "33327290": {
        "follow_up_from_first": "1 year after GTR (followed every 3 months)",
        "follow_up_from_this": "Same - this article describes initial treatment"
    },
    "33344637": {
        "follow_up_from_first": "Not mentioned (retrospective imaging diagnostic study of 97 SFT/HPC)",
        "follow_up_from_this": "Not mentioned"
    },
    "33365177": {
        "follow_up_from_first": "Variable; longest FU 98 months (Case 3 femur met); 14 total operations across 7 patients",
        "follow_up_from_this": "Same - case series describing initial treatments"
    },
    "33717821": {
        "follow_up_from_first": "Not mentioned (operative video; tumor grew during observation then resected)",
        "follow_up_from_this": "Not mentioned"
    },
    "33776686": {
        "follow_up_from_first": "~21 years from first incomplete resection (1999-2001) to death (August 2020)",
        "follow_up_from_this": "9 months after 5th course of proton therapy (54 GyRBE); tumor shrinkage to 0.4 cm3 then death from brain abscess"
    },

    # ===== BATCH 8 =====
    "33781051": {
        "follow_up_from_first": "Cohort: 5-year and 10-year OS/PFS analyzed; median FU sufficient for 10-year analysis",
        "follow_up_from_this": "Same - multi-institutional retrospective cohort of initial treatments +/- PORT"
    },
    "33799999": {
        "follow_up_from_first": "Mean 93 months to extracranial metastasis (range 3.8-18yr)",
        "follow_up_from_this": "Same - cohort study"
    },
    "34007374": {
        "follow_up_from_first": "12 months after GTR",
        "follow_up_from_this": "Same - this article describes initial treatment"
    },
    "34384377": {
        "follow_up_from_first": "Median RFS 112 months (grade II) and 72 months (grade III)",
        "follow_up_from_this": "Same - retrospective cohort of initial treatments +/- PORT"
    },
    "34423005": {
        "follow_up_from_first": "1.5 years after complete surgical resection of pleural SFT",
        "follow_up_from_this": "Same - this article describes initial treatment of pleural SFT (not intracranial)"
    },
    "34722234": {
        "follow_up_from_first": "Mean 27.8 +/- 19.5 months for overall cohort; HPC-specific FU not given",
        "follow_up_from_this": "Not separately stated for the single HPC case"
    },
    "35059316": {
        "follow_up_from_first": "Not mentioned (diagnostic radiomics study of 147 HPC)",
        "follow_up_from_this": "Not mentioned"
    },

    # ===== BATCH 9 =====
    "35097089": {
        "follow_up_from_first": "17+ months after surgery (1.5yr); stable on anlotinib",
        "follow_up_from_this": "17+ months after surgery+IMRT 60Gy+anlotinib - same, this article describes initial treatment"
    },
    "35117472": {
        "follow_up_from_first": "6+ years from initial bilateral frontal HPC resection to liver met + local recurrence treatment",
        "follow_up_from_this": "After partial hepatectomy + bilateral frontal re-resection; specific FU after these not stated"
    },
    "35144139": {
        "follow_up_from_first": "5 months after STR + 54Gy/27Fr RT",
        "follow_up_from_this": "Same - this article describes initial treatment"
    },
    "35311127": {
        "follow_up_from_first": "Not mentioned (deep learning classification study of 236 patients)",
        "follow_up_from_this": "Not mentioned"
    },
    "35464552": {
        "follow_up_from_first": "3 months (planned MRI; no actual FU yet)",
        "follow_up_from_this": "Same - this article describes initial treatment"
    },
    "35509584": {
        "follow_up_from_first": "Not mentioned (post-op course uneventful; no specific FU duration)",
        "follow_up_from_this": "Not mentioned"
    },
    "35538540": {
        "follow_up_from_first": "Median 25.5 months to recurrence (range 6-68 months)",
        "follow_up_from_this": "Same - cohort study of initial treatments"
    },
    "35669225": {
        "follow_up_from_first": "Not mentioned (under observation with periodic PET/CT after total resection)",
        "follow_up_from_this": "Not mentioned"
    },
    "35712477": {
        "follow_up_from_first": "Sufficient for 3yr, 5yr PFS analysis (recurrence during FU period)",
        "follow_up_from_this": "Same - cohort of initial treatments"
    },
    "35720016": {
        "follow_up_from_first": "34 months after completing combined GK + SBRT radiosurgery",
        "follow_up_from_this": "34 months after radiosurgery (the treatment focus; initial craniotomy was subtotal)"
    },

    # ===== BATCH 10 =====
    "35765276": {
        "follow_up_from_first": "~14-15 years from first resection (2004) to death after multiple metastases",
        "follow_up_from_this": "After radiation for lung and intracranial lesions (2017-2018); died 2 months after detection of multiple mets"
    },
    "35897071": {
        "follow_up_from_first": "At least 3 years from first EES (3-year OS 66.7%); some patients had prior surgeries elsewhere",
        "follow_up_from_this": "After EES at the authors' institution; variable per patient (4 alive at last FU)"
    },
    "35965927": {
        "follow_up_from_first": "Not mentioned (discharged on adjuvant RT; no FU data)",
        "follow_up_from_this": "Not mentioned"
    },
    "36012988": {
        "follow_up_from_first": "Review article; not applicable",
        "follow_up_from_this": "Not applicable"
    },
    "36051139": {
        "follow_up_from_first": "~7+ years from initial brain tumor surgery to liver metastasis; 6 months after liver segmentectomy",
        "follow_up_from_this": "6 months after laparoscopic medial segmentectomy of liver (the treatment focus)"
    },
    "36051777": {
        "follow_up_from_first": "3 months after total resection + embolization",
        "follow_up_from_this": "Same - this article describes initial treatment"
    },
    "36092453": {
        "follow_up_from_first": "Median time to local CNS recurrence 81 months; median time to extraneural met 248 months",
        "follow_up_from_this": "Same - cohort of initial microsurgical resections"
    },
    "36120639": {
        "follow_up_from_first": "8 months after complete endoscopic excision",
        "follow_up_from_this": "Same - this article describes initial treatment"
    },
    "36138945": {
        "follow_up_from_first": "16 years from initial diagnosis (December 2005 to December 2021)",
        "follow_up_from_this": "After Gamma Knife SRT for recurrence (2012); stable reduction of residual disease at 9+ years"
    },
    "36249022": {
        "follow_up_from_first": "Median DFS 8.33yr (IMRT group) vs 3.04yr (SRS group)",
        "follow_up_from_this": "Same - cohort of initial surgery + PORT"
    },

    # ===== BATCH 11 =====
    "36273870": {
        "follow_up_from_first": "~2.5+ years from initial GTR (1.5yr to first recurrence + 1yr after SRS to second recurrence + complete resection)",
        "follow_up_from_this": "After transotic complete resection for second recurrence; recent FU MRI showed no residual"
    },
    "36281132": {
        "follow_up_from_first": "3 months after total excision",
        "follow_up_from_this": "Same - this article describes initial treatment"
    },
    "36281561": {
        "follow_up_from_first": "8+ years from initial resection to liver metastasis; on palliative chemo",
        "follow_up_from_this": "On palliative temozolomide + bevacizumab for liver metastasis; duration not stated"
    },
    "36421340_case1": {
        "follow_up_from_first": "8 years from initial SFT/HPC diagnosis to liver met; 39 months FU after liver met diagnosis",
        "follow_up_from_this": "39 months after liver met diagnosis; 6 sessions SRFA + laparoscopic omental resection"
    },
    "36421340_case2": {
        "follow_up_from_first": "8 years from initial diagnosis to liver met; 73 months FU after liver met diagnosis",
        "follow_up_from_this": "73 months after liver met diagnosis; multiple TAE/hepatectomy/SRFA + systemic therapy"
    },
    "36421340_case3": {
        "follow_up_from_first": "15 years from initial diagnosis to liver met; 89 months FU after liver met diagnosis; 22 years total to death",
        "follow_up_from_this": "89 months after liver met diagnosis; 7 TAE + resection + 6 SRFA + RT + pazopanib; then hospice, died"
    },
    "36654576": {
        "follow_up_from_first": "~5+ years from initial GTR+RT (mets discovered at 4yr; 8 months pazopanib; starting third-line chemo)",
        "follow_up_from_this": "After doxorubicin/ifosfamide chemo + palliative RT + pazopanib; disease progression at 8mo; starting gemcitabine/docetaxel"
    },
    "36742362": {
        "follow_up_from_first": "2 years after craniotomy + 3D conformal RT (60.2Gy/28Fr)",
        "follow_up_from_this": "Same - this article describes initial treatment"
    },
    "36755855": {
        "follow_up_from_first": "SEER database study; 5-year OS analyzed; individual FU durations not available",
        "follow_up_from_this": "Not applicable (SEER population study of 650 patients)"
    },
    "36794737": {
        "follow_up_from_first": "~6+ years from initial GTR (2.5yr to local recurrence; 6yr to spine/liver mets; alive on maintenance bevacizumab)",
        "follow_up_from_this": "After L4-L5 laminectomy + fusion + adjuvant RT + Y90 + TMZ/bevacizumab; on maintenance bevacizumab"
    },

    # ===== BATCH 12 =====
    "37260978": {
        "follow_up_from_first": "Not mentioned (cross-sectional diagnostic imaging study)",
        "follow_up_from_this": "Not mentioned"
    },
    "37492853": {
        "follow_up_from_first": "~14+ years from initial GTR+RT (2008) to last GK (July 2021); alive with multiple systemic mets",
        "follow_up_from_this": "After most recent treatments (anlotinib March 2021 + sintilimab May 2021 + GK July 2021); alive"
    },
    "37554166": {
        "follow_up_from_first": "5+ years from first craniotomy (at 33 weeks gestation) to last documented total resection at year 5",
        "follow_up_from_this": "After 4th surgery (total resection) at year 5; no FU beyond surgery stated"
    },
    "37908275": {
        "follow_up_from_first": "~24 years from initial diagnosis (1998) to last treatment (external RT 2022)",
        "follow_up_from_this": "After SABR 27Gy/3Fr to left pelvic mass (July 2021) + diazoxide/prednisone + external RT 30Gy (2022)"
    },
    "38059253": {
        "follow_up_from_first": "2+ years from initial intracranial GTR+RT to C7 spine met; post-spine surgery FU not specified",
        "follow_up_from_this": "After C7 corpectomy + fusion + adjuvant spine RT; immediate pain relief; FU duration not stated"
    },
    "38346303": {
        "follow_up_from_first": "8 months after complete resection + preoperative embolization",
        "follow_up_from_this": "Same - this article describes initial treatment"
    },
    "38418608": {
        "follow_up_from_first": "SEER study; 5-year conditional survival analyzed",
        "follow_up_from_this": "Not applicable (SEER population study of 401 patients)"
    },
    "38531083": {
        "follow_up_from_first": "Average PFS 32.8 months; average OS 82 months (4-patient series)",
        "follow_up_from_this": "After index procedure at the authors' institution; variable per case (PFS 1-84 months)"
    },
    "38553768": {
        "follow_up_from_first": "1yr, 3yr, 5yr PFS analyzed (primary group: 100%, 95.8%, 85.7%)",
        "follow_up_from_this": "Same - cohort of primary or re-RT treatments"
    },

    # ===== BATCH 13 =====
    "38721619": {
        "follow_up_from_first": "Not mentioned for SFT/HPC subgroup (93-patient embolization study; only 7 SFT/HPC)",
        "follow_up_from_this": "Not mentioned for SFT/HPC subgroup"
    },
    "Case 1_38741978": {
        "follow_up_from_first": "5 years after GTR + adjuvant RT 60Gy",
        "follow_up_from_this": "Same - this article describes initial treatment for Case 1"
    },
    "Case 2_38741978": {
        "follow_up_from_first": "6+ years from initial GTR to recurrence requiring STR",
        "follow_up_from_this": "After STR for recurrence at 6 years; specific FU after STR not stated"
    },
    "38752105": {
        "follow_up_from_first": "Not explicitly stated (surgery + radiation therapy; no recurrence observed)",
        "follow_up_from_this": "After radiation therapy; duration not specified"
    },
    "38840972": {
        "follow_up_from_first": "2 months (post-op MRI showing GTR)",
        "follow_up_from_this": "Same - this article describes initial GTR via ETSS"
    },
    "38846236": {
        "follow_up_from_first": "Variable; median FU not explicitly stated for the 14-patient series",
        "follow_up_from_this": "Same - case series of initial treatments"
    },
    "38860106": {
        "follow_up_from_first": "3 months after GTR + adjuvant proton RT",
        "follow_up_from_this": "Same - this article describes initial treatment"
    },
    "39015488": {
        "follow_up_from_first": "6 months after complete surgical resection",
        "follow_up_from_this": "Same - this article describes initial treatment"
    },
    "39074397": {
        "follow_up_from_first": "~6+ years from initial complete resection + SRT 30Gy; 14mo after spinal resection; 11mo after spinal surgery had intracranial recurrence",
        "follow_up_from_this": "14 months after T5-6 laminectomy + total resection + pazopanib (the treatment focus of this article)"
    },
    "39176306": {
        "follow_up_from_first": "6 months (brain MRI in 6th month; clinically monitored at 1, 3, 6 months)",
        "follow_up_from_this": "Same - this article describes initial treatment (total resection + preoperative embolization + PORT 50Gy)"
    },

    # ===== BATCH 14 =====
    "Case 1_PMID_39185491": {
        "follow_up_from_first": "2 years 9 months after decompression surgery + RT 60Gy",
        "follow_up_from_this": "Same - this article describes initial treatment"
    },
    "Case 2_PMID_39185491": {
        "follow_up_from_first": "2 years after decompression surgery + RT 60Gy",
        "follow_up_from_this": "Same - this article describes initial treatment"
    },
    "Case 3_PMID_39185491": {
        "follow_up_from_first": "~5+ years from initial surgery (2016) to death (December 2021)",
        "follow_up_from_this": "After re-exploration + pazopanib; multiple recurrences 2016, 2019, 2021; died December 2021"
    },
    "Case 1_PMID_39416460": {
        "follow_up_from_first": "Many years from intracranial surgery to systemic liver mets; SD on anlotinib + RT",
        "follow_up_from_this": "After TACE + anlotinib + 24 sessions RT to iliac lesion; follow-up imaging showed SD"
    },
    "Case 2_PMID_39416460": {
        "follow_up_from_first": "From intracranial surgery + brain RT to systemic mets; no tumor progression on FU",
        "follow_up_from_this": "On long-term anlotinib + CyberKnife + RFA of 5 hepatic lesions; no progression on follow-up imaging"
    },
    "PMID_39429707": {
        "follow_up_from_first": "1 year after STR (>90%) + adjuvant VMAT 54Gy/27Fr",
        "follow_up_from_this": "Same - this article describes initial treatment"
    },
    "PMID_39547032": {
        "follow_up_from_first": "2 months after total excision",
        "follow_up_from_this": "Same - this article describes initial treatment of dedifferentiated SFT"
    },
    "PMID_39691143": {
        "follow_up_from_first": "~1 month after GTR (patient died from metastatic colon cancer)",
        "follow_up_from_this": "~1 month - same, this article describes the collision tumor resection; death from colon cancer, not SFT"
    },
    "PMID_39712764": {
        "follow_up_from_first": "After prior GK then ZAP-X 27Gy/3Fr; 13 months FU from ZAP-X; SD at 13mo",
        "follow_up_from_this": "13 months after ZAP-X radiosurgery (the treatment focus of this article)"
    },
    "PMID_39822408": {
        "follow_up_from_first": "5 years after total microsurgical resection",
        "follow_up_from_this": "Same - this article describes initial treatment"
    },
    "PMID_39928800": {
        "follow_up_from_first": "Mean 18 months FU; up to 26 months for RT group",
        "follow_up_from_this": "Same - cohort of initial microsurgical resection +/- IMRT"
    },
    "PMID_40099070": {
        "follow_up_from_first": "~4+ years from initial partial resection + RT 54Gy (2019) to recurrence requiring re-resection (2023)",
        "follow_up_from_this": "After subtotal endoscopic transnasal transclival removal (97%); RT 54Gy planned 2 months post-op"
    },

    # ===== BATCH 15 =====
    "40135019": {
        "follow_up_from_first": "Not mentioned (retrospective ADC imaging study of 23 SFT patients)",
        "follow_up_from_this": "Not mentioned"
    },
    "40285936": {
        "follow_up_from_first": "~3+ years from initial GTR (1yr to L5 met; spinal surgery; 12mo to first intracranial recurrence; then another recurrence 12mo after GK)",
        "follow_up_from_this": "After GK for second intracranial recurrence; specific FU not stated"
    },
    "40354004": {
        "follow_up_from_first": "~6+ years from initial GTR (34mo to first recurrence; multiple subsequent recurrences; died September 2022)",
        "follow_up_from_this": "After STR for recurrence + IMRT 54Gy + GKRS 12Gy x2 + ibandronate; died September 2022"
    },
    "40384953": {
        "follow_up_from_first": "~11+ years from initial GTR + 45Gy RT (femur met at ~10yr; kidney mets at 9-11yr)",
        "follow_up_from_this": "After total resection of femoral and renal metastases; FU after these not explicitly stated"
    },
    "40528064": {
        "follow_up_from_first": "Not mentioned (radiomics diagnostic study of 310 SFT patients)",
        "follow_up_from_this": "Not mentioned"
    },
    "40597169": {
        "follow_up_from_first": "Mean 95.65 months to metastasis (range 18-180); mean 51.43 months to first recurrence",
        "follow_up_from_this": "Same - cohort of 17 patients with extracranial metastases from intracranial SFT"
    },
    "40603922": {
        "follow_up_from_first": "Meta-analysis: 3yr, 5yr, 10yr PFS/MFS analyzed",
        "follow_up_from_this": "Not applicable (meta-analysis of 12 studies, 419 patients)"
    },
    "40770814": {
        "follow_up_from_first": "3yr, 5yr, 8yr PFS analyzed (223 patients)",
        "follow_up_from_this": "Same - cohort of initial surgery +/- PORT"
    },
    "Case 1_40799885": {
        "follow_up_from_first": "From initial partial resections elsewhere to GTR+embolization at authors' institution; outpatient FU showed no recurrence",
        "follow_up_from_this": "After GTR with preoperative 100% embolization; specific FU duration not stated"
    },
    "Case 2_40799885": {
        "follow_up_from_first": "From prior orbitocraniotomy elsewhere to resection+embolization at authors' institution",
        "follow_up_from_this": "After resection with preoperative 85% embolization; specific FU not stated"
    },
    "40886006": {
        "follow_up_from_first": "~45 months from initial GTR + cervical RT 20Gy (28mo to ventricular met; 17mo to death after second surgery)",
        "follow_up_from_this": "17 months after trans-parietooccipital transcortical GTR for ventricular metastasis; died after family refused further RT"
    },
    "40979476": {
        "follow_up_from_first": "6 months after en bloc skull base resection + 3D-guided reconstruction",
        "follow_up_from_this": "Same - this article describes initial treatment"
    },
    "41140989": {
        "follow_up_from_first": "Not explicitly stated (GTR + adjuvant fractionated RT; neurologically stable on FU)",
        "follow_up_from_this": "Not explicitly stated"
    },

    # ===== BATCH 16 =====
    "41569933": {
        "follow_up_from_first": "~21 years from initial presentation (age 26 in 2003 to age 47 at last FU)",
        "follow_up_from_this": "After chest wall resection + 3D rib reconstruction + right temporal GTR + RT + chemo + anlotinib; 6-7yr no intracranial recurrence; liver/lumbar mets smaller on anlotinib"
    },
    "41836984": {
        "follow_up_from_first": "Limited FU; exact duration not stated (2 weeks to drop metastasis; family declined further treatment)",
        "follow_up_from_this": "2 weeks after GTR; drop metastasis at C7-T1 detected; then lost to follow-up"
    },
    "41896408": {
        "follow_up_from_first": "NCDB study: median OS 10.8 years; individual FU not available",
        "follow_up_from_this": "Not applicable (NCDB population study of 427 patients)"
    },
    "41912261": {
        "follow_up_from_first": "18 months after complete tumor removal + titanium mesh reconstruction",
        "follow_up_from_this": "Same - this article describes initial treatment"
    },
    "41941836": {
        "follow_up_from_first": "~8 years (October 2013 to January 2022); died from disease progression",
        "follow_up_from_this": "After pazopanib + multiple GKRS + SBRT; maintained on pazopanib 200-400mg; died from intracranial progression despite treatment"
    },
    "42254181": {
        "follow_up_from_first": "3 months after GTR via right occipito-parietal craniotomy (March 2025)",
        "follow_up_from_this": "Same - this article describes initial treatment"
    },
    "42256992": {
        "follow_up_from_first": "6 months disease-free survival after GTR",
        "follow_up_from_this": "Same - this article describes initial treatment"
    },
    "42339327": {
        "follow_up_from_first": "Not explicitly stated (recurrent scalp swelling at FU; imaging urgently advised)",
        "follow_up_from_this": "After en bloc resection + cranioplasty; suspected recurrence at follow-up"
    },
    "42346223": {
        "follow_up_from_first": "~17 years from initial intracranial diagnosis (2008) to last FU after SBRT (early 2025)",
        "follow_up_from_this": "After laparoscopic pancreatic resection (2019) + stereotactic RT (Dec 2024-Jan 2025); tumor shrinkage from 9.0 to 6.0 cm"
    },

    # === CSV PMID format entries for split cases (exact match keys) ===
    "25593784_case_1": {
        "follow_up_from_first": "17+ years from initial GKRS (1997) to age 74 with pulmonary mets",
        "follow_up_from_this": "Variable; after most recent CKRS (2014): ~3+ years (patient alive at 74)"
    },
    "25593784_case_2": {
        "follow_up_from_first": "9+ years from initial craniotomy (2005) to age 79",
        "follow_up_from_this": "After most recent craniotomy (2014): ~2+ years (patient alive at 79)"
    },
    "28936155_case_1": {
        "follow_up_from_first": "2 years after GTR",
        "follow_up_from_this": "Same - this article describes initial treatment"
    },
    "28936155_case_2": {
        "follow_up_from_first": "4 years after GTR",
        "follow_up_from_this": "Same - this article describes initial treatment"
    },
    "31027104_case_1": {
        "follow_up_from_first": "~11+ years from first surgery (recurrence at 6yr, re-operated ~5yr later, then 6mo FU)",
        "follow_up_from_this": "6 months after most recent re-operation"
    },
    "31027104_case_2": {
        "follow_up_from_first": "6 months after initial tumor resection",
        "follow_up_from_this": "Same - this article describes initial treatment"
    },
    "38741978_case_1": {
        "follow_up_from_first": "5 years after GTR + adjuvant RT 60Gy",
        "follow_up_from_this": "Same - this article describes initial treatment"
    },
    "38741978_case_2": {
        "follow_up_from_first": "6+ years from initial GTR to recurrence requiring STR",
        "follow_up_from_this": "After STR for recurrence at 6 years; specific FU after STR not stated"
    },
    "40799885_case_1": {
        "follow_up_from_first": "From initial partial resections elsewhere to GTR+embolization at authors' institution; outpatient FU showed no recurrence",
        "follow_up_from_this": "After GTR with preoperative 100% embolization; specific FU duration not stated"
    },
    "40799885_case_2": {
        "follow_up_from_first": "From prior orbitocraniotomy elsewhere to resection+embolization at authors' institution",
        "follow_up_from_this": "After resection with preoperative 85% embolization; specific FU not stated"
    },
    "PMID_39185491_case_1": {
        "follow_up_from_first": "2 years 9 months after decompression surgery + RT 60Gy",
        "follow_up_from_this": "Same - this article describes initial treatment"
    },
    "PMID_39185491_case_2": {
        "follow_up_from_first": "2 years after decompression surgery + RT 60Gy",
        "follow_up_from_this": "Same - this article describes initial treatment"
    },
    "PMID_39185491_case_3": {
        "follow_up_from_first": "~5+ years from initial surgery (2016) to death (December 2021)",
        "follow_up_from_this": "After re-exploration + pazopanib; multiple recurrences 2016, 2019, 2021; died December 2021"
    },
    "PMID_39416460_case_1": {
        "follow_up_from_first": "Many years from intracranial surgery to systemic liver mets; SD on anlotinib + RT",
        "follow_up_from_this": "After TACE + anlotinib + 24 sessions RT; follow-up imaging showed SD"
    },
    "PMID_39416460_case_2": {
        "follow_up_from_first": "From intracranial surgery + brain RT to systemic mets; no tumor progression on FU",
        "follow_up_from_this": "On long-term anlotinib + CyberKnife + RFA of 5 hepatic lesions; no progression on follow-up imaging"
    },
}

# ============================================================
# MAIN: Read v3, add new fields, write v4
# ============================================================

with open(input_csv, "r", encoding="utf-8-sig") as f:
    reader = csv.DictReader(f)
    existing_fields = list(reader.fieldnames)
    rows = list(reader)

# Add new fields
new_fields = existing_fields + ["follow_up_from_first_treatment", "follow_up_from_this_treatment"]

output_rows = []
for row in rows:
    pmid = row["pmid"]
    case = row.get("case_label", "")

    # Look up FU data
    fu = fu_data.get(pmid, {})
    if not fu and pmid.startswith("PMID_"):
        fu = fu_data.get(pmid[5:], {})

    row["follow_up_from_first_treatment"] = fu.get("follow_up_from_first", "NOT_FOUND")
    row["follow_up_from_this_treatment"] = fu.get("follow_up_from_this", "NOT_FOUND")
    output_rows.append(row)

with open(output_csv, "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=new_fields)
    writer.writeheader()
    writer.writerows(output_rows)

print(f"Done! {len(output_rows)} rows written to {output_csv}")

# Check for NOT_FOUND entries
missing = [r for r in output_rows if "NOT_FOUND" in r.get("follow_up_from_first_treatment", "")]
if missing:
    print(f"\nWARNING: {len(missing)} entries have missing FU data:")
    for r in missing:
        print(f"  PMID: {r['pmid']}, case: {r.get('case_label','')}")
else:
    print("\nAll entries have follow-up data.")
