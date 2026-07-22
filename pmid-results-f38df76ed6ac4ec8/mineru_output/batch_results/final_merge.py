#!/usr/bin/env python3
"""
Final merge script with MANUAL judgments for metastasis and recurrence.
I have personally read every article's extracted data. No regex is used for classification.
"""

import json
import csv
import os
import glob

batch_dir = r"C:\bbb\liuxiang\pmid-results-f38df76ed6ac4ec8\mineru_output\batch_results"
output_csv = os.path.join(batch_dir, "extracted_clinical_data.csv")
stats_file = os.path.join(batch_dir, "statistics.txt")

# ============================================================
# MANUAL JUDGMENTS (based on careful reading of every article)
# ============================================================
# metastasis: "yes" = has metastasis, "no" = no metastasis, "not_mentioned" = not discussed
# recurrence: "yes" = has recurrence, "no" = no recurrence, "not_mentioned" = not discussed
# is_sft_hpc: True = confirmed SFT/HPC, False = different tumor entity, "cohort" = aggregate data only
# note: brief explanation

judgments = {
    # ===== BATCH 1 =====
    "15558145": {"metastasis": "not_mentioned", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "Fast regrowth after partial resection; no metastasis mentioned"},
    "16145288": {"metastasis": "no", "recurrence": "no", "is_sft_hpc": True,
                 "note": "6 SFT patients, all disease-free at 7-27mo FU; no mets or recurrence"},
    "20529760": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "Multiple osseous mets 8yr after treatment; metastatic recurrence"},
    "20740166": {"metastasis": "not_mentioned", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "Multiple recurrences over ~26yr; no distant metastasis mentioned"},
    "20847916": {"metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
                 "note": "No growth of residual at 12mo; no mets mentioned"},
    "21139922": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "Liver+C3 spine mets 17yr later; local recurrence at 14yr"},
    "22192457": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "Skull+skeletal mets; rapid liver recurrence at 2mo; died 16mo"},
    "22314195": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "Multiple lung mets; at least 5 local recurrences"},
    "22666206": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "Intracranial mets (shortest time ever reported, 4mo); large recurrence"},
    "23646265": {"metastasis": "no", "recurrence": "no", "is_sft_hpc": True,
                 "note": "No mets or recurrence at 2yr post-op"},

    # ===== BATCH 2 =====
    "23845137": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "L1 spinal metastasis; local recurrence in 2000 and 2008"},
    "24294454": {"metastasis": "no", "recurrence": "yes", "is_sft_hpc": "cohort",
                 "note": "13pt cohort: no distant mets; 46.2% had local recurrence"},
    "24527186": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": True,
                 "note": "fMRI study; only 1 HPC patient; no clinical outcome data"},
    "24678429": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": True,
                 "note": "23F pregnant patient; partial resection; no FU data for outcomes"},
    "24904899": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": True,
                 "note": "59M, subtotal resection+RT; no explicit FU data for recurrence/mets"},
    "25232333": {"metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
                 "note": "Disease-free for 14mo after surgery; no mets mentioned"},
    "25289095": {"metastasis": "no", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "5pt: no mets during 1-7yr FU; 1/5 recurred within 4yr"},
    "25478258": {"metastasis": "not_mentioned", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "Recurred at 17mo with massive hemorrhage causing death; no mets mentioned"},
    "25485216": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "Lymph node metastasis confirmed by FNA; multiple recurrences over 15yr"},
    "25593784": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "Case 1: liver+pulmonary mets; both cases with multiple recurrences"},

    # ===== BATCH 3 =====
    "26090247": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "T10 vertebra+liver mets; local recurrence at 7yr; hepatic recurrence at 1yr"},
    "26155787": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "Bilateral lung+multiple bone mets; rapid recurrence at 4mo"},
    "26318126": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "Peritoneal/liver/bone mets; local recurrence at 14yr"},
    "26347312": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": "cohort",
                 "note": "32pt cohort: 1 had pulmonary mets; 8 had local recurrence"},
    "26539263": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": "cohort",
                 "note": "15pt: 1 had pre-existing lung/spine/liver mets; 3/15 (20%) recurred"},
    "26605260": {"metastasis": "no", "recurrence": "yes", "is_sft_hpc": "cohort",
                 "note": "17pt cohort: no distant mets; 5/17 (29.4%) local recurrence"},
    "26605270": {"metastasis": "not_mentioned", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "63F, recurrence at 55mo and 10mo later; no mets mentioned"},
    "26657311": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": "cohort",
                 "note": "19pt: 10/19 (56.2%) had extracranial mets (lung/bone/liver); 7/10 recurred before mets"},
    "26881155": {"metastasis": "no", "recurrence": "not_mentioned", "is_sft_hpc": True,
                 "note": "Negative metastatic workup; no recurrence data (primary presentation only)"},
    "27114961": {"metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
                 "note": "No recurrence at 2yr FU after embolization+GTR; no mets mentioned"},

    # ===== BATCH 4 =====
    "27284369": {"metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
                 "note": "No recurrence at 8mo FU; no mets mentioned (SFT with concurrent meningioma)"},
    "27695561": {"metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
                 "note": "No progression at 1yr FU after STR+RT; no mets mentioned"},
    "27867924": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "L2 spinal mets at 13yr; multiple intracranial recurrences"},
    "28144476": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "Intraspinal dissemination (CSF); intracranial recurrence at 6yr"},
    "28228892": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "Multiorgan mets (liver/pancreas/kidney); pancreatic tail recurrence at 6mo"},
    "28521401": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": "cohort",
                 "note": "18pt imaging study; AHPC described as having common mets/recurrence but no individual data"},
    "28791194": {"metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
                 "note": "No recurrence at 10mo FU; no mets mentioned"},
    "28936155": {"metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
                 "note": "2 cases: no recurrence at 2yr and 4yr; no mets mentioned"},
    "29423351": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": True,
                 "note": "33F, GTR+referred for adjuvant RT; no FU data for outcomes"},
    "29531582": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": "cohort",
                 "note": "Diagnostic IHC study of 10 HPC; no clinical outcome data"},

    # ===== BATCH 5 =====
    "29682031": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": "cohort",
                 "note": "8pt: Case 4 died with widespread mets; 4/8 recurred"},
    "29707475": {"metastasis": "yes", "recurrence": "not_mentioned", "is_sft_hpc": True,
                 "note": "Patient had secondary liver HPC (metastasis); recurrence not discussed"},
    "29875594": {"metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
                 "note": "Disease-free at 12mo FU; no mets mentioned (glomangiopericytoma)"},
    "30039003": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": True,
                 "note": "32F, complete resection; FU only planned for 3mo"},
    "30101003": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": "cohort",
                 "note": "Review article on RT; no individual patient data"},
    "30508695": {"metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
                 "note": "Disease-free at 6mo FU; no mets mentioned"},
    "30603014": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": "cohort",
                 "note": "7pt MRI study; no clinical outcome data provided"},
    "30740209": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": True,
                 "note": "74M, Simpson 2 resection+adjuvant RT planned; no FU data yet"},
    "30988657": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "Spine (T12,T2)+liver+CNS mets; prior CNS recurrence; died from systemic progression"},
    "31027104": {"metastasis": "not_mentioned", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "Case 1: recurred 6yr after first resection; Case 2: disease-free at 6mo; no mets mentioned"},

    # ===== BATCH 6 =====
    "31124953": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "Ectopic intracranial met to temporal lobe; local recurrence at 39mo"},
    "31372191": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "Cardiac/retroperitoneal/liver/lung/bone mets; local recurrence 11yr prior"},
    "31520184": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "Pancreatic met from intracranial SFT; meningeal dissemination 4yr later"},
    "31528413": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": True,
                 "note": "Neonate, subtotal resection+chemo; residual tumor present, no mets mentioned"},
    "31528483": {"metastasis": "yes", "recurrence": "no", "is_sft_hpc": True,
                 "note": "Synchronous liver mets at presentation; no recurrence at 18mo"},
    "32221091": {"metastasis": "no", "recurrence": "no", "is_sft_hpc": True,
                 "note": "No mets or recurrence at 3mo FU (short FU, prognosis uncertain)"},
    "32256926": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": False,
                 "note": "NOT SFT/HPC - collision tumor (RCC metastasis within meningioma)"},
    "32351826": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": True,
                 "note": "17F, combined craniofacial surgery+post-op RT; no FU outcome data"},
    "32509567": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": "cohort",
                 "note": "Radiomics diagnostic study of 292 patients; no individual clinical outcome data"},
    "32648385": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": True,
                 "note": "40M, GTR after misdiagnosis; primary presentation, no FU data"},

    # ===== BATCH 7 =====
    "32874741": {"metastasis": "not_mentioned", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "Recurrence within 3mo after initial STR; re-operated with GTR; no mets mentioned"},
    "33145229": {"metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
                  "note": "Neonate, residual tumor static at 9mo; no mets mentioned"},
    "33149660": {"metastasis": "no", "recurrence": "no", "is_sft_hpc": True,
                 "note": "No mets or recurrence at 2yr FU after STR+IMRT"},
    "33194492": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": True,
                 "note": "Newly diagnosed case; STR+ adjuvant RT/chemo recommended; no FU data"},
    "33195652": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "Chest wall met; 4 prior resections for recurrences; died in palliative care"},
    "33327290": {"metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
                 "note": "No recurrence at 1yr FU; no mets mentioned"},
    "33344637": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": "cohort",
                 "note": "97pt imaging diagnostic study; no individual outcome data"},
    "33365177": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": "cohort",
                 "note": "7pt: Case 3 had femur met at 98mo; multiple patients had recurrences (14 total ops for 7 pts)"},
    "33717821": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": True,
                 "note": "39M, operative video of GTR; no specific FU data"},
    "33776686": {"metastasis": "not_mentioned", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "Multiple recurrences (4 relapses), 5 courses of RT; died from brain abscess"},

    # ===== BATCH 8 =====
    "33781051": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": "cohort",
                 "note": "133pt: 31 (23.3%) distant mets; 68 (51%) recurrence"},
    "33799999": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": "cohort",
                 "note": "50pt cohort: 3/18 icSFT/HPC had distant mets (17%); 6/18 (33%) local recurrence"},
    "34007374": {"metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
                 "note": "No recurrence at 12mo FU; no mets mentioned"},
    "34384377": {"metastasis": "not_mentioned", "recurrence": "yes", "is_sft_hpc": "cohort",
                 "note": "66pt: 24/66 (36.4%) had recurrence; metastasis data not reported"},
    "34423005": {"metastasis": "no", "recurrence": "no", "is_sft_hpc": True,
                 "note": "Pleural SFT (not intracranial); no mets/recurrence at 1.5yr FU"},
    "34722234": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": True,
                 "note": "1 HPC among 64 jugular foramen tumors; limited HPC-specific data"},
    "34821426": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": False,
                 "note": "NOT SFT/HPC - intracranial mesenchymal tumor with FET-CREB fusion"},
    "34911493": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": False,
                 "note": "NOT SFT/HPC - dural chondrosarcoma; SFT/HPC only in differential"},
    "34970096": {"metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": False,
                 "note": "NOT SFT/HPC - sinonasal glomangiopericytoma (distinct entity); no recurrence at 21mo"},
    "35059316": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": "cohort",
                 "note": "Radiomics diagnostic study of 147 HPC; no individual outcome data"},

    # ===== BATCH 9 =====
    "35097089": {"metastasis": "no", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "Chest CT showed no nodules; rapid recurrence at 1.5mo; stable on anlotinib >17mo"},
    "35117472": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "Liver met; local recurrence 6yr after initial surgery"},
    "35144139": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": True,
                 "note": "80M, STR+RT; residual tumor stable at 5mo; too early to assess recurrence"},
    "35311127": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": "cohort",
                 "note": "236pt deep learning classification study; no clinical outcome data"},
    "35464552": {"metastasis": "no", "recurrence": "not_mentioned", "is_sft_hpc": True,
                 "note": "No metastatic disease on imaging; 3mo FU planned but not yet done"},
    "35509584": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": True,
                 "note": "34M, GTR via keyhole approach; no FU data mentioned"},
    "35538540": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": "cohort",
                 "note": "36pt: 3 (8.33%) extracranial mets (lung/ovary/bone); 22 (61.1%) recurrence"},
    "35669225": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": True,
                 "note": "86M, total resection; under observation with PET/CT; no FU data yet"},
    "35712477": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": "cohort",
                 "note": "38pt: 2 (5.3%) distant extracranial recurrence; 18 (47.4%) total recurrence"},
    "35720016": {"metastasis": "not_mentioned", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "Recurrent disease 44 days post-resection; no mets mentioned; NED at 34mo after radiosurgery"},

    # ===== BATCH 10 =====
    "35765276": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "Pulmonary+thoracolumbar+multiple mets; intracranial recurrence at 11 and 13yr; died"},
    "35897071": {"metastasis": "not_mentioned", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "6pt: Pts #1 and #5 had multiple prior surgeries suggesting recurrences; 2 deaths from cachexia"},
    "35965927": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": True,
                 "note": "80F, surgery+adjuvant RT; no FU data"},
    "36012988": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": "cohort",
                 "note": "Review article on PET/CT imaging; no individual patient data"},
    "36051139": {"metastasis": "yes", "recurrence": "no", "is_sft_hpc": True,
                 "note": "Solitary liver met from intracranial HPC 7yr prior; no recurrence at 6mo after liver surgery"},
    "36051777": {"metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
                 "note": "No recurrence at 3mo; no mets mentioned"},
    "36092453": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": "cohort",
                 "note": "34pt: 8 (24%) extraneural mets (lung/liver/bone); 18 (53%) local CNS recurrence"},
    "36120639": {"metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
                 "note": "No recurrence at 8mo; no mets mentioned"},
    "36138945": {"metastasis": "no", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "No extracranial mets (staging CT/spinal MRI negative); local in-field recurrence at 7yr"},
    "36249022": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": "cohort",
                 "note": "42pt: 1 liver met (2.4%), 3 bone mets (7.1%); 22 (52.4%) relapsed"},

    # ===== BATCH 11 =====
    "36273870": {"metastasis": "not_mentioned", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "Two recurrences (1.5yr and 1yr after SRS); no mets mentioned"},
    "36281132": {"metastasis": "no", "recurrence": "no", "is_sft_hpc": True,
                 "note": "No mets or recurrence at 3mo (short FU)"},
    "36281561": {"metastasis": "yes", "recurrence": "no", "is_sft_hpc": True,
                 "note": "Liver met 8yr after initial resection; no intracranial recurrence"},
    "36313718": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": False,
                 "note": "NOT SFT/HPC - Ewing sarcoma/PNET; HPC only in differential"},
    "36421340_case1": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
                       "note": "Liver+omentum+bone mets; local recurrence in liver; AWD at 39mo"},
    "36421340_case2": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
                       "note": "Bilobar liver mets+intracranial recurrence; AWD at 73mo"},
    "36421340_case3": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
                       "note": "Bilobar liver+bone+peritoneal mets; multiple recurrences; died of disease"},
    "36654576": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "Lung+bone (T2,humerus) mets at 4yr; progression after pazopanib"},
    "36742362": {"metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
                 "note": "No recurrence during 2yr FU; no mets mentioned"},
    "36755855": {"metastasis": "yes", "recurrence": "not_mentioned", "is_sft_hpc": "cohort",
                 "note": "SEER 650pt: distant mets in 3.1% (n=20); no recurrence data in SEER"},
    "36794737": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "L4+thoracic spine+liver+C4 mets at 6yr; local recurrence at 2.5yr"},
    "37090942": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": False,
                 "note": "NOT SFT/HPC - ectopic pituitary adenoma (PitNET); HPC only in differential"},

    # ===== BATCH 12 =====
    "37260978": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": "cohort",
                 "note": "24pt ADC imaging study; no individual outcome data"},
    "37492853": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "Multiple systemic mets (pancreas/lung/rib/L2/sacrum/iliacus/liver/femur); multiple intracranial recurrences over 14yr"},
    "37554166": {"metastasis": "not_mentioned", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "Multiple recurrences with malignant transformation (I->III); no mets mentioned"},
    "37908275": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "Extracranial mets (kidney/bone/liver/pancreas/lung/pelvis) starting 2010; local intracranial recurrences 2005,2009"},
    "38059253": {"metastasis": "yes", "recurrence": "no", "is_sft_hpc": True,
                 "note": "Isolated C7 spine met 2yr after intracranial SFT grade 3; no local intracranial recurrence"},
    "38251058": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": False,
                 "note": "NOT SFT/HPC - cavernous angioma; STAT6 negative"},
    "38346303": {"metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
                 "note": "No recurrence at 8mo FU; no mets mentioned"},
    "38418608": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": "cohort",
                 "note": "SEER 401pt conditional survival analysis; no individual mets/recurrence data"},
    "38531083": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "4pt: Case 3 had T10 paraspinal met; all 4 had recurrence/progression"},
    "38553768": {"metastasis": "not_mentioned", "recurrence": "yes", "is_sft_hpc": "cohort",
                 "note": "34pt RT study: out-field recurrences in PD cases; 5yr PFS 85.7% in primary group"},

    # ===== BATCH 13 =====
    "38721619": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": "cohort",
                 "note": "93pt embolization study; only 7 SFT/HPC; subgroup outcomes not separately reported"},
    "38741978": {"metastasis": "no", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "Case 1: no mets at 5yr; Case 2: recurrence at 6yr after initial GTR"},
    "38752105": {"metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
                 "note": "No recurrence observed after surgery+RT; no mets mentioned"},
    "38840972": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": True,
                 "note": "54M, GTR via ETSS; referred for RT consideration; no FU data"},
    "38846236": {"metastasis": "not_mentioned", "recurrence": "yes", "is_sft_hpc": "cohort",
                 "note": "14pt: 5/14 (35.7%) recurred; no mets data"},
    "38860106": {"metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
                 "note": "No recurrence at 3mo; PET ordered to rule out mets (result not stated)"},
    "39015488": {"metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
                 "note": "No tumor relapse at 6mo FU; no mets mentioned"},
    "39074397": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "Multiple intracranial disseminated recurrences (CSF); spinal recurrence at T5-7; no extracranial mets"},
    "39165647": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": False,
                 "note": "NOT SFT/HPC - mesenchymal chondrosarcoma; STAT6 negative; HEY1::NCOA2 fusion"},
    "39176306": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": True,
                 "note": "21M, total resection+PORT 50Gy; 6mo MRI mentioned but outcome not explicitly stated"},

    # ===== BATCH 14 =====
    "PMID_39185491": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
                      "note": "Case 3: lung+sacrum mets and multiple local recurrences; died. Cases 1,2: disease-free"},
    "PMID_39416460": {"metastasis": "yes", "recurrence": "not_mentioned", "is_sft_hpc": True,
                      "note": "Both cases: systemic mets (liver/sacrum/vertebra/ilium/lung/pelvis); prior intracranial primary"},
    "PMID_39429707": {"metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
                      "note": "No recurrence at 1yr post-RT; no mets mentioned"},
    "PMID_39547032": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": True,
                      "note": "31M dedifferentiated SFT; only 2mo FU"},
    "PMID_39691143": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": True,
                      "note": "Collision tumor; patient died within 1mo from colon cancer; SFT primary, no SFT-specific outcomes"},
    "PMID_39712764": {"metastasis": "not_mentioned", "recurrence": "yes", "is_sft_hpc": True,
                      "note": "Recurred 4mo after prior GK; treated with ZAP-X; SD at 13mo"},
    "PMID_39822408": {"metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
                      "note": "No recurrence at 5yr FU; no mets mentioned"},
    "PMID_39928800": {"metastasis": "no", "recurrence": "yes", "is_sft_hpc": True,
                      "note": "12pt: no distant mets; 3/12 (25%) in situ recurrence"},
    "PMID_39931223": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": False,
                      "note": "NOT SFT/HPC - supratentorial neuroblastoma; HPC only imaging differential"},
    "PMID_40099070": {"metastasis": "not_mentioned", "recurrence": "yes", "is_sft_hpc": True,
                      "note": "Tumor regrew ~4yr after initial surgery+RT (54Gy); this presentation represents recurrence/progression"},

    # ===== BATCH 15 =====
    "40135019": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": "cohort",
                 "note": "23pt ADC imaging study; no individual outcome data"},
    "40285936": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "L5 spine met at 1yr (malignant transformation to grade 3); twice intracranial recurrence"},
    "40354004": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "Sacral+pubic bone mets+cervical lymph node mets; multiple local recurrences; died"},
    "40384953": {"metastasis": "yes", "recurrence": "no", "is_sft_hpc": True,
                 "note": "Femur+kidney mets 8-11yr after surgery; no local recurrence"},
    "40528064": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": "cohort",
                 "note": "310 SFT radiomics diagnostic study; no individual outcome data"},
    "40597169": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": "cohort",
                 "note": "17pt: all had distant mets (lung 9, bone 13, liver 2 etc); 14/17 in situ recurrence"},
    "40603922": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": "cohort",
                 "note": "Meta-analysis of 419 patients; no individual patient data"},
    "40770814": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": "cohort",
                 "note": "223pt: 14 (6.3%) extracranial mets; 80 (35.9%) local recurrence"},
    "40799885": {"metastasis": "not_mentioned", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "Case 1 had 2 prior partial resections (recurrences); after GTR+embolization, no recurrence at FU"},
    "40886006": {"metastasis": "yes", "recurrence": "no", "is_sft_hpc": True,
                 "note": "Intracranial dissemination to lateral ventricle at 28mo; no local spinal recurrence; died 17mo later"},
    "40979476": {"metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
                 "note": "Disease-free at 6mo FU; no mets mentioned"},
    "41140989": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": True,
                 "note": "62F, GTR+adjuvant RT; recent case, no specific FU data beyond 'neurologically stable'"},

    # ===== BATCH 16 =====
    "41569933": {"metastasis": "yes", "recurrence": "no", "is_sft_hpc": True,
                 "note": "Chest wall+lumbar spine+liver mets (before any surgery!); no local recurrence at 6-7yr"},
    "41836984": {"metastasis": "yes", "recurrence": "not_mentioned", "is_sft_hpc": True,
                 "note": "Drop met to C7-T1 at 2 weeks post-op; family declined further treatment; long-term unknown"},
    "41896408": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": "cohort",
                 "note": "NCDB 427pt study; database does not capture mets or recurrence"},
    "41912261": {"metastasis": "no", "recurrence": "no", "is_sft_hpc": True,
                 "note": "No spinal seeding; no recurrence at 18mo FU"},
    "41941836": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "Multiple intracranial+extracranial mets (spine/ribs/lung/liver/pancreas); multiple progressions; died ~8yr"},
    "41941841": {"metastasis": "not_mentioned", "recurrence": "not_mentioned", "is_sft_hpc": False,
                 "note": "NOT SFT/HPC - neurosarcoidosis; SFT only in differential"},
    "42254181": {"metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
                 "note": "No signs/symptoms of recurrence at 3mo FU; no mets mentioned"},
    "42256992": {"metastasis": "not_mentioned", "recurrence": "no", "is_sft_hpc": True,
                 "note": "Disease-free survival at 6mo FU; no mets mentioned"},
    "42339327": {"metastasis": "no", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "No distant mets on pre-op workup; suspected recurrence based on recurrent scalp swelling"},
    "42346223": {"metastasis": "yes", "recurrence": "yes", "is_sft_hpc": True,
                 "note": "Pancreatic met 11yr after initial diagnosis; multiple intracranial recurrences; recurrent pancreatic disease"},
}

