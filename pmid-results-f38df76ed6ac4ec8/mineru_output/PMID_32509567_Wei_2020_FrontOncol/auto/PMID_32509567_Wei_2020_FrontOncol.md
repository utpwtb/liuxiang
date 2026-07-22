# Accurate Preoperative Distinction of Intracranial Hemangiopericytoma From Meningioma Using a Multihabitat and Multisequence-Based Radiomics Diagnostic Technique

## OPEN ACCESS

Edited by: Hailiang Tang, Huashan Hospital Affiliated to Fudan University, China

Reviewed by: Tao Xu,   
Shanghai Changzheng Hospital, China Hua He,   
Shanghai Changzheng Hospital, China Xiaohua Qian, Shanghai Jiao Tong University, China

\*Correspondence: Jie Tian tian@ieee.org Dabiao Zhou dabiaozhou@163.com

<sup>†</sup>These authors have contributed equally to this work

Specialty section: This article was submitted to Neuro-Oncology and Neurosurgical Oncology, a section of the journal Frontiers in Oncology

Received: 12 February 2020   
Accepted: 25 March 2020   
Published: 19 May 2020

Wei J, Li L, Han Y, Gu D, Chen Q, Wang J, Li R, Zhan J, Tian J and   
Zhou D (2020) Accurate Preoperative Distinction of Intracranial Hemangiopericytoma From   
Meningioma Using a Multihabitat and Multisequence-Based Radiomics Diagnostic Technique. Front. Oncol. 10:534. doi: 10.3389/fonc.2020.00534

Jingwei Wei<sup>1,2,3†</sup>, Lianwang Li<sup>4†</sup>, Yuqi Han<sup>1,2,3†</sup>, Dongsheng Gu<sup>1,2,3</sup>, Qian Chen<sup>5</sup>, Junmei Wang<sup>6</sup>, Runting Li<sup>4</sup>, Jiong Zhan<sup>5</sup>, Jie Tian<sup>1,2,3,7,8</sup>\* and Dabiao Zhou<sup>4,9</sup>\*

<sup>1</sup> The Key Laboratory of Molecular Imaging, Chinese Academy of Sciences Institute ofAutomation, Beijing, China, <sup>2</sup> Beijing Key Laboratory of Molecular Imaging, Beijing, China, <sup>3</sup> The key Laboratory of Molecular Imaging, University of Chinese Academy of Sciences, Beijing, China, <sup>4</sup> Department of Neurosurgery, Beijing Tiantan Hospital, Capital Medical University, Beijing, China, <sup>5</sup> Department of Radiology, Beijing Neurosurgical Institute, Beijing, China, <sup>6</sup> Department of Neuropathology, Beijing Neurosurgical Institute, Beijing, China, <sup>7</sup> Advanced Innovation Center for Big Data-Based Precision Medicine, School of Medicine, Beihang University, Beijing, China, <sup>8</sup> Engineering Research Center of Molecular and Neuro Imaging of Ministry of Education, School of Life Science and Technology, Xidian University, Xi’an, China, <sup>9</sup> China National Clinical Research Center for Neurological Diseases, Beijing, China

Background: Intracranial hemangiopericytoma (IHPC) and meningioma are both meningeal neoplasms, but they have extremely different malignancy and outcomes. Because of their similar radiological characteristics, they are difficult to distinguish prior to surgery, leading to a high rate of misdiagnosis.

Methods: We enrolled 292 patients (IHPC, 155; meningiomas, 137) with complete clinic-radiological and histopathological data, from a 10-year database established at Tiantan hospital. Radiomics analysis of tumor and peritumoral edema was performed on multisequence magnetic resonance images, and a fusion radiomics signature was generated using a machine-learning strategy. By combining clinic-radiological data with the fusion radiomics signature, we developed an integrated diagnostic approach that we named the IHPC and Meningioma Diagnostic Tool (HMDT).

Results: The HMDT displayed remarkable diagnostic ability, with areas under the curve (AUCs) of 0.985 and 0.917 in the training and validation cohorts, respectively. The calibration curve showed excellent agreement between the diagnosis predicted by HMDT and the histological outcome, with p-values of 0.801 and 0.622 for the training and the validation cohorts, respectively. Cross-validation showed no statistical difference across three divisions of the cohort, with average AUCs of 0.980 and 0.941 for the training and validation cohorts, respectively. Stratification analysis showed consistent performance of the HMDT in distinguishing IHPC from highly misdiagnosed subgroups of grade I meningioma and angiomatous meningioma (AM) with AUCs of 0.913 and 0.914 in the validation cohorts for the two subgroups.

Conclusions: By integrating clinic-radiological information with radiomics signature, the proposed HMDT could assist in preoperative diagnosis to distinguish IHPC from meningioma, providing the basis for strategic decisions regarding surgery.

Keywords: intracranial hemangiopericytoma, meningioma, diagnosis, magnetic resonance imaging, radiomics

## INTRODUCTION

Intracranial hemangiopericytoma (IHPC) and meningioma are both meningeal neoplasms that share similar radiological characteristics (1). However, they have distinct histologic characteristics and biological behaviors (2–4). Unlike the majority of meningiomas, IHPC is malignant (WHO grade II– III) and has a relentless tendency to recur and metastasize (2, 4, 5). After the first relapse, sequential recurrence of IHPC is more frequent and the efectiveness of therapies decreases markedly. Hence, maximal surgical resection is imperative in the initial treatment of IHPC (6, 7). Because IHPC is highly vascularized, there is also a high risk of fatal blood loss during surgery (4).

These diferences between IHPC and meningioma mean that accurate preoperative diagnosis is critically important for treatment planning. However, the high degree of overlap in the radiological characteristics has posed a great challenge for preoperative radiological diagnosis (8, 9). This challenge is also evident in the data used in this study, in which 70% of IHPCs were radiologically misdiagnosed as meningiomas and only identified by post-operative pathology analysis.

Although previous studies proved that CT/MRI-based characteristics may contribute to the diagnosis of IHPC, these are qualitative characteristics that are subject to observational bias, resulting in a high level of misdiagnosis of patients with IHPC (8, 10, 11). Imaging texture-based studies have shown that quantitative imaging features from MRI can be efective markers for distinguishing IHPCs and meningiomas (12, 13). However, studies to date lack convincing validation, and due to the small sample size, these models demonstrate only a simple correlation, which has limited clinical utility.

