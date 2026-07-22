#!/usr/bin/env python3
"""
FINAL merge script v2: adds follow_up_time, death_status, splits multi-case articles.
Manual judgments based on careful reading of all 164 article entries.
"""

import json
import csv
import os
import glob

batch_dir = r"C:\bbb\liuxiang\pmid-results-f38df76ed6ac4ec8\mineru_output\batch_results"
output_csv = os.path.join(batch_dir, "extracted_clinical_data_v2.csv")
stats_file = os.path.join(batch_dir, "statistics_v2.txt")

# ============================================================
# COMPREHENSIVE MANUAL JUDGMENTS
# ============================================================
# Each entry now includes: metastasis, recurrence, follow_up_time, death_status
# multi_case_info describes how to split (if needed)
# ============================================================

judgments = {
    # ===== BATCH 1 =====
    "15558145": {
        "metastasis": "not_mentioned", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "Not explicitly stated (patient remains asymptomatic until present date after irradiation)",
        "death_status": "alive",
        "note": "Fast regrowth after partial resection; no metastasis mentioned; alive at last follow-up"
    },
    "16145288": {
        "metastasis": "no", "recurrence": "no", "is_sft_hpc": True,
        "follow_up_time": "7-27 months (average 13 months)",
        "death_status": "not_mentioned",
        "note": "6 SFT patients, all disease-free; death not mentioned"
    },
    "20529760": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "8 years to metastatic recurrence; then palliative RT with ongoing follow-up",
        "death_status": "not_mentioned",
        "note": "Multiple osseous mets 8yr after treatment"
    },
    "20740166": {
        "metastasis": "not_mentioned", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "26+ years from initial presentation (age 22 to 56); stable on dasatinib for 2+ years",
        "death_status": "alive",
        "note": "Multiple recurrences over ~26yr; alive and stable on dasatinib"
    },
    "20847916": {
        "metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
        "follow_up_time": "12 months",
        "death_status": "alive",
        "note": "No growth of residual at 12mo; patient symptom-free"
    },
    "21139922": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "17+ years (14yr to recurrence, 17yr to mets, plus 4yr after C3 corpectomy)",
        "death_status": "alive",
        "note": "Liver+C3 spine mets 17yr later; local recurrence at 14yr; alive at 4yr post-spine surgery"
    },
    "22192457": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "16 months from initial operation to death",
        "death_status": "died",
        "note": "Skull+skeletal mets; rapid recurrence; died 16mo after initial operation"
    },
    "22314195": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "7+ years (no skull base recurrence for 7yr post-op; lung mets increased gradually)",
        "death_status": "alive",
        "note": "Multiple lung mets; at least 5 local recurrences; alive with lung mets at 7yr"
    },
    "22666206": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "4 months (shortest time to intracranial metastasis reported)",
        "death_status": "not_mentioned",
        "note": "Intracranial mets at 4mo; large recurrence; death not explicitly stated"
    },
    "23646265": {
        "metastasis": "no", "recurrence": "no", "is_sft_hpc": True,
        "follow_up_time": "2 years",
        "death_status": "alive",
        "note": "No mets or recurrence at 2yr post-op; asymptomatic and disease-free"
    },

    # ===== BATCH 2 =====
    "23845137": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "1996-2010+ (at least 14 years from initial diagnosis)",
        "death_status": "not_mentioned",
        "note": "L1 spinal metastasis; local recurrences in 2000, 2008"
    },
    "24294454": {
        "metastasis": "no", "recurrence": "yes", "is_sft_hpc": "cohort",
        "follow_up_time": "Mean not explicitly stated; recurrence at 3-104 months; 10-year RFS analyzed",
        "death_status": "not_mentioned",
        "note": "13pt cohort: no distant mets; 46.2% recurrence; overall survival not reported"
    },
    "24527186": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": True,
        "follow_up_time": "Not mentioned (fMRI study, not a clinical follow-up study)",
        "death_status": "not_mentioned",
        "note": "fMRI study; 1 HPC patient; no clinical outcome data"
    },
    "24678429": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": True,
        "follow_up_time": "Through pregnancy (9th week to 36 weeks gestation); no post-delivery follow-up mentioned",
        "death_status": "not_mentioned",
        "note": "23F pregnant; partial resection; no FU beyond delivery"
    },
    "24904899": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": True,
        "follow_up_time": "Not explicitly stated",
        "death_status": "not_mentioned",
        "note": "59M, subtotal resection+RT 5400cGy; no explicit FU duration"
    },
    "25232333": {
        "metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
        "follow_up_time": "14 months",
        "death_status": "alive",
        "note": "Disease-free for 14mo after surgery"
    },
    "25289095": {
        "metastasis": "no", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "1-7 years",
        "death_status": "not_mentioned",
        "note": "5pt: no mets during 1-7yr FU; 1/5 recurred within 4yr"
    },
    "25478258": {
        "metastasis": "not_mentioned", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "17 months to recurrence and death",
        "death_status": "died",
        "note": "Recurred at 17mo with massive hemorrhage; brain death"
    },
    "25485216": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "15+ years from initial presentation",
        "death_status": "alive",
        "note": "Lymph node mets; multiple recurrences; alive, planned neck dissection"
    },
    "25593784": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "Case 1: 17+ years; Case 2: 9+ years",
        "death_status": "alive",
        "note": "Case 1: liver+pulmonary mets, alive at age 74; Case 2: alive at age 79; should split into 2 cases",
        "split_cases": [
            {"case_label": "Case 1", "age": "57-year-old male at initial; 74 at last follow-up", "gender": "Male", "follow_up_time": "17 years", "death_status": "alive",
             "grade": "Initially meningioma WHO I, later revised to SFT; MIB-1 2-5%",
             "metastasis": "yes (liver 13yr, lung 13.5yr)",
             "recurrence": "yes (multiple over 17yr; 5 GKRS + 2 craniotomies)"},
            {"case_label": "Case 2", "age": "70-year-old female at initial; 79 at last follow-up", "gender": "Female", "follow_up_time": "9 years", "death_status": "alive",
             "grade": "Not graded; CD34+, EMA-, GFAP-",
             "metastasis": "not_mentioned",
             "recurrence": "yes (recurred at 3yr and 9yr after initial surgery; 2 craniotomies + 1 GKRS)"}
        ]
    },

    # ===== BATCH 3 =====
    "26090247": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "At least 8 years (7yr to recurrence, 1yr after liver resection with hepatic recurrence)",
        "death_status": "alive",
        "note": "T10 vertebra+liver mets; local recurrence at 7yr"
    },
    "26155787": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "Approximately 2+ years from onset; ongoing chemotherapy at time of writing",
        "death_status": "alive",
        "note": "Bilateral lung+multiple bone mets; rapid recurrence at 4mo; treatment continues"
    },
    "26318126": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "23+ years from initial diagnosis (age 40 to 63+)",
        "death_status": "alive",
        "note": "Peritoneal/liver/bone mets; local recurrence at 14yr; alive with ongoing systemic chemo"
    },
    "26347312": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": "cohort",
        "follow_up_time": "Not explicitly stated (retrospective 2008-2014)",
        "death_status": "not_mentioned",
        "note": "32pt cohort: 1 pulmonary mets; 8 local recurrence"
    },
    "26539263": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": "cohort",
        "follow_up_time": "Mean 66.7 months to first recurrence; 10-year RFS data available",
        "death_status": "not_mentioned",
        "note": "15pt: 1 had pre-existing mets; 3/15 (20%) recurred"
    },
    "26605260": {
        "metastasis": "no", "recurrence": "yes", "is_sft_hpc": "cohort",
        "follow_up_time": "Mean 63 months; median RFS 51 months",
        "death_status": "not_mentioned",
        "note": "17pt cohort: no distant mets; 5/17 (29.4%) recurrence"
    },
    "26605270": {
        "metastasis": "not_mentioned", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "At least 68 months (55mo to first recurrence + 10mo to second + 3mo post-IMRT)",
        "death_status": "alive",
        "note": "63F, two recurrences; alive after IMRT"
    },
    "26657311": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": "cohort",
        "follow_up_time": "Mean 14.2 years to metastasis (range 5.6-24.2yr)",
        "death_status": "not_mentioned",
        "note": "19pt: 10/19 had extracranial mets; 7/10 recurred before mets"
    },
    "26881155": {
        "metastasis": "no", "recurrence": "not_mentioned", "is_sft_hpc": True,
        "follow_up_time": "Not mentioned",
        "death_status": "not_mentioned",
        "note": "Negative metastatic workup; primary presentation only"
    },
    "27114961": {
        "metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
        "follow_up_time": "2 years",
        "death_status": "alive",
        "note": "No recurrence at 2yr FU after embolization+GTR"
    },

    # ===== BATCH 4 =====
    "27284369": {
        "metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
        "follow_up_time": "8 months (follow-up every 12 months planned thereafter)",
        "death_status": "alive",
        "note": "No recurrence at 8mo FU"
    },
    "27695561": {
        "metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
        "follow_up_time": "1 year",
        "death_status": "alive",
        "note": "No progression at 1yr FU after STR+RT 50Gy"
    },
    "27867924": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "13 years from initial diagnosis (2003-2016); 6 months post-spinal surgery",
        "death_status": "alive",
        "note": "L2 spinal mets at 13yr; multiple intracranial recurrences; recurrence-free 6mo after spine surgery"
    },
    "28144476": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "Approximately 7-8 years (2007-2013 + 14-16mo post-spinal treatment)",
        "death_status": "alive",
        "note": "Intraspinal dissemination; intracranial recurrence at 6yr; free from new symptoms at last FU"
    },
    "28228892": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "Approximately 10+ years from brain tumor to abdominal mets; 6mo post-abdominal surgery",
        "death_status": "alive",
        "note": "Multiorgan mets; pancreatic tail recurrence at 6mo; alive"
    },
    "28521401": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": "cohort",
        "follow_up_time": "Not mentioned (retrospective 2001-2013)",
        "death_status": "not_mentioned",
        "note": "18pt imaging study; no individual outcome data"
    },
    "28791194": {
        "metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
        "follow_up_time": "10 months",
        "death_status": "alive",
        "note": "No recurrence at 10mo FU"
    },
    "28936155": {
        "metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
        "follow_up_time": "Case 1: 2 years; Case 2: 4 years",
        "death_status": "alive",
        "note": "2 cases; both alive without recurrence; should split",
        "split_cases": [
            {"case_label": "Case 1", "age": "59-year-old man", "gender": "Male", "follow_up_time": "2 years", "death_status": "alive",
             "grade": "Not explicitly mentioned", "metastasis": "not_mentioned", "recurrence": "no"},
            {"case_label": "Case 2", "age": "54-year-old man", "gender": "Male", "follow_up_time": "4 years", "death_status": "alive",
             "grade": "Not explicitly mentioned", "metastasis": "not_mentioned", "recurrence": "no"}
        ]
    },
    "29423351": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": True,
        "follow_up_time": "Not mentioned (referred to radiation oncologist)",
        "death_status": "not_mentioned",
        "note": "33F, GTR; referred for adjuvant RT; no FU data"
    },
    "29531582": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": "cohort",
        "follow_up_time": "Not mentioned (diagnostic IHC study)",
        "death_status": "not_mentioned",
        "note": "Diagnostic IHC study of 10 HPC; no clinical outcome data"
    },

    # ===== BATCH 5 =====
    "29682031": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": "cohort",
        "follow_up_time": "13-120 months to recurrence",
        "death_status": "died",
        "note": "8pt: Case 4 died with widespread mets; 4/8 recurred; at least 1 death"
    },
    "29707475": {
        "metastasis": "yes", "recurrence": "not_mentioned", "is_sft_hpc": True,
        "follow_up_time": "Not mentioned",
        "death_status": "not_mentioned",
        "note": "Patient with secondary liver HPC (metastasis); liquid biopsy study, no clinical FU"
    },
    "29875594": {
        "metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
        "follow_up_time": "12 months",
        "death_status": "alive",
        "note": "Disease-free at 12mo FU"
    },
    "30039003": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": True,
        "follow_up_time": "3 months (scheduled MRI; no actual FU data)",
        "death_status": "not_mentioned",
        "note": "32F, complete resection; FU only planned"
    },
    "30101003": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": "cohort",
        "follow_up_time": "5 years to metastasis (authors' experience); 8 years mean survival",
        "death_status": "not_mentioned",
        "note": "Review article on RT; no individual patient data"
    },
    "30508695": {
        "metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
        "follow_up_time": "6 months",
        "death_status": "alive",
        "note": "Disease-free at 6mo FU"
    },
    "30603014": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": "cohort",
        "follow_up_time": "Not mentioned (MRI study, 7 cases)",
        "death_status": "not_mentioned",
        "note": "7pt MRI study; no clinical outcome data"
    },
    "30740209": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": True,
        "follow_up_time": "Not mentioned (post-operative adjuvant RT planned)",
        "death_status": "not_mentioned",
        "note": "74M, Simpson 2 resection+adjuvant RT planned; no FU data yet"
    },
    "30988657": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "1,706 days (~4.7 years) after T12 en bloc resection; 1,324 days after T2 radiosurgery",
        "death_status": "died",
        "note": "Spine+liver+CNS mets; prior CNS recurrence; died from systemic disease progression"
    },
    "31027104": {
        "metastasis": "not_mentioned", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "Case 1: ~11+ years from first surgery; Case 2: 6 months",
        "death_status": "alive",
        "note": "Case 1 recurred at 6yr, re-operated ~5yr later; both alive; should split",
        "split_cases": [
            {"case_label": "Case 1", "age": "61-year-old woman", "gender": "Female", "follow_up_time": "~11+ years (6yr to recurrence + 5yr to re-operation + 6mo post-op)", "death_status": "alive",
             "grade": "WHO grade III (malignant SFT)", "metastasis": "not_mentioned", "recurrence": "yes"},
            {"case_label": "Case 2", "age": "42-year-old man", "gender": "Male", "follow_up_time": "6 months", "death_status": "alive",
             "grade": "High Ki-67 20%; Bcl-2+, CD34-, Vim-", "metastasis": "not_mentioned", "recurrence": "no"}
        ]
    },

    # ===== BATCH 6 =====
    "31124953": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "At least 46 months (39mo to local recurrence + 7mo to metastasis)",
        "death_status": "alive",
        "note": "Ectopic intracranial met to temporal lobe; local recurrence at 39mo; alive"
    },
    "31372191": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "30 years from first brain resection; autopsy confirmed widespread mets",
        "death_status": "died",
        "note": "Cardiac/retroperitoneal/liver/lung/bone mets; local recurrence 11yr prior; died"
    },
    "31520184": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "At least 4 years after pancreatectomy",
        "death_status": "alive",
        "note": "Pancreatic met from intracranial SFT; meningeal dissemination 4yr later; alive, undergoing treatment"
    },
    "31528413": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": True,
        "follow_up_time": "At least 3 years (completed 12 cycles of chemo)",
        "death_status": "alive",
        "note": "Neonate; subtotal resection+chemo; residual tumor regressed; alive at 3yr"
    },
    "31528483": {
        "metastasis": "yes", "recurrence": "no", "is_sft_hpc": True,
        "follow_up_time": "18 months",
        "death_status": "alive",
        "note": "Synchronous liver mets at presentation; no recurrence at 18mo; alive and doing well"
    },
    "32221091": {
        "metastasis": "no", "recurrence": "no", "is_sft_hpc": True,
        "follow_up_time": "3 months (short FU, prognosis uncertain)",
        "death_status": "alive",
        "note": "No mets or recurrence at 3mo"
    },
    "32256926": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": False,
        "follow_up_time": "Not mentioned",
        "death_status": "not_mentioned",
        "note": "NOT SFT/HPC - collision tumor (RCC metastasis within meningioma)"
    },
    "32351826": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": True,
        "follow_up_time": "Not mentioned (underwent RT Aug 2019-Feb 2020; no post-RT FU)",
        "death_status": "not_mentioned",
        "note": "17F; combined craniofacial surgery+post-op RT; no FU outcome data"
    },
    "32509567": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": "cohort",
        "follow_up_time": "Not mentioned (diagnostic radiomics study)",
        "death_status": "not_mentioned",
        "note": "Radiomics diagnostic study of 292 patients"
    },
    "32648385": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": True,
        "follow_up_time": "Not mentioned (~8 months from first ICH to correct diagnosis; no post-op FU)",
        "death_status": "not_mentioned",
        "note": "40M, GTR after misdiagnosis as ICH; no post-op FU data"
    },

    # ===== BATCH 7 =====
    "32874741": {
        "metastasis": "not_mentioned", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "At least 3 months (recurrence at 3mo, then GTR via OZ craniotomy)",
        "death_status": "alive",
        "note": "Recurrence within 3mo; re-operated with GTR"
    },
    "33145229": {
        "metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
        "follow_up_time": "9 months",
        "death_status": "alive",
        "note": "Neonate; residual tumor static at 9mo; thriving well"
    },
    "33149660": {
        "metastasis": "no", "recurrence": "no", "is_sft_hpc": True,
        "follow_up_time": "2 years",
        "death_status": "alive",
        "note": "No mets or recurrence at 2yr FU after STR+IMRT 64Gy"
    },
    "33194492": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": True,
        "follow_up_time": "Not mentioned (newly diagnosed; adjuvant RT/chemo recommended)",
        "death_status": "not_mentioned",
        "note": "Newly diagnosed case; no FU data"
    },
    "33195652": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "7 years from first partial resection (age 74-81); died on hospital day 29",
        "death_status": "died",
        "note": "Chest wall met; 4 prior resections; died in palliative care"
    },
    "33327290": {
        "metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
        "follow_up_time": "1 year (followed every 3 months)",
        "death_status": "alive",
        "note": "No recurrence at 1yr FU"
    },
    "33344637": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": "cohort",
        "follow_up_time": "Not mentioned (imaging diagnostic study)",
        "death_status": "not_mentioned",
        "note": "97pt imaging diagnostic study"
    },
    "33365177": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": "cohort",
        "follow_up_time": "Not explicitly stated; Case 3 had femur met at 98mo",
        "death_status": "not_mentioned",
        "note": "7pt: Case 3 femur met at 98mo; 14 total ops for 7 pts"
    },
    "33717821": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": True,
        "follow_up_time": "Not mentioned (operative video; no FU data)",
        "death_status": "not_mentioned",
        "note": "39M, operative video of GTR"
    },
    "33776686": {
        "metastasis": "not_mentioned", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "~20 years from first treatment (1999-2020); died August 2020",
        "death_status": "died",
        "note": "Multiple recurrences, 5 courses of RT; died from brain abscess (complication of treatment)"
    },

    # ===== BATCH 8 =====
    "33781051": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": "cohort",
        "follow_up_time": "Median not stated; 5yr and 10yr outcomes analyzed",
        "death_status": "not_mentioned",
        "note": "133pt cohort: 31 (23.3%) distant mets; 68 (51%) recurrence"
    },
    "33799999": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": "cohort",
        "follow_up_time": "Mean 93 months to extracranial metastasis (range 3.8-18yr)",
        "death_status": "not_mentioned",
        "note": "50pt cohort: 3/18 icSFT/HPC had distant mets; 6/18 local recurrence"
    },
    "34007374": {
        "metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
        "follow_up_time": "12 months",
        "death_status": "alive",
        "note": "No recurrence at 12mo FU"
    },
    "34384377": {
        "metastasis": "not_mentioned", "recurrence": "yes", "is_sft_hpc": "cohort",
        "follow_up_time": "Not explicitly stated (median RFS 112mo for grade II, 72mo for grade III)",
        "death_status": "not_mentioned",
        "note": "66pt: 24/66 (36.4%) recurrence; metastasis data not reported"
    },
    "34423005": {
        "metastasis": "no", "recurrence": "no", "is_sft_hpc": True,
        "follow_up_time": "1.5 years",
        "death_status": "alive",
        "note": "Pleural SFT; no mets/recurrence at 1.5yr FU"
    },
    "34722234": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": True,
        "follow_up_time": "Mean 27.8 +/- 19.5 months (overall cohort of 64; HPC-specific FU not given)",
        "death_status": "not_mentioned",
        "note": "1 HPC among 64 jugular foramen tumors; limited HPC-specific data"
    },
    "34821426": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": False,
        "follow_up_time": "Not applicable (FET-CREB fusion tumor study)",
        "death_status": "not_mentioned",
        "note": "NOT SFT/HPC - intracranial mesenchymal tumor with FET-CREB fusion"
    },
    "34911493": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": False,
        "follow_up_time": "2 months",
        "death_status": "alive",
        "note": "NOT SFT/HPC - dural chondrosarcoma"
    },
    "34970096": {
        "metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": False,
        "follow_up_time": "21 months",
        "death_status": "alive",
        "note": "NOT SFT/HPC - sinonasal glomangiopericytoma (distinct entity)"
    },
    "35059316": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": "cohort",
        "follow_up_time": "Not mentioned (diagnostic radiomics study)",
        "death_status": "not_mentioned",
        "note": "Radiomics diagnostic study of 147 HPC"
    },

    # ===== BATCH 9 =====
    "35097089": {
        "metastasis": "no", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "17+ months on anlotinib after surgery+RT",
        "death_status": "alive",
        "note": "Chest CT negative; rapid recurrence at 1.5mo; stable >17mo on anlotinib"
    },
    "35117472": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "6+ years from initial surgery to liver met and local recurrence",
        "death_status": "alive",
        "note": "Liver met; local recurrence 6yr after initial surgery; alive"
    },
    "35144139": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": True,
        "follow_up_time": "5 months (residual tumor stable)",
        "death_status": "alive",
        "note": "80M, STR+RT 54Gy/27Fr; residual tumor stable at 5mo"
    },
    "35311127": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": "cohort",
        "follow_up_time": "Not mentioned (deep learning classification study)",
        "death_status": "not_mentioned",
        "note": "236pt deep learning classification study"
    },
    "35464552": {
        "metastasis": "no", "recurrence": "not_mentioned", "is_sft_hpc": True,
        "follow_up_time": "3 months planned (not yet completed)",
        "death_status": "not_mentioned",
        "note": "No metastatic disease; 3mo FU planned"
    },
    "35509584": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": True,
        "follow_up_time": "Not mentioned (post-op course uneventful; no specific FU duration)",
        "death_status": "not_mentioned",
        "note": "34M, GTR via keyhole approach; no FU data"
    },
    "35538540": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": "cohort",
        "follow_up_time": "Median 25.5 months to recurrence (range 6-68mo)",
        "death_status": "not_mentioned",
        "note": "36pt: 3 (8.33%) extracranial mets; 22 (61.1%) recurrence"
    },
    "35669225": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": True,
        "follow_up_time": "Not mentioned (under observation with periodic PET/CT)",
        "death_status": "not_mentioned",
        "note": "86M, total resection; no immediate adjuvant RT; under observation"
    },
    "35712477": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": "cohort",
        "follow_up_time": "Not explicitly stated (3yr, 5yr PFS analyzed)",
        "death_status": "not_mentioned",
        "note": "38pt: 2 (5.3%) distant; 18 (47.4%) total recurrence"
    },
    "35720016": {
        "metastasis": "not_mentioned", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "34 months after completing radiosurgery",
        "death_status": "alive",
        "note": "Recurrence 44 days post-resection; NED at 34mo after radiosurgery"
    },

    # ===== BATCH 10 =====
    "35765276": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "13+ years from first resection (2004-2017); died 2mo after detection of multiple mets",
        "death_status": "died",
        "note": "Pulmonary+thoracolumbar+multiple mets; intracranial recurrence at 11 and 13yr; died"
    },
    "35897071": {
        "metastasis": "not_mentioned", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "3-year OS 66.7% (2 deaths from cachexia among 6 patients)",
        "death_status": "died",
        "note": "6pt: Pts #1 and #5 had multiple prior surgeries; 2 died from cachexia; 4 alive"
    },
    "35965927": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": True,
        "follow_up_time": "Not mentioned (discharged on adjuvant RT)",
        "death_status": "not_mentioned",
        "note": "80F, surgery+adjuvant RT; no FU data"
    },
    "36012988": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": "cohort",
        "follow_up_time": "Not mentioned (review article)",
        "death_status": "not_mentioned",
        "note": "Review article on PET/CT imaging"
    },
    "36051139": {
        "metastasis": "yes", "recurrence": "no", "is_sft_hpc": True,
        "follow_up_time": "6 months after liver surgery",
        "death_status": "alive",
        "note": "Solitary liver met from intracranial HPC 7yr prior; no recurrence at 6mo"
    },
    "36051777": {
        "metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
        "follow_up_time": "3 months",
        "death_status": "alive",
        "note": "No recurrence at 3mo FU"
    },
    "36092453": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": "cohort",
        "follow_up_time": "Median time to local CNS recurrence 81 months; median time to extraneural met 248 months",
        "death_status": "not_mentioned",
        "note": "34pt: 8 (24%) extraneural mets; 18 (53%) local CNS recurrence"
    },
    "36120639": {
        "metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
        "follow_up_time": "8 months",
        "death_status": "alive",
        "note": "No recurrence at 8mo FU"
    },
    "36138945": {
        "metastasis": "no", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "16 years (2005-2021); stable disease at last FU",
        "death_status": "alive",
        "note": "No extracranial mets; local in-field recurrence at 7yr; alive with stable disease at 16yr"
    },
    "36249022": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": "cohort",
        "follow_up_time": "Median DFS 8.33yr (IMRT) vs 3.04yr (SRS)",
        "death_status": "not_mentioned",
        "note": "42pt: 1 liver met, 3 bone mets; 22 (52.4%) relapsed"
    },

    # ===== BATCH 11 =====
    "36273870": {
        "metastasis": "not_mentioned", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "~2.5 years (1.5yr to first recurrence + 1yr after SRS to second recurrence)",
        "death_status": "alive",
        "note": "Two recurrences; no mets; alive after complete resection"
    },
    "36281132": {
        "metastasis": "no", "recurrence": "no", "is_sft_hpc": True,
        "follow_up_time": "3 months",
        "death_status": "alive",
        "note": "No mets or recurrence at 3mo"
    },
    "36281561": {
        "metastasis": "yes", "recurrence": "no", "is_sft_hpc": True,
        "follow_up_time": "8 years from initial resection to liver met",
        "death_status": "alive",
        "note": "Liver met 8yr; palliative chemo; alive"
    },
    "36313718": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": False,
        "follow_up_time": "5 years to multiple bone metastases; died 3mo after starting chemoradiotherapy",
        "death_status": "died",
        "note": "NOT SFT/HPC - Ewing sarcoma/PNET"
    },
    "36421340_case1": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "39 months from liver met diagnosis; 8 years from initial SFT diagnosis to liver met",
        "death_status": "alive",
        "note": "Liver+omentum+bone mets; AWD at 39mo"
    },
    "36421340_case2": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "73 months from liver met diagnosis",
        "death_status": "alive",
        "note": "Bilobar liver mets+intracranial recurrence; AWD at 73mo"
    },
    "36421340_case3": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "89 months from liver met diagnosis; 22 years from initial SFT diagnosis",
        "death_status": "died",
        "note": "Bilobar liver+bone+peritoneal mets; died of disease; 22yr from initial SFT diagnosis"
    },
    "36654576": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "4+ years to mets; 8 months on pazopanib before progression",
        "death_status": "alive",
        "note": "Lung+bone mets at 4yr; starting third-line chemo; alive"
    },
    "36742362": {
        "metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
        "follow_up_time": "2 years",
        "death_status": "alive",
        "note": "No recurrence during 2yr FU"
    },
    "36755855": {
        "metastasis": "yes", "recurrence": "not_mentioned", "is_sft_hpc": "cohort",
        "follow_up_time": "SEER database study; survival analyzed but not reported per individual",
        "death_status": "not_mentioned",
        "note": "SEER 650pt: distant mets in 3.1%"
    },
    "36794737": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "6+ years; local recurrence at 2.5yr; spine+liver mets at 6yr",
        "death_status": "alive",
        "note": "L4+thoracic spine+liver+C4 mets; alive with disease on maintenance bevacizumab"
    },
    "37090942": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": False,
        "follow_up_time": "3 weeks post-op improvement; long-term FU not reported",
        "death_status": "alive",
        "note": "NOT SFT/HPC - ectopic pituitary adenoma (PitNET)"
    },

    # ===== BATCH 12 =====
    "37260978": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": "cohort",
        "follow_up_time": "Not mentioned (diagnostic imaging study, 24 SFT patients)",
        "death_status": "not_mentioned",
        "note": "24pt ADC imaging study; no outcome data"
    },
    "37492853": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "14+ years (2008-2022+); alive at last follow-up",
        "death_status": "alive",
        "note": "Multiple systemic mets; multiple intracranial recurrences over 14yr; alive with disease"
    },
    "37554166": {
        "metastasis": "not_mentioned", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "5+ years from first operation",
        "death_status": "alive",
        "note": "Multiple recurrences with malignant transformation (I->III); alive"
    },
    "37908275": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "23+ years (1998-2022); alive at last follow-up",
        "death_status": "alive",
        "note": "Extracranial mets starting 2010; local recurrences 2005, 2009; alive with active treatment"
    },
    "38059253": {
        "metastasis": "yes", "recurrence": "no", "is_sft_hpc": True,
        "follow_up_time": "2 years from intracranial surgery to C7 spine met; additional FU after spine surgery not specified",
        "death_status": "alive",
        "note": "Isolated C7 spine met 2yr; no local intracranial recurrence; alive"
    },
    "38251058": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": False,
        "follow_up_time": "1 month",
        "death_status": "alive",
        "note": "NOT SFT/HPC - cavernous angioma"
    },
    "38346303": {
        "metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
        "follow_up_time": "8 months",
        "death_status": "alive",
        "note": "No recurrence at 8mo FU"
    },
    "38418608": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": "cohort",
        "follow_up_time": "5-year conditional survival analyzed; up to 5 years",
        "death_status": "not_mentioned",
        "note": "SEER 401pt; 5yr OS 78%; conditional survival analysis"
    },
    "38531083": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "Average PFS 32.8 months; average OS 82 months",
        "death_status": "not_mentioned",
        "note": "4pt: Case 3 T10 paraspinal met; all 4 recurred; OS 82mo avg"
    },
    "38553768": {
        "metastasis": "not_mentioned", "recurrence": "yes", "is_sft_hpc": "cohort",
        "follow_up_time": "1yr, 3yr, 5yr PFS analyzed",
        "death_status": "not_mentioned",
        "note": "34pt RT study; 5yr PFS 85.7% in primary group"
    },

    # ===== BATCH 13 =====
    "38721619": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": "cohort",
        "follow_up_time": "Not mentioned for SFT/HPC subgroup",
        "death_status": "not_mentioned",
        "note": "93pt embolization study; only 7 SFT/HPC"
    },
    "38741978": {
        "metastasis": "no", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "Case 1: 5 years; Case 2: 6+ years",
        "death_status": "alive",
        "note": "Case 1: no mets at 5yr; Case 2: recurrence at 6yr; should split",
        "split_cases": [
            {"case_label": "Case 1", "age": "44-year-old female", "gender": "Female", "follow_up_time": "5 years", "death_status": "alive",
             "grade": "WHO grade III", "metastasis": "no", "recurrence": "no"},
            {"case_label": "Case 2", "age": "48-year-old male", "gender": "Male", "follow_up_time": "6+ years", "death_status": "alive",
             "grade": "WHO grade I", "metastasis": "not_mentioned", "recurrence": "yes"}
        ]
    },
    "38752105": {
        "metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
        "follow_up_time": "Not explicitly stated (after radiation therapy)",
        "death_status": "alive",
        "note": "No recurrence after surgery+RT"
    },
    "38840972": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": True,
        "follow_up_time": "2 months (post-op MRI at month 2 showed GTR)",
        "death_status": "alive",
        "note": "54M, GTR via ETSS; referred for RT consideration"
    },
    "38846236": {
        "metastasis": "not_mentioned", "recurrence": "yes", "is_sft_hpc": "cohort",
        "follow_up_time": "Not explicitly stated (range up to multiple years with recurrences)",
        "death_status": "not_mentioned",
        "note": "14pt: 5/14 (35.7%) recurred"
    },
    "38860106": {
        "metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
        "follow_up_time": "3 months (post-op MRI showed no residual/recurrent tumor)",
        "death_status": "alive",
        "note": "No recurrence at 3mo; PET ordered to rule out mets"
    },
    "39015488": {
        "metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
        "follow_up_time": "6 months",
        "death_status": "alive",
        "note": "No tumor relapse at 6mo FU"
    },
    "39074397": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "6+ years (initial surgery 6yr prior); 14mo after spinal surgery; 11mo after spinal surgery had intracranial recurrence",
        "death_status": "alive",
        "note": "Multiple intracranial disseminated recurrences; spinal recurrence at T5-7; alive on pazopanib"
    },
    "39165647": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": False,
        "follow_up_time": "5+ years with 5 local recurrences",
        "death_status": "alive",
        "note": "NOT SFT/HPC - mesenchymal chondrosarcoma; STAT6 negative"
    },
    "39176306": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": True,
        "follow_up_time": "6 months (brain MRI in 6th month mentioned)",
        "death_status": "alive",
        "note": "21M, total resection+PORT 50Gy; clinical monitoring at 1,3,6mo"
    },

    # ===== BATCH 14 =====
    "PMID_39185491": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "Case 1: 2yr 9mo; Case 2: 2yr; Case 3: until death Dec 2021",
        "death_status": "died",
        "note": "Case 3 died; Cases 1,2 disease-free; should split",
        "split_cases": [
            {"case_label": "Case 1", "age": "60-year-old male", "gender": "Male", "follow_up_time": "2 years 9 months", "death_status": "alive",
             "grade": "CNS WHO Grade 3", "metastasis": "no", "recurrence": "no"},
            {"case_label": "Case 2", "age": "35-year-old male", "gender": "Male", "follow_up_time": "2 years", "death_status": "alive",
             "grade": "CNS WHO Grade 2", "metastasis": "no", "recurrence": "no"},
            {"case_label": "Case 3", "age": "42-year-old female", "gender": "Female", "follow_up_time": "~5 years from diagnosis to death (2016-2021)", "death_status": "died",
             "grade": "CNS WHO Grade 3", "metastasis": "yes (lung, sacrum)", "recurrence": "yes (multiple local recurrences 2016, 2019, 2021)"}
        ]
    },
    "PMID_39416460": {
        "metastasis": "yes", "recurrence": "not_mentioned", "is_sft_hpc": True,
        "follow_up_time": "Not explicitly stated; both cases on active treatment; SD achieved",
        "death_status": "alive",
        "note": "Both cases: systemic mets; both alive with stable disease; should split",
        "split_cases": [
            {"case_label": "Case 1", "age": "52-year-old female", "gender": "Female", "follow_up_time": "Not explicitly stated", "death_status": "alive",
             "grade": "Atypical HPC (intracranial primary)", "metastasis": "yes (liver, sacrum, T8, ilium, possible lung)", "recurrence": "not_mentioned"},
            {"case_label": "Case 2", "age": "46-year-old male", "gender": "Male", "follow_up_time": "Not explicitly stated", "death_status": "alive",
             "grade": "Anaplastic HPC (intracranial primary)", "metastasis": "yes (liver, pelvis, lung, sacrum)", "recurrence": "not_mentioned"}
        ]
    },
    "PMID_39429707": {
        "metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
        "follow_up_time": "1 year post-radiotherapy",
        "death_status": "alive",
        "note": "No recurrence at 1yr post-RT"
    },
    "PMID_39547032": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": True,
        "follow_up_time": "2 months",
        "death_status": "alive",
        "note": "Dedifferentiated SFT; only 2mo FU"
    },
    "PMID_39691143": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": True,
        "follow_up_time": "1 month (patient died from metastatic colon cancer)",
        "death_status": "died_of_other_cause",
        "note": "Collision tumor; died within 1mo from colon cancer; SFT was grade 1 primary"
    },
    "PMID_39712764": {
        "metastasis": "not_mentioned", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "13 months after ZAP-X treatment",
        "death_status": "alive",
        "note": "Recurred after prior GK; stable disease at 13mo post-ZAP-X"
    },
    "PMID_39822408": {
        "metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
        "follow_up_time": "5 years",
        "death_status": "alive",
        "note": "No recurrence at 5yr FU; tumor-free"
    },
    "PMID_39928800": {
        "metastasis": "no", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "Mean 18 months (range including up to 26mo for RT group)",
        "death_status": "died_of_other_cause",
        "note": "12pt: 1 died at 9mo from lower respiratory infection+DVT (not tumor); 3/12 in situ recurrence"
    },
    "PMID_39931223": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": False,
        "follow_up_time": "Not mentioned (kept on follow-up)",
        "death_status": "not_mentioned",
        "note": "NOT SFT/HPC - supratentorial neuroblastoma"
    },
    "PMID_40099070": {
        "metastasis": "not_mentioned", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "~4 years from initial surgery to recurrence; re-irradiation planned",
        "death_status": "alive",
        "note": "Tumor regrew ~4yr after initial surgery+RT; subtotal re-resection"
    },

    # ===== BATCH 15 =====
    "40135019": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": "cohort",
        "follow_up_time": "Not mentioned (imaging diagnostic study)",
        "death_status": "not_mentioned",
        "note": "23pt ADC imaging study"
    },
    "40285936": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "~2+ years from initial surgery; 1yr to L5 met; 12mo after spinal surgery to first intracranial recurrence",
        "death_status": "alive",
        "note": "L5 spine met at 1yr; twice intracranial recurrence; alive"
    },
    "40354004": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "34+ months to first recurrence; died September 2022",
        "death_status": "died",
        "note": "Sacral+pubic bone mets+cervical lymph node mets; multiple recurrences; died"
    },
    "40384953": {
        "metastasis": "yes", "recurrence": "no", "is_sft_hpc": True,
        "follow_up_time": "10+ years (femur met at 10yr, kidney met at 9-11yr)",
        "death_status": "alive",
        "note": "Femur+kidney mets; no local recurrence; alive"
    },
    "40528064": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": "cohort",
        "follow_up_time": "Not mentioned (radiomics diagnostic study)",
        "death_status": "not_mentioned",
        "note": "310 SFT radiomics diagnostic study"
    },
    "40597169": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": "cohort",
        "follow_up_time": "Mean 95.65 months to metastasis (range 18-180mo); mean 51.43mo to first recurrence",
        "death_status": "not_mentioned",
        "note": "17pt: all had distant mets; 14/17 in situ recurrence"
    },
    "40603922": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": "cohort",
        "follow_up_time": "3, 5, 10-year PFS/MFS analyzed (meta-analysis)",
        "death_status": "not_mentioned",
        "note": "Meta-analysis of 419 patients"
    },
    "40770814": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": "cohort",
        "follow_up_time": "3yr, 5yr, 8yr PFS analyzed",
        "death_status": "not_mentioned",
        "note": "223pt: 14 (6.3%) extracranial mets; 80 (35.9%) local recurrence"
    },
    "40799885": {
        "metastasis": "not_mentioned", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "Not explicitly stated (outpatient follow-up with control imaging)",
        "death_status": "alive",
        "note": "Case 1: 2 prior recurrences; after GTR+embolization, no recurrence at FU; should split",
        "split_cases": [
            {"case_label": "Case 1", "age": "25-year-old male", "gender": "Male", "follow_up_time": "Not explicitly stated (outpatient FU)", "death_status": "alive",
             "grade": "WHO Grade II progressed to Grade III", "metastasis": "not_mentioned", "recurrence": "yes"},
            {"case_label": "Case 2", "age": "48-year-old male", "gender": "Male", "follow_up_time": "Not explicitly stated", "death_status": "alive",
             "grade": "WHO Grade I", "metastasis": "not_mentioned", "recurrence": "not_mentioned"}
        ]
    },
    "40886006": {
        "metastasis": "yes", "recurrence": "no", "is_sft_hpc": True,
        "follow_up_time": "28 months to ventricular metastasis; died 17 months after second surgery",
        "death_status": "died",
        "note": "Intracranial dissemination to lateral ventricle; no local spinal recurrence; died 17mo after second surgery"
    },
    "40979476": {
        "metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
        "follow_up_time": "6 months",
        "death_status": "alive",
        "note": "Disease-free at 6mo FU"
    },
    "41140989": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": True,
        "follow_up_time": "Not explicitly stated (neurologically stable on follow-up; long-term surveillance counseled)",
        "death_status": "alive",
        "note": "62F, GTR+adjuvant fractionated RT; recent case"
    },

    # ===== BATCH 16 =====
    "41569933": {
        "metastasis": "yes", "recurrence": "no", "is_sft_hpc": True,
        "follow_up_time": "17+ years (2003-2020+); chest wall met at 14yr; liver/lumbar mets at 17yr; 6-7yr post-surgery no recurrence",
        "death_status": "alive",
        "note": "Chest wall+lumbar spine+liver mets; no local recurrence at 6-7yr post-surgery; alive on anlotinib"
    },
    "41836984": {
        "metastasis": "yes", "recurrence": "not_mentioned", "is_sft_hpc": True,
        "follow_up_time": "2 weeks to drop metastasis; family declined further treatment; long-term unknown",
        "death_status": "not_mentioned",
        "note": "Drop met to C7-T1 at 2 weeks post-op; lost to follow-up"
    },
    "41896408": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": "cohort",
        "follow_up_time": "Median OS 10.8 years (NCDB 427pt study)",
        "death_status": "not_mentioned",
        "note": "NCDB 427pt; median OS 10.8yr; all grade III"
    },
    "41912261": {
        "metastasis": "no", "recurrence": "no", "is_sft_hpc": True,
        "follow_up_time": "18 months",
        "death_status": "alive",
        "note": "No spinal seeding; no recurrence at 18mo FU"
    },
    "41941836": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "~8 years (2013-2022); died January 2022 from disease progression",
        "death_status": "died",
        "note": "Multiple intracranial+extracranial mets; multiple progressions; died ~8yr after diagnosis"
    },
    "41941841": {
        "metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": False,
        "follow_up_time": "27 days post-op (lesion size reduction on MRI at POD27)",
        "death_status": "alive",
        "note": "NOT SFT/HPC - neurosarcoidosis"
    },
    "42254181": {
        "metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
        "follow_up_time": "3 months",
        "death_status": "alive",
        "note": "No signs/symptoms of recurrence at 3mo FU"
    },
    "42256992": {
        "metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
        "follow_up_time": "6 months (disease-free survival)",
        "death_status": "alive",
        "note": "Disease-free at 6mo FU"
    },
    "42339327": {
        "metastasis": "no", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "Not explicitly stated (recurrent scalp swelling at follow-up; imaging follow-up advised urgently)",
        "death_status": "alive",
        "note": "No distant mets; suspected recurrence at follow-up"
    },
    "42346223": {
        "metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
        "follow_up_time": "11+ years from initial diagnosis (2008-2025); pancreatic met at 11yr; SBRT in Dec 2024-Jan 2025",
        "death_status": "alive",
        "note": "Pancreatic met 11yr; multiple intracranial recurrences; alive; tumor shrinkage post-SBRT"
    },
}