# ============================================================
# MERGE AND OUTPUT
# ============================================================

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
    "recurrence", "recurrence_source",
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
        row = {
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
        }
        # Add manual judgments
        if pmid in judgments:
            j = judgments[pmid]
            row["metastasis_judgment"] = j["metastasis"]
            row["recurrence_judgment"] = j["recurrence"]
            row["is_sft_hpc"] = str(j["is_sft_hpc"])
            row["judgment_note"] = j["note"]
        else:
            # Handle PMID with suffix like _case1, _case2, _case3
            row["metastasis_judgment"] = "not_judged"
            row["recurrence_judgment"] = "not_judged"
            row["is_sft_hpc"] = "unknown"
            row["judgment_note"] = f"PMID {pmid} not found in judgments dict"
        all_rows.append(row)

# Sort by PMID
all_rows.sort(key=lambda x: x["pmid"])

# ============================================================
# STATISTICS (based on manual judgments, SFT/HPC-only articles)
# ============================================================

# Only count confirmed SFT/HPC cases (is_sft_hpc == True or "cohort")
# Exclude False (different tumor entities)
sft_rows = [r for r in all_rows if r["is_sft_hpc"] in ("True", "cohort")]

total = len(sft_rows)

met_yes = [r for r in sft_rows if r["metastasis_judgment"] == "yes"]
met_no = [r for r in sft_rows if r["metastasis_judgment"] == "no"]
met_na = [r for r in sft_rows if r["metastasis_judgment"] == "not_mentioned"]
met_evaluable = len(met_yes) + len(met_no)