Radiomics, as an emerging medical image processing technique, provides a promising solution to solve this clinical problem. Radiomics can achieve the automatic extraction of high-throughput and high-dimensional imaging features from encrypted big medical imaging data (14, 15). By combining imaging information with preoperative clinical/empirical knowledge, it can identify patterns and subtypes relevant for tumor diagnosis, the evaluation of treatment efects, and prognosis (14, 16–18). Radiomics has been widely applied to predict pathological or genetic phenotypes in intra axil tumors, especially gliomas (19, 20). However, the utility of radiomics in diferentiating IHPC and meningioma by multisequence MRI has yet to be established.

In this study, we conducted a retrospective analysis of high-quality data from a 10-year cohort of patients with histopathologically confirmed IHPCs and meningiomas, using multisequence and multihabitat radiomics pipeline to test the ability of radiomics to achieve high accuracy, preoperative diagnosis of IHPC and meningioma in order to assist in presurgery planning for the management and treatment of the two types of tumor.

## MATERIALS AND METHODS

## Patient Enrollment

Patients were retrospectively enrolled by searching the Picture Archiving and Communications System in our hospital from January 2008 to December 2018. Clinical data were retrieved from the Electronic Medical Record. Patients were randomly split into training (n = 204) and validation cohorts (n = 88). The study was approved by the institutional review board, and all patient records and information were anonymized and deidentified. The Chinese Clinical Trial Registry identifier of the study was ChiCTR1900022671.

The inclusion criteria were as follows: (1) MR images acquired no more than 1 month before surgery; (2) preoperative standard MR imaging that included T1WI, CE-T1WI, and T2WI sequences; and (3) complete clinical records at initial diagnosis. The exclusion criteria were as follows: (1) history of craniotomy, biopsy, radiotherapy, or chemotherapy; (2) recurring tumors or multiple lesions; and (3) low-quality or unclear MRIs.

The histopathological examination and MR imaging acquisition are provided in Supplementary Appendix E1.

## Development of HMDT

Preoperative clinical and radiological information may reflect and depict diferent phenotypes of IHPC and meningioma; thus, we comprehensively integrated correlated clinical, radiological, and radiomics data stream into a machine learning–based model, named IHPC and Meningioma Diagnostic Tool (HMDT), to improve accurate diagnosis of IHPC and meningiomas.

## Selection of Preoperative Clinical and Radiological Factors

A total of 14 preoperative clinical/radiological factors were analyzed as potential efective factors as reported in the references (4, 6, 8, 10, 19–24). Univariable and multivariable analyses were used to identify efective factors for the diagnosis and were integrated into a clinical model by logistic regression modeling. Detailed description of radiological factors is shown in Supplementary Appendix E2.

## Radiomics Analysis

The radiomics analysis process was structured in three phases: radiomic feature extraction, key feature selection, and radiomics signature construction.