# ============================================================
# MAIN: Read original data, apply judgments, split cases, output CSV
# ============================================================

fields_v2 = [
    "pmid", "case_label", "title",
    "age", "age_source",
    "gender", "gender_source",
    "grade", "grade_source",
    "stage", "stage_source",
    "ihc", "ihc_source",
    "treatment", "treatment_source",
    "tumor_size_change", "tumor_size_change_source",
    "metastasis", "metastasis_source",
    "recurrence", "recurrence_source",
    "follow_up_time", "death_status",
    "metastasis_judgment", "recurrence_judgment", "is_sft_hpc", "judgment_note"
]

all_rows = []
batch_files = sorted(glob.glob(os.path.join(batch_dir, "batch_*.json")))

print(f"Found {len(batch_files)} batch files")

for bf in batch_files:
    print(f"Processing {os.path.basename(bf)}...")
    with open(bf, "r", encoding="utf-8") as f:
        articles = json.load(f)
    for article in articles:
        pmid = article.get("pmid", "")
        j = judgments.get(pmid, {})

        base_row = {
            "pmid": pmid,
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
            "follow_up_time": j.get("follow_up_time", ""),
            "death_status": j.get("death_status", ""),
            "metastasis_judgment": j.get("metastasis", "not_judged"),
            "recurrence_judgment": j.get("recurrence", "not_judged"),
            "is_sft_hpc": str(j.get("is_sft_hpc", "unknown")),
            "judgment_note": j.get("note", ""),
        }

        split_cases = j.get("split_cases", [])
        if split_cases:
            # Split into multiple rows
            for case in split_cases:
                row = dict(base_row)
                row["case_label"] = case["case_label"]
                row["age"] = case.get("age", base_row["age"])
                row["gender"] = case.get("gender", base_row["gender"])
                row["follow_up_time"] = case.get("follow_up_time", base_row["follow_up_time"])
                row["death_status"] = case.get("death_status", base_row["death_status"])
                row["grade"] = case.get("grade", base_row["grade"])
                row["metastasis_judgment"] = case.get("metastasis", base_row["metastasis_judgment"])
                row["recurrence_judgment"] = case.get("recurrence", base_row["recurrence_judgment"])
                row["pmid"] = f"{pmid}_{case['case_label'].lower().replace(' ', '_')}"
                all_rows.append(row)
        else:
            row = dict(base_row)
            row["case_label"] = "Single" if j.get("is_sft_hpc", "") == True else "N/A"
            all_rows.append(row)