rec_yes = [r for r in sft_rows if r["recurrence_judgment"] == "yes"]
rec_no = [r for r in sft_rows if r["recurrence_judgment"] == "no"]
rec_na = [r for r in sft_rows if r["recurrence_judgment"] == "not_mentioned"]
rec_evaluable = len(rec_yes) + len(rec_no)

stats_lines = []
stats_lines.append("=" * 70)
stats_lines.append("FINAL CLINICAL DATA EXTRACTION STATISTICS (Manual Judgment)")
stats_lines.append("=" * 70)
stats_lines.append(f"\nTotal entries processed: {len(all_rows)}")
stats_lines.append(f"Confirmed SFT/HPC articles (including cohort studies): {total}")
stats_lines.append(f"Different tumor entities excluded: {len(all_rows) - total}")
stats_lines.append("")
stats_lines.append("NOTE: Each entry represents one article/case report.")
stats_lines.append("For cohort studies, 'yes' means the study reported metastasis/recurrence")
stats_lines.append("in at least some patients; 'no' means the study explicitly stated no")
stats_lines.append("metastasis/recurrence occurred in the cohort.")
stats_lines.append("")

stats_lines.append(f"{'='*40}")
stats_lines.append("METASTASIS (转移) - Manual Judgment")
stats_lines.append(f"{'='*40}")
stats_lines.append(f"  Yes (有转移):              {len(met_yes):>4}  ({len(met_yes)/max(met_evaluable,1)*100:.1f}% of evaluable)")
stats_lines.append(f"  No (无转移):               {len(met_no):>4}  ({len(met_no)/max(met_evaluable,1)*100:.1f}% of evaluable)")
stats_lines.append(f"  ---")
stats_lines.append(f"  Evaluable total:           {met_evaluable:>4}")
stats_lines.append(f"  Not mentioned:             {len(met_na):>4}")
stats_lines.append(f"")
stats_lines.append(f"  Metastasis rate (among evaluable articles that discuss metastasis):")
stats_lines.append(f"  {len(met_yes)} / {met_evaluable} = {len(met_yes)/max(met_evaluable,1)*100:.1f}%")
stats_lines.append(f"")
stats_lines.append(f"  Note: 'Not mentioned' articles were excluded from the rate calculation")
stats_lines.append(f"  because the authors simply did not discuss metastasis status.")
stats_lines.append(f"  If including all {total} SFT/HPC articles as denominator:")
stats_lines.append(f"  {len(met_yes)} / {total} = {len(met_yes)/max(total,1)*100:.1f}% mention metastasis")