Initially, a set of 473 radiomic features were extracted from segmented tumor and peritumoral edema habitats using the Pyradiomics tool (https://pyradiomics.readthedocs. io). These radiomic features fall into four broad categories: shape and size, first-order statistics, textural, and wavelet features. The process of tumor segmentation is described in Supplementary Appendix E3. The detailed description of the radiomic feature definition is provided in Supplementary Appendix E4.

Feature selection was primarily conducted by assessing feature stability and reproducibility via calculating the concordance correlation coeficient (CCC) and the intraclass correlation coeficient (ICC). Multiclinician, multi-time-point, and perturbation segmentation manners for feature robustness assessment are described in Supplementary Appendix E5. We further applied the Mann–Whitney U-test to select diagnosis outcome-related radiomic features with $\mathbf { a } \ p < 0 . 0 5 .$

TABLE 1 | Baseline characteristics in training and validation cohorts.
<table><tr><td rowspan="2">Characteristics</td><td colspan="3">Training cohort (n = 204)</td><td colspan="3">Validation cohort (n = 88)</td><td rowspan="2">P (inter)</td></tr><tr><td>IHPC (n = 109)</td><td>Meningioma (n = 95)</td><td>P (intra)</td><td>IHPC (n = 46)</td><td>Meningioma (n = 42)</td><td>P (intra)</td></tr><tr><td>Age</td><td>43 (31.51)</td><td>50 (39.58)</td><td>0.003</td><td>42 (28.49)</td><td>51 (38.58)</td><td>0.015</td><td>0.570</td></tr><tr><td>(median [IQR]) Gender</td><td></td><td></td><td></td><td></td><td></td><td></td><td>0.359</td></tr><tr><td>Male</td><td>56 (51.4)</td><td>44 (46.3)</td><td>0.471</td><td>22 (47.8)</td><td>16 (38.1)</td><td>0.357</td><td></td></tr><tr><td>Female</td><td>53 (51.0)</td><td>51 (53.7)</td><td></td><td>24 (52.2)</td><td>26 (61.9)</td><td></td><td></td></tr><tr><td>Course of disease</td><td>4 (2.12)</td><td>6 (1.24)</td><td>0.063</td><td>3 (2.12)</td><td>4.5 (1.24)</td><td>0.177</td><td>0.439</td></tr><tr><td>(median [IQR]) Location 1</td><td></td><td></td><td></td><td></td><td></td><td></td><td>0.240</td></tr><tr><td>Frontal</td><td>44 (40.4)</td><td>64 (67.4)</td><td>&lt;0.001</td><td>21 (45.7)</td><td>19 (45.2)</td><td>0.969</td><td></td></tr><tr><td>Posterior</td><td>65 (59.6)</td><td>31 (32.6)</td><td></td><td>25 (54.3)</td><td>23 (54.8)</td><td></td><td></td></tr><tr><td>Location 2</td><td></td><td></td><td></td><td></td><td></td><td></td><td>0.730</td></tr><tr><td>Supra</td><td>84 (77.1)</td><td>89 (93.7)</td><td>0.001</td><td>35 (76.1)</td><td>41 (97.6)</td><td>0.003</td><td></td></tr><tr><td>Infra</td><td>25 (22.9)</td><td>6 (6.3)</td><td></td><td>11 (23.9)</td><td>1 (2.4)</td><td></td><td></td></tr><tr><td>Location 3</td><td></td><td></td><td></td><td></td><td></td><td></td><td>0.732</td></tr><tr><td>Left</td><td>35 (32.1)</td><td>34 (35.8)</td><td>0.041</td><td>11 (23.9)</td><td>23 (54.8)</td><td>0.001</td><td></td></tr><tr><td>Right</td><td>34 (31.2)</td><td>41 (43.2)</td><td></td><td>15 (32.6)</td><td>15 (35.7)</td><td></td><td></td></tr><tr><td>Both</td><td>40 (36.7)</td><td>20 (21.1)</td><td></td><td>20 (43.5)</td><td>4 (9.5)</td><td></td><td></td></tr><tr><td>Midline type</td><td></td><td></td><td></td><td></td><td></td><td></td><td>0.148</td></tr><tr><td>Yes</td><td>81 (74.3)</td><td>64 (67.4)</td><td>0.275</td><td>35 (76.1)</td><td>20 (47.6)</td><td></td><td></td></tr><tr><td>No</td><td>28 (25.7)</td><td>31 (32.6)</td><td></td><td>11 (23.9)</td><td>22 (52.4)</td><td>0.006</td><td></td></tr><tr><td>Venous sinus invasion</td><td></td><td></td><td></td><td></td><td></td><td></td><td>0.801</td></tr><tr><td>Yes</td><td>49 (45.0)</td><td>47 (49.5)</td><td>0.519</td><td>22 (47.8)</td><td>18 (42.9)</td><td></td><td></td></tr><tr><td>No</td><td>60 (55.0)</td><td>48 (50.5)</td><td></td><td>24 (52.2)</td><td>24 (57.1)</td><td>0.640</td><td></td></tr><tr><td>Dural tail sign</td><td></td><td></td><td></td><td></td><td></td><td></td><td>0.169</td></tr><tr><td>Yes</td><td>18 (16.5)</td><td>52 (54.7)</td><td>&lt;0.001</td><td>5 (10.9)</td><td>18 (42.9)</td><td>0.001</td><td></td></tr><tr><td>No</td><td>91 (83.5)</td><td>43 (45.3)</td><td></td><td>41 (89.1)</td><td>24 (57.1)</td><td></td><td></td></tr><tr><td>Tumor shape</td><td></td><td></td><td></td><td></td><td></td><td></td><td>0.080</td></tr><tr><td>Regular</td><td>11 (10.1)</td><td>9 (9.5)</td><td>0.882</td><td>5 (10.9)</td><td>10 (23.8)</td><td>0.107</td><td></td></tr><tr><td>Irregular</td><td>98 (89.9)</td><td>86 (90.5)</td><td></td><td>41 (89.1)</td><td>32 (76.2)</td><td></td><td></td></tr><tr><td>Enhancement pattern</td><td></td><td></td><td></td><td></td><td></td><td></td><td>0.997</td></tr><tr><td>Homogeneous</td><td>25 (22.9)</td><td>19 (20.0)</td><td>0.611</td><td>10 (21.7)</td><td>9 (21.4)</td><td>0.972</td><td></td></tr><tr><td>Heterogeneous</td><td>84 (77.1)</td><td>76 (80.0)</td><td></td><td>36 (78.3)</td><td>33 (78.6)</td><td></td><td></td></tr><tr><td>Tumor margin</td><td></td><td></td><td></td><td></td><td></td><td></td><td>0.314</td></tr><tr><td>Clear</td><td>20 (18.3)</td><td>31 (32.6)</td><td>0.019</td><td>11 (23.9)</td><td>16 (38.1)</td><td>0.150</td><td></td></tr><tr><td>Unclear</td><td>89 (81.7)</td><td>64 (67.4)</td><td></td><td>35 (76.1)</td><td>26 (61.9)</td><td></td><td></td></tr><tr><td>Peritumoral edema</td><td></td><td></td><td></td><td></td><td></td><td></td><td>0.075</td></tr><tr><td>Absent Moderate</td><td>25 (22.9)</td><td>13 (13.7)</td><td>0.007</td><td>16 (34.8)</td><td>11 (26.2)</td><td>0.052</td><td></td></tr><tr><td></td><td>60 (63.2)</td><td>75 (68.8)</td><td></td><td>28 (60.9)</td><td>22 (52.4)</td><td></td><td></td></tr><tr><td>Extensive</td><td>9 (8.3)</td><td>22 (23.2)</td><td></td><td>2 (4.3)</td><td>9 (21.4)</td><td></td><td></td></tr><tr><td>Serpentine signal voids</td><td></td><td></td><td>0.003</td><td></td><td></td><td></td><td>0.699</td></tr><tr><td>Yes No</td><td>96 (88.1) 13 (11.9)</td><td>68 (71.6) 27 (28.4)</td><td></td><td>40 (87.0) 6 (13.0)</td><td>29 (69.0) 13 (31.0)</td><td>0.041</td><td></td></tr><tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr></table>

IHPC, intracranial hemangiopericytoma; P (Intra) is the result of univariable analyses between methylated and unmethylated groups; P (Inter) represents whether there exists significant difference between training and validation cohorts; IQR represents the interquartile range. Unless otherwise specified, data are numbers of patients, with percentages in parentheses.

On the basis of this initial selection of promising variables, we then compared 64 radiomics modeling strategies including the 16 feature selection algorithms and 4 classifiers most commonly used in radiomics studies (12, 25). A detailed account of the 64 strategies is provided in Supplementary Appendix E6. Recursive feature elimination and random forest stood out as the optimal feature selection algorithm and classifier for radiomics signature construction.

The above radiomics pipeline was then conducted on T1WI-tumor, CE-T1WI-tumor, T2WI-tumor, T1WI-edema, CE-T1WI-edema, and T2WI-edema, respectively. Consequently, six radiomics signatures were acquired. A fusion radiomics signature was constructed by integrating the six single signatures by logistic regression modeling.

## Integrated HMDT Model and Nomogram Construction

The HMDT was constructed by integrating efective clinicradiological factors with the fusion radiomics signature. We adopted the Akaike information criterion (AIC) to select optimal incorporated factors and utilized logistic regression modeling to perform HMDT construction. In addition, a nomogram was drawn to manifest the contribution of each of the included parameters according to their weighted proportions in the model.

## Model Assessment

## Diagnostic Performance Assessment

The diagnostic power of the proposed models was evaluated by the receiver operating characteristic (ROC) curve, area under the curve (AUC), accuracy, sensitivity, and specificity. Comparisons between AUCs were performed with the Delong test, and comparisons between specificity and sensitivity were performed by Pearson’s chi-square test. Calibration curves were plotted to evaluate the calibration power of the nomogram with the Hosmer Lemeshow test. To quantify the discrimination ability of the nomogram, Harrell’s C-index was calculated.

![](images/b3a3bb23df54e78ca5e3bbdaf60b0bbe2fcc20fbe871036c628c79897d0ee5c9.jpg)  
FIGURE 1 | Distribution of enrolled patients. Left circle represents cases of radiologically diagnosed IHPCs; right circle represents cases of pathologically diagnosed IHPCs. Intersection (purple) of two circles represents 46 cases of enrolled IHPCs, which were correctly diagnosed by radiology; 137 cases of pathologically diagnosed meningiomas were radiologically misdiagnosed as IHPCs (blue); 109 cases of pathological diagnosed IHPCs were radiologically misdiagnosed as meningiomas (pink).

## Assessing the Diagnostic Robustness of HMDT

To test the model robustness, we randomly divided the enrolled cohorts into training and corresponding validation cohorts three times and labeled these Groups 1, 2, and 3. The division ratio remained 7:3 for each operation. AUCs were compared using the Delong test to show whether the change of dataset would afect the performance of the HMDT. At the same time, three-fold cross-validation was performed to elude the efect of sample divisions.

## Stratification Analysis

In light of the need to consider subpopulations in which IHPC and meningioma diagnosis is more dificult, we performed stratification analysis based on age and radiological behavior (tumor shape and dural tail sign), as well as pathological grade and subtype. Considering the majority of IHPCs that were misdiagnosed using MRI were WHO grade I meningiomas, especially angiomatous meningiomas (AMs), we conducted additional subpopulation analysis of WHO grade I meningiomas and AMs.

## Clinical Usefulness

The clinical validity of the HMDT was assessed by decision curve analysis. Furthermore, we developed a software embedded HMDT model with a user-friendly interface. This online tool can be freely downloaded and activated using the application file provide in the reference<sup>1</sup>. User instructions are provided in Supplementary Appendix E7.

## Statistical Analysis

Statistical analysis was performed with PASW Statistics, version 18.0 (SPSS Inc., Chicago, IL, USA) and R software, version 3.4.1 (www.R-project.org). Statistical significance was defined with a two-sided p < 0.05.

## RESULTS

## Baseline Characteristics

The baseline characteristics are summarized in Table 1. There were no significant diferences between the training and validation cohorts in terms of their demographic, clinical, or radiological characteristics (p = 0.075–0.997).

A total of 292 cases were enrolled in this study, of which 137 cases were pathologically diagnosed as meningiomas and 155 cases were pathologically diagnosed as IHPCs. Radiologically, all the enrolled meningiomas were misdiagnosed as IHPCs and 109 enrolled IHPCs were misdiagnosed as meningiomas. Only the remaining 46 cases of enrolled IHPCs were correctly radiologically diagnosed (Figure 1). Based on the 2016 WHO classification of CNS tumors, the pathological grades of these patients were as follows: 97 WHO grade II IHPCs, 58 WHO grade III IHPCs, 112 WHO grade I meningiomas, 22 WHO grade II meningiomas, and 3 WHO grade III meningiomas. There was no significant diference in the distribution of IHPC and meningioma between the training and validation cohorts $( p = 0 . 8 5 6 )$

## Selected Clinic-Radiological Factors

Seven clinical/radiological factors were selected as efective diagnostic parameters, which were the course of disease, location (frontal/posterior), location (supra/infra), dural tail sign, tumor margin, peritumoral edema, and serpentine signal voids. The AUC for each single clinic-radiological factor turned out to be <0.6 in the validation cohort. The result of uni- and multivariable analysis and AUC of each selected factor is shown in Supplementary Table 1.

## Diagnostic Performance of the Clinical Model

Combining the seven single clinical/radiological factors into a multiparametric clinical model significantly increased the diagnostic power (training: $p \ < \ 0 . 0 0 1 ;$ validation: $p = 0 . 0 0 2 )$ The AUCs of the clinical model were 0.841 and 0.766 in the training and validation cohorts, respectively. Detailed predictive indicators, the ROC curve, and the violin graph of the clinical model are shown in Table 2, Figure 2, and Supplementary Figure 1, respectively.

## Diagnostic Performance of Quantitative Radiomics Signatures

When combining the six single radiomics signatures, the fusion signature reached satisfactory AUCs of 0.979 and 0.902 in the training and validation cohorts, respectively. The process of feature selection is shown in Supplementary Table 2. The selected radiomic features and their diagnostic performance are shown in Supplementary Table 3. Detailed predictive indicators, the ROC curve, and the violin graph of the radiomics signatures are shown in Table 2, Figure 2, and Supplementary Figure 1, respectively. The results from the 64 modeling strategies are shown in Supplementary Table 4. Decision trees of the six single radiomics signatures are shown in Supplementary Figure 2.

## Diagnostic Performance of HMDT

The final integrated HMDT model produced extremely accurate diagnosis of IHPC and meningioma with AUCs of 0.985 and 0.917 in the training and validation cohorts, respectively. The HMDT showed a significant improvement in diagnostic power over the clinical model, with $\textstyle P < 0 . 0 0 1$ and 0.002 in the training and validation cohorts, respectively. Comparing of the HMDT and the fusion radiomics signature showed a numerical increase, but it was not statistically significant in either the training (p = 0.141) or validation $( p = 0 . 1 3 3 )$ cohorts. Detailed predictive indicators, the ROC curve, and the violin graph of the HMDT are shown Table 2, Figure 2, and Supplementary Figure 1, respectively. The heatmap showing the correlation between clinical factors and the selected radiomic features is shown in Supplementary Figure 3.

TABLE 2 | Diagnostic ability of the developed models.
<table><tr><td>Model</td><td colspan="4">Training cohort (n = 204)</td><td colspan="4">Validation cohort (n = 88)</td></tr><tr><td></td><td>AUC (95% CI)</td><td>ACC</td><td>SEN</td><td>SPE</td><td>AUC (95% CI)</td><td>ACC</td><td>SEN</td><td>SPE</td></tr><tr><td>Clinical model</td><td>0.841 (0.787, 0.896)</td><td>0.760</td><td>0.734</td><td>0.790</td><td>0.766 (0.667, 0.863)</td><td>0.659</td><td>0.674</td><td>0.643</td></tr><tr><td>T1_tumor signature</td><td>0.859 (0.810, 0.908)</td><td>0.819</td><td>0.972</td><td>0.642</td><td>0.818 (0.732, 0.904)</td><td>0.716</td><td>0.891</td><td>0.524</td></tr><tr><td>T1_edema signature</td><td>0.768 (0.706, 0.829)</td><td>0.716</td><td>0.927</td><td>0.474</td><td>0.673 (0.569, 0.777)</td><td>0.648</td><td>0.957</td><td>0.310</td></tr><tr><td>T2_tumor signature</td><td>0.858 (0.809, 0.907)</td><td>0.794</td><td>0.927</td><td>0.642</td><td>0.762 (0.666, 0.858)</td><td>0.693</td><td>0.849</td><td>0.524</td></tr><tr><td>T2_edema signature</td><td>0.787 (0.727, 0.846)</td><td>0.750</td><td>0.936</td><td>0.537</td><td>0.711 (0.613, 0.809)</td><td>0.682</td><td>0.957</td><td>0.381</td></tr><tr><td>CE-T1_tumor signature</td><td>0.811 (0.752, 0.870)</td><td>0.755</td><td>0.725</td><td>0.789</td><td>0.731 (0.628, 0.835)</td><td>0.648</td><td>0.630</td><td>0.667</td></tr><tr><td>CE-T1_edema signature</td><td>0.760 (0.699,0.821)</td><td>0.770</td><td>0.982</td><td>0.526</td><td>0.734 (0.652, 0.817)</td><td>0.659</td><td>1.000</td><td>0.286</td></tr><tr><td>Tumor signature</td><td>0.917 (0.877,0.958)</td><td>0.878</td><td>0.973</td><td>0.768</td><td>0.872 (0.799, 0.944)</td><td>0.750</td><td>0.848</td><td>0.643</td></tr><tr><td>Edema signature</td><td>0.808 (0.747, 0.869)</td><td>0.775</td><td>0.973</td><td>0.547</td><td>0.704 (0.597, 0.811)</td><td>0.659</td><td>0.978</td><td>0.310</td></tr><tr><td>Fusion signature</td><td>0.979 (0.959, 0.999)</td><td>0.956</td><td>0.991</td><td>0.916</td><td>0.902 (0.841, 0.964)</td><td>0.818</td><td>0.891</td><td>0.738</td></tr><tr><td>HMDT</td><td>0.985 (0.968, 1)</td><td>0.961</td><td>0.973</td><td>0.947</td><td>0.917 (0.861, 0.972)</td><td>0.852</td><td>0.848</td><td>0.857</td></tr></table>

AUC, area under the curve; CI, confidence interval; ACC, accuracy; SEN, sensitivity; SPE, specificity.

## Robustness of HMDT

In the three randomly assigned training and validation subcohorts, the ROC curves for the clinical model, fusion radiomics signature, and the HMDT overlapped (Figure 2). The Delong test showed that there were no significant diferences among the three subcohorts with a p-value all larger than 0.05. It revealed the robustness of the modeling process and the consistent performance of the models regardless of changes in the cohorts. Detailed performance indicators of the three models are shown in Supplementary Table 5. The result ofthe three-fold cross-validation is shown in Supplementary Table 6.

## Stratification in Difficult-to-Diagnosis Subpopulations

In stratification analysis, the HMDT presented with satisfactory diagnostic power across subpopulations (Table 3). Importantly, in the highly misdiagnosed WHO grade I meningioma group, the HMDT still showed superior diagnostic ability with a high AUC of 0.988/0.914. Surprisingly, the HMDT demonstrated equally satisfactory diagnostic power even in the especially hard to diagnose AM group, with an AUC of 0.997/0.913.

## Nomogram and Software Development for Clinical Use

The graphical nomogram is shown in Figure 3. The Hosmer Lemeshow test yielded no significant diference between the outcomes predicted by the HMDT and the actual histopathological outcomes with a $\mathit { p } \ < \ 0 . 8 0 1$ and 0.622 in the training and validation cohorts, respectively. Decision curve analysis showed that the HMDT performed with a net improvement of 0.21% with cutof probability of 0% in the training cohort and 0.19% improvement with 18% cutof probability in the validation cohort. Furthermore, examples for cases diagnosed using the developed HMDT online tool are provided in Supplementary Appendix E7.

## Typical Case Analysis

Figure 4 presents four typical cases and description of their radiological characteristics. Cases A and B were strongly suspected to be IHPCs on the basis of radiological information, but pathological analysis later found that Case A was meningioma. Cases C and D were strongly suspected to be meningiomas, but Case C was later found to be IHPC. The HMDT successfully diagnosed the four cases in accordance with the pathological results, with high probabilities. The probabilities that Cases A and D would be IHPCs were 7.8 and 0.1%, respectively, and the probabilities that Cases B and C would be IHPCs were 98.2 and 98.4%, respectively. Other results predicted by the HMDT are shown in Supplementary Table 7.

As a further blind test of the added value of the HMDT over diagnoses based on current clinical practice, we asked five junior neurosurgeons (working experience<5 years), two senior neurosurgeons (working experience>10 years), and one expert (working experience>30 years) to distinguish IHPC and meningioma for the four typical cases above. As expected, seven out of eight neurosurgeons wrongly diagnosed Case A as IHPC, and none of the eight neurosurgeons correctly diagnosed Case C as IHPC. The expert double-wrongly diagnosed Cases A and C. The diagnosed results of the eight neurosurgeons for the four cases are shown in Supplementary Table 8.

![](images/51aaeb9f50f6c4e656b63f1dddba1f29e523be599e002c687b6d2c77ff12e2de.jpg)

![](images/1675ca78d21ce0ffd0ef9bf022e76365a31e91b2d8d2b894a088ad8a0a4f9294.jpg)

C  
![](images/f13966a501457a094d05b06b2918a0a83502eb8ce60945cec0c0175840747bee.jpg)

![](images/d57f296794f225594812d062ec07951474ec98392d2a59937904b9e8d01accc0.jpg)

![](images/43fe60f580ce44cd8a537154439873173fc43da24744fd4cfec3de28e47e375b.jpg)

F  
![](images/b754bd598d259b95d3a880d873c1729df99b3cb5d35e72b6f55492b9d8c14d27.jpg)

G Fusion radiomics signature robustness analysis Validation cohort  
H  
![](images/39ab4b654d35692a399a77b4b92f7f8c1c0e2f2b8221291feb9071356054c555.jpg)

![](images/84575089e560957ac6669891bf032280c766c4707ffcbaf140b470469c9be60b.jpg)  
FIGURE 2 | ROC curves and robustness analysis results. ROC curves of the clinical model, the fusion radiomics signature, and the HMDT in the training cohort were shown in (A), and the ROC curves of the three models in the validation cohort were shown in (E). Robustness analysis for the clinical model, the fusion radiomics signature, and the HMDT in the training cohort were shown in (B–D), respectively. For the validation cohort, robustness analysis for the three models were shown in (F–H), respectively.

TABLE 3 | Stratification analysis of HMDT on training and validation cohorts.
<table><tr><td rowspan="2">Subpopulation</td><td colspan="4">Training cohort (n = 204)</td><td colspan="4">Validation cohort (n = 88)</td></tr><tr><td>AUC (95% CI)</td><td>ACC</td><td>SEN</td><td>SPE</td><td>AUC (95% CI)</td><td>ACC</td><td>SEN</td><td>SPE</td></tr><tr><td>Age</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>&lt;44</td><td>0.971 (0.921, 1)</td><td>0.941</td><td>0.946</td><td>0.933</td><td>0.894 (0.797, 0.990)</td><td>0.829</td><td>0.846</td><td>0.800</td></tr><tr><td>≥44</td><td>0.991</td><td>0.966</td><td>0.982</td><td>0.954</td><td>0.933 (0.865, 1)</td><td>0.894</td><td>0.900</td><td>0.889</td></tr><tr><td>Tumor shape</td><td>(0.948, 1)</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>Yes</td><td>1</td><td>0.950</td><td>1</td><td>0.889</td><td>0.930 (0.805, 1)</td><td>0.667</td><td>1</td><td>0.500</td></tr><tr><td>No</td><td>0.983 (0.963,1)</td><td>0.962</td><td>0.980</td><td>0.941</td><td>0.924 (0.866,0.982)</td><td>0.863</td><td>0.829</td><td>0.906</td></tr><tr><td>Dural tail sign</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>Yes</td><td>0.983 (0.957, 1)</td><td>0.929</td><td>1</td><td>0.904</td><td>0.944 (0.849, 1)</td><td>0.739</td><td>1</td><td>0.667</td></tr><tr><td>No</td><td>0.978 (0.945, 1)</td><td>0.970</td><td>0.989</td><td>0.930</td><td>0.904 (0.931, 0.976)</td><td>0.831</td><td>0.878</td><td>0.750</td></tr><tr><td>WHO grade I meningiomas</td><td>0.988 (0.968, 1)</td><td>0.968</td><td>0.973</td><td>0.961</td><td>0.914 (0.854, 0.973)</td><td>0.854</td><td>0.848</td><td>0.861</td></tr><tr><td>Angiomatous meningiomas</td><td>0.997 (0.992, 1)</td><td>0.978</td><td>0.991</td><td>0.920</td><td>0.913 (0.816, 1)</td><td>0.873</td><td>0.935</td><td>0.556</td></tr></table>

AUC, area under the curve; CI, confidence interval; ACC, accuracy; SEN, sensitivity; SPE, specificity.

## DISCUSSION

In this retrospective study, we explored the power ofmultihabitat and multisequence based radiomics for IHPC and meningioma preoperative diagnosis. The proposed efective tool, the HMDT, was developed by integrating clinic-radiological factors and the fusion radiomics signature. The HMDT improved the diagnostic accuracy with a high AUC of 0.985 in the training cohort and 0.917 in the validation cohort, which could enable a more reliable pretherapy diagnostic basis for subsequent treatment strategy making.

Over the past 30 years, previous studies exploring the use of radiological and/or clinical information in IHPC and meningioma preoperative diagnosis have shown some progress. He et al. have proved that the apparent difusion coeficient (ADC) value was eficient for IHPC and AM (26). However, they concluded that conventional MRI and clinical factors fail to correlate with the pathological classification of IHPC and AM. Our rigorously proposed fusion radiomics signature derived from conventional MRI achieved superior performance with an AUC of 0.913 for IHPC and AM diagnosis, which was a significant improvement over the diagnostic power of the ADC value, which had an AUC of only 0.86. We acknowledge that, as other studies have shown, the ADC value contributes to IHPC and meningioma diagnosis (21, 26). However, in this paper, we demonstrate the unexploited power of conventional MRI data. Both conventional and functional MRI data should be fully utilized to increase the radiological diagnosis accuracy for IHPC and meningioma.

In our study, the dural tail sign was incorporated as the only clinic-radiological factor in the HMDT model. Previous studies have proved that narrow-based dural attachment and the absence of a dural tail sign were distinguishable factors in the diagnosis of IHPC and meningioma (8, 10, 11, 27). In our study, the dural tail sign presented a statistically diferent distribution in IHPCs and meningiomas with $\mathsf { a } p < 0 . 0 1$ . This was in concordance with previous results. Because the dural tail sign was associated with the chronic stimulation of meninges by the dural-attached lesion, although IHPC and meningioma are both dural-based tumors, their entirely diferent origin, growth rate, and malignancy may lead to such diversified manifestations of dural attachment and dural tail sign (27). Integrating the dural tail sign into the HMDT did not significantly improve its diagnostic ability, which implies that the quantified fusion radiomics signature has a more significant role in diagnosis than previously reported qualitative radiological factors. However, although it did not show a significant increase, adding the dural tail sign into the HMDT did boost its numerical accuracy. This shows the advantage of the integrated HMDT over the conventional radiological factor and single fusion radiomics signatures.

With regard to radiomic features, our results showed that the majority of selected features turned out to be wavelet features, which reflected multiscale information relating to tumor/edema areas. Through scale and translation operations, wavelet transformation could provide details focused on either high-frequency or low-frequency domains, leading it to be termed a “microscope in mathematics.” Interestingly, we found that for tumor habitat on CE-T1WI, 9 out of 20 features were two-dimensional high-frequency transformation-based features. These features described the edge and details ofthe tumor region. Consistent with existing knowledge, after injection of Gd-DTPA, CE-T1WI could clearly display detailed radiological edge and intratumoral information including the boundary between the tumor and the normal brain tissue, intratumoral micronecrosis, blood supply, and capillary permeability. In terms of the tumor habitat on T2WI, 8 out of 20 features were, on the contrary, two-dimensional low-frequency transformation-based features. These features provided a general view of the tumor, but did not capture its detailed characteristics. Not surprisingly, compared with CE-T1WI, T2WI focused more on the peritumoral edema area. Because of the lower contrast between the edema area and surrounding lesions/tissues, edge information would be weaker on T2WI, but it otherwise displayed the general intensity distribution of the ROI.

![](images/9e1770cf1612cf473487ab34705b69055c9f7e95e51bfbc69ae2a50512fcc36d.jpg)

B  
![](images/cbdf1f2ce6105463a85a58c8888b6d6c81c640489a5791d0b5eeb3daa7b74cfb.jpg)

C  
![](images/8afe44f32102f142d6ae1218f4dc7688e8b5525c35ead8d7704f8bd1587b1316.jpg)

D  
![](images/2496080b67e6a290f382f417742d781800a426123217568e6d1109e3e5f3c534.jpg)

E  
![](images/cf0118dd94b4e58a57192f40e1e85ca24c0c1dcd9e9024c83449b4c99726dedd.jpg)  
FIGURE 3 | Nomogram, calibration curve, and decision analysis curve. The nomogram that showed a linear presentation of the HMDT was shown in (A). The calibration curves in training and validation cohorts were shown in (B,C), respectively. Decision analysis curves in the training and validation cohorts were shown in (D,E). The y-axis represents the net benefit and the x-axis represents the threshold probability.

![](images/e84eea00e29abb15be516723cb378882b18d2ca2e4f8f34ceb47354e11c35f2e.jpg)  
FIGURE 4 | Typical radiologically misdiagnosed cases. The four graphs in row were T2WI in axial view, CE-T1WI in axial and coronal view, and pathological image, respectively. Lesions in Cases (A,B) were supratentorial, posterior, and close to midline in location with internal serpentine signal voids, and absence of peritumoral edema on T2WI; irregular shape, unclear margin, and absence of the dural tail sign on CE-T1WI. Enhancement in Case (A) was heterogeneous, while in Case (B), it was homogeneous. Lesions in Cases (C,D) were supratentorial and lateral in location with extensive peritumoral edema on T2WI; homogeneous enhancement, regular shape, and clear margin on CE-T1WI. Lesion in Case (C) grew in the lateral ventricle without apparent blood supply. Lesion in Case (D) located in the frontal, presenting with internal serpentine signal voids and clear dural tail sign. Actually, Cases (A,D) were pathologically confirmed meningiomas; Cases (B,C) were pathologically confirmed IHPCs.

In our sample cohort, the majority of cases misdiagnosed as IHPCs were WHO grade I meningiomas, and AMs account for one third of these meningiomas. Thus, WHO grade I meningiomas, especially AMs, should be further stratified as a distinct subgroup. Previous studies have also pointed out the dificulty of AM and IHPC diagnosis (28–30). In this respect, the HMDT exceeded our expectations, displaying extremely satisfactory diagnostic ability with an AUC of 0.914 and 0.913 in the validation cohorts for WHO grade I meningioma and AM diagnosis, respectively. This showed that the HMDT not only successfully distinguishes IHPC and meningioma in the overall population but also can accurately diagnose IHPC in dificult cases, providing excellent preoperative guidance for clinicians.

Although this study achieved exciting initial results, a couple of limitations should be mentioned. First, only conventional MR sequences were used in the analysis. Functional MRI data are worthy of further exploration. Second, with a larger sample size, deep learning-based radiomics could be further applied. Third, manual segmentation to draw the tumor lesion was time consuming and labor intensive. Semiautomatic segmentation algorithms should be explored via a neuronetwork on both tumor and peritumoral edema areas.

In conclusion, the HMDT developed as the result of this study can realize high-accuracy diagnosis for IHPC and meningioma through machine learning–based radiomics analysis. The study results indicate that there is no doubt that the HMDT can be used as a clinical tool that has excellent robustness and subpopulation diagnostic power, and that will significantly improve the preoperative diagnosis of IHPC and meningioma, providing crucial information for the planning of subsequent treatment.

## DATA AVAILABILITY STATEMENT

All datasets generated for this study are included in the article/Supplementary Material.

## ETHICS STATEMENT

The studies involving human participants were reviewed and approved by Ethics Committee of the Beijing Tiantan Hospital, Capital Medical University, Beijing, China. Written

## REFERENCES

1. Kurman, RJ, Carcangiu, ML, Herrington CS. WHO Classification ofTumours of the Central Nervous System, Revised. 4th ed. Geneva: WHO Press (2016). p. 231–49.

2. Louis DN, Perry A, Reifenberger G, von Deimling A, Figarella-Branger D, Cavenee WK, et al. The 2016 World Health Organization Classification of Tumors ofthe Central Nervous System: a summary. Acta Neuropathol. (2016) 131:803–20. doi: 10.1007/s00401-016-1545-1

informed consent for participation was not required for this study in accordance with the national legislation and the institutional requirements.

## AUTHOR CONTRIBUTIONS

JWe and YH implemented the algorithm and software development, literature searching, and manuscript writing. LL implemented data collecting, ROI segmentation, literature searching, and manuscript writing. DG contributed to data analysis and figures making. QC and JZ identified the radiological characteristics of IHPCs and meningiomas, and estimated and adjusted the accuracy of ROIs. JWa reviewed and confirmed the pathological diagnosis of IHPC and meningiomas according to the 2016 WHO classification of CNS tumors. RL contributed to data collecting and ROI segmentation. DZ and JT conducted the design, quality control, and data interpretation of this study.

## FUNDING

This work was supported by the Ministry of Science and Technology of China under Grant No. 2017YFA0205200, the National Natural Science Foundation of China under Grant Nos. 81227901 and 81527805, Chinese Academy of Sciences under Grant Nos. GJJSTD20170004 and QYZDJ-SSW-JSC005, Beijing Municipal Science & Technology Commission under Grant Nos. Z161100002616022 and Z171100000117023, the Key International Cooperation Projects of the Chinese Academy of Sciences under Grant No. 173211KYSB20160053, and Capital Health Development Research Project under Grant No. PXM2020\_026280\_000007. These funders did not participate in the design, data collection, data analysis, data interpretation, or manuscript drafting of this study.

## ACKNOWLEDGMENTS

We would like to show our deep appreciation for Dr. Jennifer Holdaway for the language polishing. We gratefully acknowledge the financial support from all the foundations listed above.

## SUPPLEMENTARY MATERIAL

The Supplementary Material for this article can be found online at: https://www.frontiersin.org/articles/10.3389/fonc. 2020.00534/full#supplementary-material

3. Ostrom QT, Gittleman H, Fulop J, Liu M, Blanda R, Kromer C, et al. CBTRUS statistical report: primary brain and central nervous system tumors diagnosed in the United States in 2008-2012. Neurooncology. (2015) 17(suppl\_4):41–62. doi: 10.1093/neuonc/nov189

4. Stout AP, Murray MR. Hemangiopericytoma: a vascular tumor featuring zimmermann’s pericytes. Ann Surg. (1942) 116:26. doi: 10.1097/00000658-194207000-00004

5. Soyuer S, Chang EL, Selek U, McCutcheon IE, Maor MH. Intracranial meningeal hemangiopericytoma: the role of radiotherapy - Report of

29 cases and review of the literature. Cancer. (2004) 100:1491–7. doi: 10.1002/cncr.20109

6. Schiariti M, Goetz P, El-Maghraby H, Tailor J, Kitchen N. Hemangiopericytoma: long-term outcome revisited. J Neurosurg. (2011) 114:747–55. doi: 10.3171/2010.6.JNS091660

7. Boniuk M, Messmer EP, Font RL. Hemangiopericytoma of the meninges of the optic nerve. A clinicopathologic report including electron microscopic observations. Ophthalmology. (1985) 92:1780–7. doi: 10.1016/S0161-6420(85)34108-8

8. Chiechi MV, Smirniotopoulos JG, Mena H. Intracranial hemangiopericytomas: MR and CT features. AJNR Am J Neuroradiol. (1996) 17:1365–71.

9. Rutkowski MJ, Jian BJ, Bloch O, Chen C, Sughrue ME, Tihan T, et al. Intracranial hemangiopericytoma: clinical experience and treatment considerations in a modern series of 40 adult patients. Cancer. (2012) 118:1628–36. doi: 10.1002/cncr.26411

10. Sibtain NA, Butt S, Connor SE. Imaging features of central nervous system haemangiopericytomas. Eur Radiol. (2007) 17:1685–693. doi: 10.1007/s00330-006-0471-3

11. Chen Q, Chen XZ, Wang JM, Li SW, Jiang T, Dai JP. Intracranial meningeal hemangiopericytomas in children and adolescents: CT and MR imaging findings. AJNR Am J Neuroradiol. (2012) 33:195–9. doi: 10.3174/ajnr.A2721

12. Lambin P, Leijenaar RTH, Deist TM, Peerlings J, de Jong EEC, van Timmeren J, et al. Radiomics: the bridge between medical imaging and personalized medicine. Nat Rev Clin Oncol. (2017) 14:749–62. doi: 10.1038/nrclinonc.2017.141

13. Lambin P, Rios-Velazquez E, Leijenaar R, Carvalho S, van Stiphout RG, Granton P, et al. Radiomics: extracting more information from medical images using advanced feature analysis. Eur J Cancer. (2012) 48:441–6. doi: 10.1016/j.ejca.2011.11.036

14. Huang YQ, Liang CH, He L, Tian J, Liang CS, Chen X, et al. Development and validation of a radiomics nomogram for preoperative prediction of lymph node metastasis in colorectal cancer. J Clin Oncol. (2016) 34:2157–64. doi: 10.1200/JCO.2015.65.9128

15. Li H, Zhu Y, Burnside ES, Drukker K, Hoadley KA, Fan C, et al. MR imaging radiomics signatures for predicting the risk of breast cancer recurrence as given by research versions of mammaprint, oncotype DX, and PAM50 gene assays. Radiology. (2017) 281:152110. doi: 10.1148/radiol.2016152110

16. Liu Z, Zhang XY, Shi YJ, Wang L, Zhu HT, Tang, et al. Radiomics analysis for evaluation of pathological complete response to neoadjuvant chemoradiotherapy in locally advanced rectal cancer. Clin Cancer Res. (2017) 23:7253–62. doi: 10.1158/1078-0432.CCR-17-1038

17. Sun H, Chen Y, Huang Q, Lui S, Huang X, Shi Y, et al. Psychoradiologic utility of MR imaging for diagnosis of attention deficit hyperactivity disorder: a radiomics analysis. Radiology. (2018) 287:620–30. doi: 10.1148/radiol.2017170226

18. Kang D, Park JE, Kim YH, Kim JH, Oh JY, Kim J, et al. Difusion radiomics as a diagnostic model for atypical manifestation of primary central nervous system lymphoma: development and multicenter external validation. Neuro-Oncology. (2018) 20:1251–61. doi: 10.1093/neuonc/noy021

19. Alén JF, Lobato RD, Gómez PA, Boto GR, Lagares A, Ramos A, et al. Intracranial hemangiopericytoma: study of 12 cases. Acta Neurochirurg. (2001) 143:575–86. doi: 10.1007/s007010170062

20. Guthrie BL, Ebersold MJ, Scheithauer BW, Shaw EG. Meningeal hemangiopericytoma: histopathological features, treatment, and long-term follow-up of 44 cases. Neurosurgery. (1989) 25:514–22. doi: 10.1227/00006123-198910000-00003

21. Liu G, Chen ZY, Ma L, Lou X, Li SJ, Wang YL. Intracranial hemangiopericytoma: MR imaging findings and diagnostic usefulness of minimum ADC values. J Magn Reson Imaging. (2013) 38:1146–51. doi: 10.1002/jmri.24075

22. Mama N, Ben Abdallah A, Hasni I, Kadri K, Arifa N, Ladib M, et al. MR imaging of intracranial hemangiopericytomas. J Neuroradiol. (2014) 41:296– 306. doi: 10.1016/j.neurad.2013.10.007

23. Collignon FP, Cohen-Gadol AA, Piepgras DG. Hemangiopericytoma of the confluence of sinuses and the transverse sinuses. Case report. J Neurosurg. (2003) 99:1085–8. doi: 10.3171/jns.2003.99.6.1085

24. Barba I, Moreno A, Martinez-Pérez I, Tate AR, Cabañas ME, Baquero M, et al. Magnetic resonance spectroscopy of brain hemangiopericytomas: high myoinositol concentrations and discrimination from meningiomas. J Neurosurg. (2001) 94:55–60. doi: 10.3171/jns.2001.94.1.0055

25. Li J, Cheng K, Wang S, Morstatter F, Trevino RP, Tang J, et al. Feature selection: a data perspective. ACM Comput Surv. (2016) 50:94. doi: 10.1145/3136625

26. He W, Xiao X, Li X, Guo Y, Guo L, Liu X, et al. Whole-tumor histogram analysis ofapparent difusion coeficient in diferentiating intracranial solitary fibrous tumor/hemangiopericytoma from angiomatous meningioma. Eur J Radiol. (2019) 112:186–91. doi: 10.1016/j.ejrad.2019.01.023

27. Zhou JL, Liu JL, Zhang J, Zhang M. Thirty-nine cases of intracranial hemangiopericytoma and anaplastic hemangiopericytoma: a retrospective review of MRI features and pathological findings. Eur J Radiol. (2012) 81:3504–10. doi: 10.1016/j.ejrad.2012.04.034

28. Liu L, Yin B, Geng DY, Li Y, Zhang BY, Peng WJ. Comparison of ADC values of intracranial hemangiopericytomas and angiomatous and anaplastic meningiomas. J Neuroradiol. (2014) 41:188–94. doi: 10.1016/j.neurad.2013.07.002

29. Zakhari N, Torres C, Castillo M, Nguyen TB. Uncommon cranial meningioma: key imaging features on conventional and advanced imaging. Clin Neuroradiol. (2017) 27:135–44. doi: 10.1007/s00062-017- 0583-y

30. Kanazawa T, Minami Y, Jinzaki M, Toda M, Yoshida K, Sasaki H. Preoperative prediction of solitary fibrous tumor/hemangiopericytoma and angiomatous meningioma using magnetic resonance imaging texture analysis. World Neurosurg. (2018) 120:e1208–16. doi: 10.1016/j.wneu.2018. 09.044

Conflict of Interest: The authors declare that the research was conducted in the absence of any commercial or financial relationships that could be construed as a potential conflict of interest.

Copyright © 2020 Wei, Li, Han, Gu, Chen, Wang, Li, Zhan, Tian and Zhou. This is an open-access article distributed under the terms of the Creative Commons Attribution License (CC BY). The use, distribution or reproduction in other forums is permitted, provided the original author(s) and the copyright owner(s) are credited and that the original publication in this journal is cited, in accordance with accepted academic practice. No use, distribution or reproduction is permitted which does not comply with these terms.