# Sort
all_rows.sort(key=lambda x: (x["pmid"], x.get("case_label", "")))

# ============================================================
# STATISTICS
# ============================================================
sft_rows = [r for r in all_rows if r["is_sft_hpc"] in ("True", "cohort")]
total = len(sft_rows)

# Death statistics
died_rows = [r for r in sft_rows if r["death_status"] == "died"]
died_other = [r for r in sft_rows if r["death_status"] == "died_of_other_cause"]
alive_rows = [r for r in sft_rows if r["death_status"] == "alive"]
death_na = [r for r in sft_rows if r["death_status"] == "not_mentioned"]
death_evaluable = len(died_rows) + len(died_other) + len(alive_rows)

# Metastasis and recurrence stats
met_yes = [r for r in sft_rows if r["metastasis_judgment"] == "yes"]
met_no = [r for r in sft_rows if r["metastasis_judgment"] == "no"]
met_na = [r for r in sft_rows if r["metastasis_judgment"] == "not_mentioned"]
met_evaluable = len(met_yes) + len(met_no)

rec_yes = [r for r in sft_rows if r["recurrence_judgment"] == "yes"]
rec_no = [r for r in sft_rows if r["recurrence_judgment"] == "no"]
rec_na = [r for r in sft_rows if r["recurrence_judgment"] == "not_mentioned"]
rec_evaluable = len(rec_yes) + len(rec_no)