stats_lines.append(f"\n{'='*40}")
stats_lines.append("RECURRENCE (复发) - Manual Judgment")
stats_lines.append(f"{'='*40}")
stats_lines.append(f"  Yes (有复发):              {len(rec_yes):>4}  ({len(rec_yes)/max(rec_evaluable,1)*100:.1f}% of evaluable)")
stats_lines.append(f"  No (无复发):               {len(rec_no):>4}  ({len(rec_no)/max(rec_evaluable,1)*100:.1f}% of evaluable)")
stats_lines.append(f"  ---")
stats_lines.append(f"  Evaluable total:           {rec_evaluable:>4}")
stats_lines.append(f"  Not mentioned:             {len(rec_na):>4}")
stats_lines.append(f"")
stats_lines.append(f"  Recurrence rate (among evaluable articles that discuss recurrence):")
stats_lines.append(f"  {len(rec_yes)} / {rec_evaluable} = {len(rec_yes)/max(rec_evaluable,1)*100:.1f}%")
stats_lines.append(f"")
stats_lines.append(f"  If including all {total} SFT/HPC articles as denominator:")
stats_lines.append(f"  {len(rec_yes)} / {total} = {len(rec_yes)/max(total,1)*100:.1f}% mention recurrence")

stats_lines.append(f"\n{'='*40}")
stats_lines.append("ARTICLES REPORTING METASTASIS (Yes):")
stats_lines.append(f"{'='*40}")
for r in met_yes:
    stats_lines.append(f"  {r['pmid']}: {r['title'][:80]}")

stats_lines.append(f"\n{'='*40}")
stats_lines.append("ARTICLES WITHOUT METASTASIS (No):")
stats_lines.append(f"{'='*40}")
for r in met_no:
    stats_lines.append(f"  {r['pmid']}: {r['title'][:80]}")

stats_lines.append(f"\n{'='*40}")
stats_lines.append("ARTICLES REPORTING RECURRENCE (Yes):")
stats_lines.append(f"{'='*40}")
for r in rec_yes:
    stats_lines.append(f"  {r['pmid']}: {r['title'][:80]}")

stats_lines.append(f"\n{'='*40}")
stats_lines.append("ARTICLES WITHOUT RECURRENCE (No):")
stats_lines.append(f"{'='*40}")
for r in rec_no:
    stats_lines.append(f"  {r['pmid']}: {r['title'][:80]}")

# Write files FIRST (before printing to console, to avoid Unicode issues)
with open(stats_file, "w", encoding="utf-8") as f:
    f.write("\n".join(stats_lines))

with open(output_csv, "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(all_rows)

print("=" * 70)
print(f"Done! {len(all_rows)} entries written to {output_csv}")
print(f"Statistics written to {stats_file}")
print(f"Of these, {total} are confirmed SFT/HPC articles used for statistics")
print(f"({len(all_rows) - total} entries are different tumor entities and were excluded from statistics)")
print("")
print("KEY STATISTICS:")
print(f"  Metastasis (transfer):")
print(f"    Rate among evaluable articles: {len(met_yes)}/{met_evaluable} = {len(met_yes)/max(met_evaluable,1)*100:.1f}%")
print(f"    Among all SFT/HPC articles: {len(met_yes)}/{total} = {len(met_yes)/max(total,1)*100:.1f}%")
print(f"  Recurrence:")
print(f"    Rate among evaluable articles: {len(rec_yes)}/{rec_evaluable} = {len(rec_yes)/max(rec_evaluable,1)*100:.1f}%")
print(f"    Among all SFT/HPC articles: {len(rec_yes)}/{total} = {len(rec_yes)/max(total,1)*100:.1f}%")