# FU range
fu_values = [r["follow_up_time"] for r in sft_rows if r["follow_up_time"] and r["follow_up_time"] != "Not mentioned"]

stats_lines = []
stats_lines.append("=" * 70)
stats_lines.append("FINAL CLINICAL DATA EXTRACTION STATISTICS v2 (Manual Judgment)")
stats_lines.append("=" * 70)
stats_lines.append(f"\nTotal entries (after splitting multi-case articles): {len(all_rows)}")
stats_lines.append(f"Confirmed SFT/HPC entries: {total}")
stats_lines.append(f"Different tumor entities excluded: {len(all_rows) - total}")

stats_lines.append(f"\n{'='*40}")
stats_lines.append("DEATH STATUS (是否死亡)")
stats_lines.append(f"{'='*40}")
stats_lines.append(f"  Died (死亡):              {len(died_rows):>4}  ({len(died_rows)/max(death_evaluable,1)*100:.1f}% of evaluable)")
stats_lines.append(f"  Died of other cause:      {len(died_other):>4}")
stats_lines.append(f"  Alive (存活):             {len(alive_rows):>4}  ({len(alive_rows)/max(death_evaluable,1)*100:.1f}% of evaluable)")
stats_lines.append(f"  ---")
stats_lines.append(f"  Evaluable total:          {death_evaluable:>4}")
stats_lines.append(f"  Not mentioned:            {len(death_na):>4}")

stats_lines.append(f"\n{'='*40}")
stats_lines.append("METASTASIS (转移)")
stats_lines.append(f"{'='*40}")
stats_lines.append(f"  Yes: {len(met_yes):>4} ({len(met_yes)/max(met_evaluable,1)*100:.1f}% of evaluable)")
stats_lines.append(f"  No:  {len(met_no):>4} ({len(met_no)/max(met_evaluable,1)*100:.1f}% of evaluable)")
stats_lines.append(f"  Not mentioned: {len(met_na):>4}")
stats_lines.append(f"  Rate: {len(met_yes)}/{met_evaluable} = {len(met_yes)/max(met_evaluable,1)*100:.1f}%")
stats_lines.append(f"  Among all {total} SFT/HPC: {len(met_yes)}/{total} = {len(met_yes)/max(total,1)*100:.1f}%")

stats_lines.append(f"\n{'='*40}")
stats_lines.append("RECURRENCE (复发)")
stats_lines.append(f"{'='*40}")
stats_lines.append(f"  Yes: {len(rec_yes):>4} ({len(rec_yes)/max(rec_evaluable,1)*100:.1f}% of evaluable)")
stats_lines.append(f"  No:  {len(rec_no):>4} ({len(rec_no)/max(rec_evaluable,1)*100:.1f}% of evaluable)")
stats_lines.append(f"  Not mentioned: {len(rec_na):>4}")
stats_lines.append(f"  Rate: {len(rec_yes)}/{rec_evaluable} = {len(rec_yes)/max(rec_evaluable,1)*100:.1f}%")
stats_lines.append(f"  Among all {total} SFT/HPC: {len(rec_yes)}/{total} = {len(rec_yes)/max(total,1)*100:.1f}%")

# Write files
with open(stats_file, "w", encoding="utf-8") as f:
    f.write("\n".join(stats_lines))

with open(output_csv, "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields_v2)
    writer.writeheader()
    writer.writerows(all_rows)

# Print summary
for line in stats_lines:
    try:
        print(line)
    except:
        pass

print(f"\nDone! {len(all_rows)} entries written to {output_csv}")
print(f"Statistics written to {stats_file}")
print(f"SFT/HPC entries: {total}")
