# Non-Invasive Preoperative Imaging Differential Diagnosis of Intracranial Hemangiopericytoma and Angiomatous Meningioma: A Novel Developed and Validated Multiparametric MRI-Based Clini-Radiomic Model

OPEN ACCESS

Edited by: Hailiang Tang, Fudan University, China

Yanghua Fan<sup>1,2†</sup>, Panpan Liu<sup>1,3†</sup>, Yiping Li <sup>4</sup>, Feng Liu<sup>5</sup>, Yu He<sup>6</sup>, Liang Wang<sup>1\*</sup>, Junting Zhang<sup>1\*</sup> and Zhen Wu<sup>1\*</sup>

Reviewed by: Tingfan Wu, GE Healthcare, China Xiaohua Qian, Shanghai Jiao Tong University, China

\*Correspondence: Zhen Wu wz\_ttyy@163.com Junting Zhang zhangjunting2003@aliyun.com Liang Wang ttyywangliang@163.com <sup>†</sup>These authors have contributed equally to this work

Specialty section: This article was submitted to Neuro-Oncology and Neurosurgical Oncology, a section of the journal Frontiers in Oncology

Received: 10 October 2021   
Accepted: 29 November 2021   
Published: 04 January 2022

## Citation:

Fan Y, Liu P, Li Y, Liu F, He Y, Wang L, Zhang J and Wu Z (2022) Non-Invasive Preoperative Imaging Differential Diagnosis of Intracranial Hemangiopericytoma and Angiomatous Meningioma: A Novel Developed and Validated Multiparametric MRI-Based Clini-Radiomic Model. Front. Oncol. 11:792521. doi: 10.3389/fonc.2021.792521

<sup>1</sup> Department of Neurosurgery, Beijing Tiantan Hospital, Capital Medical University, Beijing, China, <sup>2</sup> Department of Neurosurgery, Beijing Neurosurgical Institute, Beijing, China, <sup>3</sup> Department of Neurosurgery, Weihai Municipal Hospital, Cheeloo College of Medicine, Shandong University, Weihai, China, <sup>4</sup> Department of Gastroenterology, Weihai Municipa Hospital, Cheeloo College of Medicine, Shandong University, Weihai, China, <sup>5</sup> Department of Neurosurgery, Jiangxi Provincial Children’s Hospital, The Affiliated Children’s Hospital of Nanchang University, Nanchang, China, <sup>6</sup> Department of Craniomaxillofacial Surgery, Plastic Surgery Hospital, Chinese Academy of Medical Sciences & Peking Union Medical College, Beijing, China

Background: Accurate preoperative differentiation of intracranial hemangiopericytoma and angiomatous meningioma can greatly assist operation plan making and prognosis prediction. In this study, a clini-radiomic model combining radiomic and clinical features was used to distinguish intracranial hemangiopericytoma and hemangioma meningioma preoperatively.

Methods: A total of 147 patients with intracranial hemangiopericytoma and 73 patients with angiomatous meningioma from the Tiantan Hospital were retrospectively reviewed and randomly assigned to training and validation sets. Radiomic features were extracted from MR images, the elastic net and recursive feature elimination algorithms were applied to select radiomic features for constructing a fusion radiomic model. Subsequently, multivariable logistic regression analysis was used to construct a clinical model, then a clini-radiomic model incorporating the fusion radiomic model and clinical features was constructed for individual predictions. The calibration, discriminating capacity, and clinical usefulness were also evaluated.

Results: Six significant radiomic features were selected to construct a fusion radiomic model that achieved an area under the curve (AUC) value of 0.900 and 0.900 in the training and validation sets, respectively. A clini-radiomic model that incorporated the radiomic model and clinical features was constructed and showed good discrimination and calibration, with an AUC of 0.920 in the training set and 0.910 in the validation set. The

analysis of the decision curve showed that the fusion radiomic model and clini-radiomic model were clinically useful.

Conclusions: Our clini-radiomic model showed great performance and high sensitivity in the differential diagnosis of intracranial hemangiopericytoma and angiomatous meningioma, and could contribute to non-invasive development of individualized diagnosis and treatment for these patients.

Keywords: intracranial hemangiopericytoma, angiomatous meningioma, radiomics, algorithm, diagnosis

## INTRODUCTION

Intracranial hemangiopericytoma is a rare mesenchymal tumor with strong aggressiveness and high degree of vascularization (1). Many features of intracranial hemangiopericytoma are similar to meningioma; intracranial hemangiopericytoma and meningioma both originate from the meninges and have similar imaging features. In particular, angiomatous meningioma with invasive image but benign behavior is difficult to distinguish from intracranial hemangiopericytoma before operation. However, angiomatous meningioma and intracranial hemangiopericytoma have different histological characteristics and biological behaviors (2). Angiomatous meningioma is a rare benign variant tumor classified as WHO grade 1 meningioma. Compared with angiomatous meningiomas, intracranial hemangiopericytoma is classified as a malignant tumor (WHO grades II–III) with the tendency of recurrence and metastasis (3). Intracranial hemangiopericytoma is more aggressive, highly vascularized and prone to intraoperative hemorrhage, has a higher postoperative recurrence rate and a worse prognosis (1).

More preoperative preparation is needed to ensure the maximum surgical resection and safety for intracranial hemangiopericytoma, such as more detailed surgical strategy, preoperative tumor feeding artery embolization, the use of intraoperative navigation equipment, and more adequate spare blood (4, 5). Therefore, their preoperative preparation and treatment principles are largely different thus the preoperative differential diagnosis is crucial. The high overlap of the radiological characteristics of intracranial hemangiopericytoma and angiomatous meningioma poses a great challenge to the preoperative imaging identification (2). Although intracranial hemangiopericytoma is usually male and the age of onset is relatively early, it is difficult to diagnose based on this (6). Previous studies have shown that radiomic features may help distinguish intracranial hemangiopericytoma from meningioma (7), but more attention should be paid to the identification of angiomatous meningioma and intracranial hemangiopericytoma, which are more likely to be confused in the clinic.

Radiomics emerges as a potent approach for the non-invasive high-throughput mining of tumor characteristics (8, 9). Neurooncologic radiomic studies can potentially mine the hidden data that cannot be obtained through single-parameter and conventional imaging approach; meanwhile, they can also enhance the accuracy and effectiveness in the differential diagnosis for intracranial tumor (10–12). Due to a relatively low incidence, previous studies (13) on the identification of angiomatous meningioma and intracranial hemangiopericytoma have many shortcomings such as the small number of patients included and no verification set. Consequently, based on a relatively large number of patients, the purpose of this study is to establish a clini-radiomic combined model that combines radiomic and clinical features to distinguish intracranial hemangiopericytoma and angiomatous meningioma before surgery, and to assist in preoperative planning for the management and treatment of the two types of tumors.

## MATERIALS AND METHODS

## Patients

A total of 220 patients (Angiomatous meningioma: n = 73; Hemangiopericytoma: n = 147) were included from the Beijing Tiantan Hospital, Capital Medical University. The inclusion criteria of enrolled patients in this study were as follows: 1) intracranial hemangiopericytoma or atypical meningioma patients who underwent initial tumor resection surgery from 2010 to 2019 at the Beijing Tiantan Hospital; 2) available postoperative pathological diagnosis results information; 3) patient underwent preoperative head T2-weighted imaging (T2WI) and contrast-enhanced T1-weighted imaging (CE-T1WI) MRI examination; and 4) complete clinical information at initial diagnosis. All included patients were randomized to the training set (used for model building, n = 147) and validation set (used for model validation, n = 73) at a ratio of 2:1.

## Clinical Characteristics

Seven preoperative clinical characteristics from all included patients were collected: age, gender, location 1 (supratentorial or infratentorial), location 2 (skull base or non-skull base), location 3 (paravenous sinus or non-paravenous sinus), dural tail (negative or positive), and peritumoral serious edema (negative or positive). Moreover, the patient’s postoperative pathological results determine whether it is angiomatous meningioma or hemangiopericytoma that needs to be collected. According to the WHO pathology guidelines (3), angiomatous meningioma is defined as meningioma with >50% vascular components (14).

## Regions of Interest (ROI) Delineating and Radiomic Feature Extraction

The flowchart and scheme of this study are similarly described in detail in our previous researches (15, 16). All patients underwent preoperative brain T2WI and CE-T1WI MR imaging. CE-T1WI was carried out the T1WI sequence parameters after rapid injection of a gadolinium-DTPA contrast agent. A neuroradiologist with 8 years of experience used ITK-SNAP software to map the three-dimensional ROIs of the tumor on T2WI and CE-T1WI MR imaging. Then, another neurosurgeon with 13 years of experience reviewed, modified, and confirmed the above segmentation results. Any disagreements between the two neuroradiologists are resolved through mutual consultation.

Then, the PyRadiomics algorithm (Version 2.1.2; https:// github.com/Radiomics/pyradiomics) was used to extract quantitative four types of 1,562 radiomic features from the above segmented ROI, all features are standardized to a value of 0 to 1 (12, 17). The four types of features were described as follows (15, 18): 1) shape and size features (n = 14) were independent of the gray-scale intensity distribution of the tumor; 2) the first-order statistics (n = 180) described the distribution of voxel intensity in the image through basic metrics; 3) Texture features (n = 680) are calculated from the gray-level co-occurrence matrix (GLCM) and gray-level runlength matrix (GLRLM), respectively, to describe the pattern or the spatial distribution of voxel intensity; and 4) Wavelet features (n = 688) transform effectively decouples textural information by decomposing the original image at low and high frequencies in a manner similar to Fourier analysis.

## Radiomic Features Selection and Fusion Radiomic Model Construction

After radiomic feature extraction, a selection process is adopted to reduce overfitting (19). First, the Mann–Whitney U test was used to determine the significantly different radiomic features of patients with intracranial hemangiopericytoma and atypical meningioma. Then, the elastic net algorithm (20), a method that combines the minimum absolute shrinkage and selection operator (LASSO) and ridge regression, was used to select the most informative features. LASSO is a commonly used highdimensional data analysis method, which can improve the prediction accuracy and interpretation ability (21). Finally, recursive feature elimination (RFE) is used to determine the final radiomic features through a five-time cross-validation algorithm.

Through the support vector machine (SVM) method of training set, a T1 radiomic model, a T2 radiomic model, and a fusion radiomic model were constructed from the meaningful features selected from the separate CE-T1WI radiomic feature, separate T2WI radiomic features, and mixed CE-T1WI and T2WI radiomic features, respectively.

## Construction and Validation of Clinical and Clini-Radiomic Model

Multivariable logistic regression analysis was applied to construct a clinical model based on all included clinical features. Then, to establish a more accurate and comprehensive model for discriminating the hemangiopericytoma and angiomatous meningioma, a clini-radiomic model was constructed by combining the above clinical model with the fusion radiomic model. The structure and parameters of the clini-radiomic model was presented as a nomogram.

## Calibration Curve Analysis and Decision Curve Analysis

Calibration curves and the Hosmer–Lemeshow test were used to assess the similarity between the observed pathological results and predicted diagnosis results of fusion radiomic model and clini-radiomic model (22). Decision curve analysis (DCA) was performed to evaluate the clinical application of the fusion radiomic model and clini-radiomic model by quantifying the net benefits at different threshold probabilities (23).

## Statistical Analysis

A two-sided P-value of <0.05 was deemed to be statistically significant. Categorical variables were presented as the number (percentage). Continuous variables consistent with a normal distribution were presented as mean ± standard deviation, otherwise the median and quartile are used. Chi-Square test was used to compare the differences in categorical variables. The independent sample t-test was used to compare the differences in continuous variables that conform to the normal distribution, otherwise the nonparametric test was used to compare the differences in continuous variables with nonnormal distribution.

The statistical software R (version 3.4.1, R Foundation for Statistical Computing, Vienna, Austria) was used to perform the statistical analysis. The violin plot algorithm was used to show the differences in the signature distribution of fusion radiomic model between intracranial hemangiopericytoma and atypical meningiomas in the training set and validation set. The receiver operating characteristic (ROC) curve was used to show the predicted value of the above constructed models (24). The calibration plot was analyzed with the ‘hdnom’ packages. The decision curve analysis is performed by the “dca.R: function written by us in the software R. The DeLong’s test was used to compare the prediction performance differences of the constructed models.

## RESULTS

## Clinical Characteristics

According to the inclusion and exclusion criteria, 220 patients with intracranial hemangiopericytoma or angiomatous meningioma were identified and included in this study. The mean age at diagnosis was 49.0 (37.0–55.0) years, with a female-to-male ratio of 1.157:1 (118/102). Of the 220 patients, 80 (36.4%) patients had peritumoral edema, and 29 (13.2%) patients had dural tail in CET1 images. A total of 147 (66.8%) patients were pathologically diagnosed as intracranial hemangiopericytoma and 73 (33.2%) patients were diagnosed as angiomatous meningioma. All included clinical characteristics are summarized in Table 1.

All patients were randomly divided into a training set (n = 147) and a validation set (n = 73). There was no significant interclass difference in terms of age $( \mathrm { P } = 0 . 9 0 0 )$ , gender (P = 0.965), locations 1, 2, and 3 (P = 0.140, 0.656, and 0.233), dural tail $( \mathrm { P } = 0 . 1 5 3 )$ , peritumoral edema (P = 0.465), and diagnosis $( \mathrm { P } ~ = ~ 0 . 9 4 6 )$ between the training set and the validation set (Table 1). The results justify the use of the two datasets for training and testing.

## Univariate Analysis of Clinical Characteristics and Postoperative Pathological Diagnosis

As shown in Table 2, age, location 1, location 2, location 3, dural tail, and peritumoral edema showed significant relationships with postoperative pathological diagnosis (all P <0.05). The results demonstrated that elder patients who had infratentorial, non-skull base, paravenous sinus, dural tail or peritumoral serious edema tumor were more likely to have angiomatous meningioma. Conversely, we found no significant differences in gender (P = 0.965) between the intracranial hemangiopericytoma and angiomatous meningioma patients.

As shown in Table 3, univariate analysis was used to determine the independent clinical risk features for postoperative pathological diagnosis in the training and the validation sets, respectively. Similar to the previous results, in the training set, we found a significant association between pathological diagnosis and age (P = 0.007), location 1 (P = 0.001), location $2 \ ( \mathrm { P } = 0 . 0 3 0 )$ , location $\mathrm { ~ \normalfont ~ 3 ~ } ( \mathrm { P } = 0 . 0 1 0 )$ , dural tail $( \mathrm { P } ~ = ~ 0 . 0 0 9 )$ , and peritumoral edema (P <0.0001). In the validation set, age (P = 0.003), location 1 (P = 0.467), dural tail (P <0.0001), and peritumoral edema (P = 0.001) tended to be associated with pathological diagnosis.

## Radiomic Feature Selection and Radiomic Model Construction

Based on the extracted 1,562 CE-T1WI radiomic features, 262 radiomic features were selected by Mann–Whitney U test. Then, we use ‘elastic net’ algorithm to determine 21 informative features. Through the screening by RFE algorithm with 5-fold cross validation, 2 CE-T1WI radiomic features were selected as the final features for subsequent use. The selected two CE-T1WI radiomic features were entered into an SVM to build a T1 radiomic model, which showed discrimination in predicting the postoperative pathological diagnosis with AUC values of 0.840 (95% confidence interval [CI], 0.814–0.863) and 0.750 (95% CI, 0.718–0.788) in the training and validation sets, respectively (Figure 1A). Similar to the previous, 9 T2WI radiomic features were selected and then entered into an SVM to build a T2 radiomic model, with AUC value of 0.850 (95% CI, 0.829–0.879) in the training set and 0.850 (95% CI, 0.828-0.873) in the validation set (Figure 1B). The DeLong’s test showed that there was no significant difference between the T1 and T2 radiomic models (P = 0.275).

Finally, among the 3,124 mixed CE-T1WI and T2WI radiomic features, 399 radiomic features were selected by Mann–Whitney U test. ‘Elastic net’ algorithm was used to determine 37 informative features. Finally, through the screening by RFE algorithm with 5-fold cross validation, 6 radiomic features (2 first order feature and 4 texture features) that gave the best performance were selected as the final features for subsequent use. Only 1 feature was selected from the CE-T1WI images, and

TABLE 1 | Patients’ characteristics of training and validation sets.
<table><tr><td>Characteristics</td><td>All sets (n = 220)</td><td>Training set (n = 147)</td><td>Validation set (n = 73)</td><td>P-value</td></tr><tr><td>Age (year)</td><td>49.0 (37.0–55.0)</td><td>49.0 (35.0–56.0)</td><td>49.0 (40.0–54.0)</td><td>0.900</td></tr><tr><td>Gender</td><td></td><td></td><td></td><td></td></tr><tr><td>Female</td><td>118 (53.6%)</td><td>79 (53.7%)</td><td>39 (51.5%)</td><td>0.965</td></tr><tr><td>Male</td><td>102 (46.4%)</td><td>68 (46.3%)</td><td>34 (48.5%)</td><td></td></tr><tr><td>Location 1</td><td></td><td></td><td></td><td></td></tr><tr><td>Supratentorial</td><td>181 (82.3%)</td><td>117 (79.6%)</td><td>64 (87.7%)</td><td>0.140</td></tr><tr><td>Infratentorial</td><td>39 (17.7%)</td><td>30 (20.4%)</td><td>9 (12.3%)</td><td></td></tr><tr><td>Location 2</td><td></td><td></td><td></td><td></td></tr><tr><td>Non skull base</td><td>152 (69.1%)</td><td>103 (70.1%)</td><td>49 (67.1%)</td><td>0.656</td></tr><tr><td>Skull base</td><td>68 (30.9%)</td><td>44 (29.9%)</td><td>24 (32.9%)</td><td></td></tr><tr><td>Location 3</td><td></td><td></td><td></td><td></td></tr><tr><td>Non paravenous sinus</td><td>111 (50.5%)</td><td>70 (47.6%)</td><td>41 (56.2%)</td><td>0.233</td></tr><tr><td>Paravenous sinus</td><td>109 (49.5%)</td><td>77 (52.4%)</td><td>32 (43.8%)</td><td></td></tr><tr><td>Dural tail</td><td></td><td></td><td></td><td></td></tr><tr><td>Negative</td><td>191 (86.8%)</td><td>131 (89.1%)</td><td>60 (82.2%)</td><td>0.153</td></tr><tr><td>Positive</td><td>29 (13.2%)</td><td>16 (10.9%)</td><td>13 (17.8%)</td><td></td></tr><tr><td>Peritumoral edema</td><td></td><td></td><td></td><td></td></tr><tr><td>Negative</td><td>140 (63.6%)</td><td>96 (65.3%)</td><td>44 (60.3%)</td><td>0.465</td></tr><tr><td>Positive</td><td>80 (36.4%)</td><td>51 (34.7%)</td><td>29 (39.7%)</td><td></td></tr><tr><td>Diagnosis</td><td></td><td></td><td></td><td>0.946</td></tr><tr><td>Angiomatous meningioma</td><td>73 (33.2%)</td><td>49 (33.3%)</td><td>24 (32.9%)</td><td></td></tr><tr><td>Hemangiopericytoma</td><td>147 (66.8%)</td><td>98 (66.7%)</td><td>49 (67.1%)</td><td></td></tr></table>

TABLE 2 | Clinical characteristics of patients with intracranial hemangiopericytoma and angiomatous meningioma.
<table><tr><td>Characteristics</td><td>All patients (n = 220)</td><td>Angiomatous meningioma (n = 73)</td><td>Hemangiopericytoma (n = 147)</td><td>P-value</td></tr><tr><td>Age (year)</td><td>49.0 (37.0–55.0)</td><td>53.0 (44.5–59.0)</td><td>46.0 (35.0–53.0)</td><td>0.000</td></tr><tr><td>Gender</td><td></td><td></td><td></td><td></td></tr><tr><td>Female</td><td>118 (53.6%)</td><td>39 (53.4%)</td><td>79 (53.7%)</td><td>0.965</td></tr><tr><td>Male</td><td>102 (46.4%)</td><td>34 (46.6%)</td><td>68 (46.3%)</td><td></td></tr><tr><td>Location 1</td><td></td><td></td><td></td><td></td></tr><tr><td>Supratentorial</td><td>181 (82.3%)</td><td>69 (94.5%)</td><td>112 (76.2%)</td><td>0.001</td></tr><tr><td>Infratentorial</td><td>39 (17.7%)</td><td>4 (5.5%)</td><td>35 (23.8%)</td><td></td></tr><tr><td>Location 2</td><td></td><td></td><td></td><td></td></tr><tr><td>Non skull base</td><td>152 (69.1%)</td><td>57 (78.1%)</td><td>95 (64.6%)</td><td>0.042</td></tr><tr><td>Skull base</td><td>68 (30.9%)</td><td>16 (21.9%)</td><td>52 (35.4%)</td><td></td></tr><tr><td>Location 3</td><td></td><td></td><td></td><td></td></tr><tr><td>Non paravenous sinus</td><td>111 (50.5%)</td><td>29 (39.7%)</td><td>82 (55.8%)</td><td>0.025</td></tr><tr><td>Paravenous sinus</td><td>109 (49.5%)</td><td>44 (60.3%)</td><td>65 (44.2%)</td><td></td></tr><tr><td>Dural tail</td><td></td><td></td><td></td><td></td></tr><tr><td>Negative</td><td>191 (86.8%)</td><td>51 (69.9%)</td><td>140 (95.2%)</td><td>0.000</td></tr><tr><td>Positive</td><td>29 (13.2%)</td><td>22 (30.1%)</td><td>7 (4.8%)</td><td></td></tr><tr><td>Peritumoral edema</td><td></td><td></td><td></td><td></td></tr><tr><td>Negative</td><td>140 (63.6%)</td><td>27 (37.0%)</td><td>113 (76.9%)</td><td>0.000</td></tr><tr><td>Positive</td><td>80 (36.4%)</td><td>46 (63.0%)</td><td>34 (46.3%)</td><td></td></tr></table>

5 features from the T2WI images. All 6 selected radiomic features had significant differences between patients with intracranial hemangiopericytoma and angiomatous meningioma (All P <0.0001, Table 4 and Figure 2). All 6 selected features were used to build a fusion radiomic model. The violin plot showed significant differences in the signature distribution of fusion radiomic model between intracranial hemangiopericytoma and angiomatous meningioma in both training and validation sets (all P <0.01; Figure 3). The fusion radiomic model showed favorable discrimination in predicting the postoperative pathological diagnosis with AUC values of 0.900 (95% CI, 0.879–0.916) and 0.900 (95% CI, 0.879–0.919) in the training and validation sets, respectively (Figure 1C). The results ofDeLong’s test showed that the fusion radiomic model performed significantly better than the T1 radiomic model (P = 0.013), but there was no significant difference between the fusion radiomic model and T2 radiomic model (P = 0.189).

Moreover, the calibration curve analysis and Hosmer– Lemeshow test for fusion radiomic model demonstrated good agreement between observations and predictions in the training set (P = 0.211; Figure 4A) and the validation set (P = 0.407; Figure 4B). The DCA of the fusion radiomic model is presented in Figures 4C D. The fusion radiomic model clearly provided a net benefit over the two schemes, with a threshold probability of >5 and >20% for the training and validation sets, respectively, suggesting the clinical usefulness of the fusion radiomic model.

TABLE 3 | Univariate analysis of clinical characteristics of intracranial hemangiopericytoma and angiomatous meningioma patients in the training set and validation set.
<table><tr><td>Characteristics</td><td colspan="2">Training set (n = 147)</td><td>P- value</td><td colspan="2">Validation set (n = 73)</td><td>P- value</td></tr><tr><td></td><td>Angiomatous meningioma (n = 49)</td><td>Hemangiopericytoma (n = 98)</td><td></td><td>Angiomatous meningioma (n = 24)</td><td>Hemangiopericytoma (n = 49)</td><td></td></tr><tr><td>Age (year)</td><td>54.0 (43.0–58.5)</td><td>46.5 (32.75–54.25)</td><td>0.007</td><td>51.0 (47.5–60.75)</td><td>46.0(37.0-51.0)</td><td>0.003</td></tr><tr><td>Gender</td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>Female</td><td>25 (51.0%)</td><td>54 (55.1%)</td><td>0.640</td><td>14 (58.3%)</td><td>25 (51.0%)</td><td>0.556</td></tr><tr><td>Male</td><td>24 (49.0%)</td><td>44 (44.9%)</td><td></td><td>10 (41.7%)</td><td>24 (49.0%)</td><td></td></tr><tr><td>Location 1</td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>Supratentorial</td><td>47 (95.9%)</td><td>70 (71.4%)</td><td>0.001</td><td>22 (91.7%)</td><td>42 (85.7%)</td><td>0.467</td></tr><tr><td>Infratentorial</td><td>2 (4.1%)</td><td>28 (28.6%)</td><td></td><td>2 (8.3%)</td><td>7 (14.3%)</td><td></td></tr><tr><td>Location 2</td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>Non skull base</td><td>40 (81.6%)</td><td>63 (64.3%)</td><td>0.030</td><td>17 (70.8%)</td><td>32 (65.3%)</td><td>0.637</td></tr><tr><td>Skull base</td><td>9 (18.4%)</td><td>35 (35.7%)</td><td></td><td>7 (29.2%)</td><td>17 (34.7%)</td><td></td></tr><tr><td>Location 3</td><td></td><td></td><td>0.010</td><td>13 (54.2%)</td><td></td><td>0.810</td></tr><tr><td>Non paravenous sinus</td><td>16 (32.7%)</td><td>54 (55.1%)</td><td></td><td></td><td>28 (57.1%)</td><td></td></tr><tr><td>Paravenous sinus</td><td>33 (67.3%)</td><td>44 (44.9%)</td><td></td><td>11 (45.8%)</td><td>21 (42.9%)</td><td></td></tr><tr><td>Dural tail</td><td>39 (79.6%)</td><td></td><td>0.009</td><td>12 (50.0%)</td><td>48 (98.0%)</td><td>0.000</td></tr><tr><td>Negative</td><td>10 (20.4%)</td><td>92 (93.9%)</td><td></td><td>12 (50.0%)</td><td></td><td></td></tr><tr><td>Positive</td><td></td><td>6 (6.1%)</td><td></td><td></td><td>1 (2.0%)</td><td></td></tr><tr><td>Peritumoral edema</td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>Negative</td><td>19 (38.8%)</td><td>77 (78.6%)</td><td>0.000</td><td>8 (33.3%)</td><td>36 (73.5%)</td><td>0.001</td></tr><tr><td>Positive</td><td>30 (61.2%)</td><td>21 (21.4%)</td><td></td><td>16 (66.7%)</td><td>13 (26.5%)</td><td></td></tr></table>

![](images/ee6cded2c259522ac027d16c3e87a8a15456e0fe0392d37f8ff1f581da3401fb.jpg)

![](images/8065d48a9252441be02072abcd74b7a8346efa0996ab2ffaaaeefbc4b0262171.jpg)

![](images/7e9cea18571bc1022cdf1cf7e576f5faa8e96c313c45c7ca084c22a98c810ac2.jpg)

D  
![](images/80eb35058754aae110d03e6b8bedaed5b70d6d3fdef239a8ee01e7d6b53aa4de.jpg)

E  
![](images/218b62aaa2ac119235f88624a1da5d4628d2fc3aff9490dc4588e485607ceae0.jpg)  
FIGURE 1 | The performance of ROC curves for the predictive models the training and validation sets. (A) T1 radiomic model; (B) T2 radiomic model; (C) fusion radiomic model; (D) Clinical model; and (E) Clini-radiomic combined model.

## Performance of Clinical and Clini-Radiomic Combined Model

models in the validation set. As shown in Figure 1D, the AUCs were 0.820 (95% CI, 0.790–0.847) and 0.790 (95% CI, 0.753– 0.818) in the training and validation sets, respectively.

The seven available clinical features in the training set were used to build a clinical model based on multivariable logistic regression analysis. We then verified the performance of these

In addition, the above clinical model and signature of fusion radiomic model were determined to establish the clini-radiomic combined model, yielded an AUC of 0.920 (95% CI, 0.902– 0.942) in the training set and 0.910 (95% CI, 0.894–0.935) in the validation set (Fi 1E). The clini-radiomic combined model’s predictive accuracy of tumor diagnosis was 0.884 (0.865–0.905) in the training set and 0.863 (0.842–0.883) in the validation set. The detailed predictive indicators of the aforementioned models are shown in Table 5. Bar plots showed the accuracy of cliniradiomic model in the diagnosis ofintracranial hemangiopericytoma or angiomatous meningioma (Figure 5). As shown in Figure 6, the clini-radiomic combined model is presented as a nomogram. The DeLong’s test showed that the clini-radiomic combined model and fusion radiomic model performed significantly better than the clinical model (P <0.01), but there was no significant difference between the clini-radiomic combined model and fusion radiomic model (P = 0.510).

![](images/11c96fc7b915730d7de7dd0abbbf67c330f8b14fb6bfc96296aa97230e3a8dfd.jpg)

![](images/c2e813f315047bf1034eee5c5649ce4a0ccc114c5e51dd34697b27ce72c256ca.jpg)

![](images/20d3158999efbcb5093d448966d424205d0cd74b37bba7f62e7c6704873b4cee.jpg)

![](images/2adce262bd8dfaff6606ed1db3f9fee54db693783c64c9b591c02451b3a6fb76.jpg)

![](images/0879b2a2a928025c0fd6b77ed13da888207c2c1f3563727ca6c4e024386ee348.jpg)

![](images/422597f71d4f0c8c640fcd7b81f55ce63753e5c9362bef60876d9a9d8e1a8cb1.jpg)  
FIGURE 2 | The six selected radiomic features had significant differences between patients with intracranial hemangiopericytoma and angiomatous meningiomas. (A) lbp-3D-k\_glrlmShortRunHighGrayLevelEmphasis; (B) exponential\_glcm MaximumProbability; (C) exponential\_glrlm\_RunVariance; (D) lbp-3D-k firstorder\_10Percentile; (E) lbp-3D-k firstorder\_90Percentile; and (F) gradient\_gldm\_Large DependenceHighGrayLevelEmphasis.

TABLE 4 | Detail information of six selected key radiomic features.
<table><tr><td>Sequence</td><td>Feature name</td><td>Feature type</td><td>Angiomatous meningioma (n = 73)</td><td>Hemangiopericytoma (n = 147)</td><td>P-value</td></tr><tr><td>T2WI</td><td> $\mathsf { | b p { - } 3 D { \mathrm { - } } k \_ g l r i m }$  ShortRunHighGrayLevelEmphasis</td><td>Texture</td><td> $0 . 5 7 9 1 \pm 0 . 0 1 6 3$ </td><td> $0 . 7 4 0 0 \pm 0 . 0 0 9 3$ </td><td>0.0001</td></tr><tr><td></td><td>exponential_glcm MaximumProbability</td><td>Texture</td><td> $0 . 1 6 7 0 \pm 0 . 0 2 2 4$ </td><td> $0 . 4 6 7 3 \pm 0 . 0 2 4 0$ </td><td>0.0001</td></tr><tr><td rowspan="3"></td><td>exponential_glrlm_RunVariance</td><td>Texture</td><td> $0 . 0 5 4 6 \pm 0 . 0 1 4 4$ </td><td> $0 . 1 7 8 4 \pm 0 . 0 1 4 8$ </td><td>0.0001</td></tr><tr><td>Ibp-3D-k firstorder_10Percentile</td><td>Firstorder</td><td> $0 . 2 9 5 3 \pm 0 . 0 0 9 2$ </td><td> $0 . 4 0 0 0 \pm 0 . 0 0 7 2$ </td><td>0.0001</td></tr><tr><td>Ibp-3D-k firstorder_90Percentile</td><td>Firstorder</td><td> $0 . 3 8 0 2 \pm 0 . 0 1 5 7$ </td><td> $0 . 5 7 5 4 \pm 0 . 0 1 4 1$ </td><td>0.0001</td></tr><tr><td>CET1</td><td>gradient_gldm_Large DependenceHighGrayl evelEmphasis</td><td>Texture</td><td> $0 . 4 0 5 3 \pm 0 . 0 2 0 7$ </td><td> $0 . 2 4 6 4 \pm 0 . 0 0 8 8$ </td><td>0.0001</td></tr></table>

T2WI, T2-weighted imaging; CE-T1WI, contrast-enhanced T1-weighted imaging

The calibration curve analysis, Hosmer–Lemeshow test, and DCA for clini-radiomic combined model are shown in Figure 7. The results showed demonstrated good agreement between observations and predictions in both the training $( \mathrm { P } \ : = \ : 0 . 2 4 0 ;$ Figure 7A) and validation sets (P = 0.457; Figure 7B) for cliniradiomic combined model. The clini-radiomic combined model performed a higher net benefit than both schemes, with a threshold probability of >0% for training set (Figure 7C) and >0% for validation set (Figure 7D). The results indicating that the clini-radiomic combined model were clinically useful. The decision curve attained better performance for the constructed clini-radiomic model with regard to clinical application.

![](images/9c20b68ee24e41a44bc03a2565968706596b35dc81e0bd7fa0b8298b4ac1b4b4.jpg)  
FIGURE 3 | A violin plot showing the signature distribution of the fusion radiomic model between intracranial hemangiopericytoma and angiomatous meningioma patients.

## DISCUSSION

In this study, we conducted a retrospective analysis of highquality data from a 10-year cohort of patients with histopathologically confirmed intracranial hemangiopericytoma and angiomatous meningioma, and we used the T2WI and CE-T1WI MRI based radiomic approach to effectively identify intracranial hemangiopericytoma and angiomatous meningioma before operation.

Hemangiopericytoma that originates from the central nervous system is very rare (25). Intracranial hemangiopericytoma was originally classified as hemangioblastic meningioma, and it was later confirmed to be derived from the epithelial cells of meningeal mesenchymal capillaries, rather than meningeal epithelial cells (1). Intracranial hemangiopericytoma is usually isolated and mainly connected to the dura mater, which is attached to the falx or sagittal sinus of the brain, or occurs in the epidural area (26). Intracranial hemangiopericytoma is classified as a malignant tumor (WHO grades II–III) with the tendency of recurrence and metastasis (3). Intracranial hemangiopericytoma exhibits more aggressive behaviors like bone erosions or necrosis, low ADC values and heterogeneous enhancement (27, 28), however, these visual based features are not always effective and reliable. Angiomatous meningioma is a rare WHO grade I meningioma type with a total incidence rate of 2.1–2.59% of all meningiomas (29). The blood supply of angiomatous meningioma is very rich (30), and according to Hasselblatt et al., meningiomas with >50% vascular components can be diagnosed as angiomatous meningioma (14).

In the preoperative radiological examination, compared with other meningiomas, angiomatous meningioma showed more obvious enhancement and vascular signs, and fewer meningeal tail signs, which made it difficult to distinguish angiomatous meningioma from hemangiopericytoma on conventional imaging (30). The imaging characteristics of intracranial hemangiopericytoma and angiomatous meningiomas are similar, but their treatment and prognosis are very different.

![](images/0f64374e344cbf347c5190e333b95f1e3b6234749de04794a8868bf254386030.jpg)

B  
![](images/0f0ee28daa28b83db5995dc8e15066def833bd5da9836723f13a092ef7ec6ad3.jpg)

C  
![](images/323e61edcfd5fb7144ad17aaf3272aaf8cd8830fdf06704630c3d4ebec2dff95.jpg)

D  
![](images/4374fdcd511866590af1feb7213678bdef59ceeb22bf07165dfc86b9f4affc22.jpg)  
FIGURE 4 | Calibration curve analysis and decision Curve Analysis for the fusion radiomic model. (A, B). Calibration curves of the fusion radiomic model in the training set (A) and validation set (B). Calibration curves depict the calibration of model in terms of the agreement between the actual observations and predictions of tumor diagnosis. The Y axis represents the actual rate. The X axis represents the predicted probability. The diagonal purple line represents perfect prediction by an ideal model. The blue (A) and green (B) lines represent the performance of the model, of which a closer fit to the diagonal purple line represents a better prediction. (C, D). Decision curve analysis for the fusion radiomic model in the training set (C) and validation set (D). The Y axis measures the net benefit. The blue (C) and green (D) line represents the fusion radiomic model. The purple line represents the assumption that all patients were diagnosed as intracranial hemangiopericytoma The black line represents the assumption that all patients diagnosed as angiomatous meningioma.

TABLE 5 | Details diagnostic ability of all constructed models.
<table><tr><td rowspan=1 colspan=10>Model                  Performance        AUC            ACC            SE             SP             PPV            NPV</td></tr><tr><td rowspan=1 colspan=10>T1 radiomic model        Training set          0.840           0.775           0.763           0.796           0.866           0.662</td></tr><tr><td rowspan=3 colspan=3>Validation set</td><td rowspan=1 colspan=2>(0.814–0.863)     (0.750–0.802)</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>(0.731–0.797)</td><td rowspan=1 colspan=1>(0.757-0.837)</td><td rowspan=1 colspan=2>(0.839–0.894)    (0.617–0.707)</td></tr><tr><td rowspan=1 colspan=1>0.750</td><td rowspan=1 colspan=1>0.699</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>0.685</td><td rowspan=1 colspan=1>0.737</td><td rowspan=1 colspan=1>0.881</td><td rowspan=1 colspan=1>0.452</td></tr><tr><td rowspan=1 colspan=1>(0.718–0.788)</td><td rowspan=1 colspan=2>(0.670–0.728)</td><td rowspan=1 colspan=1>(0.651–0.719)</td><td rowspan=1 colspan=1>(0.682–0.792)</td><td rowspan=1 colspan=1>(0.855–0.907)</td><td rowspan=1 colspan=1>(0.403–0.499)</td></tr><tr><td rowspan=8 colspan=3>T2 radiomic model        Training setValidation setClinical model            Training set</td><td rowspan=1 colspan=1>0.850</td><td rowspan=1 colspan=2>0.701</td><td rowspan=1 colspan=1>0.958</td><td rowspan=1 colspan=1>0.216</td><td rowspan=1 colspan=1>0.697</td><td rowspan=1 colspan=1>0.733</td></tr><tr><td rowspan=1 colspan=3>(0.829–0.879)    (0.673–0.729)</td><td rowspan=1 colspan=1>(0.943–0.974)</td><td rowspan=1 colspan=1>(0.173–0.259)</td><td rowspan=1 colspan=2>(0.667–0.727)    (0.645–0.820)</td></tr><tr><td rowspan=1 colspan=1>0.850</td><td rowspan=1 colspan=2>0.726</td><td rowspan=1 colspan=1>0.980</td><td rowspan=1 colspan=1>0.136</td><td rowspan=1 colspan=1>0.725</td><td rowspan=1 colspan=1>0.750</td></tr><tr><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>(0.828–0.873)</td><td rowspan=1 colspan=2>(0.699–0.754)</td><td rowspan=1 colspan=1>(0.970-0.991)</td><td rowspan=1 colspan=1>(0.098–0.175)</td><td rowspan=1 colspan=1>(0.697–0.753)</td><td rowspan=1 colspan=1>(0.636–0.865)</td></tr><tr><td rowspan=1 colspan=1>Training set</td><td rowspan=1 colspan=1>0.820</td><td rowspan=1 colspan=2>0.762</td><td rowspan=1 colspan=1>0.857</td><td rowspan=1 colspan=1>0.571</td><td rowspan=1 colspan=1>0.800</td><td rowspan=1 colspan=1>0.667</td></tr><tr><td rowspan=1 colspan=2></td><td rowspan=1 colspan=1>(0.790–0.847)</td><td rowspan=1 colspan=2>(0.735–0.788)</td><td rowspan=1 colspan=1>(0.830–0.884)</td><td rowspan=1 colspan=1>(0.517-0.624)</td><td rowspan=1 colspan=1>(0.770–0.829)</td><td rowspan=1 colspan=1>(0.612–0.722)</td></tr><tr><td rowspan=1 colspan=1>Validation set</td><td rowspan=1 colspan=1>0.790</td><td rowspan=1 colspan=2>0.767</td><td rowspan=1 colspan=1>0.796</td><td rowspan=1 colspan=1>0.708</td><td rowspan=1 colspan=1>0.848</td><td rowspan=1 colspan=1>0.630</td></tr><tr><td rowspan=1 colspan=1>(0.753–0.818)</td><td rowspan=1 colspan=2>(0.741–0.793)</td><td rowspan=1 colspan=1>(0.765–0.826)</td><td rowspan=1 colspan=1>(0.659–0.757)</td><td rowspan=1 colspan=1>(0.820–0.876)</td><td rowspan=1 colspan=1>(0.579–0.678)</td></tr><tr><td rowspan=1 colspan=3>Fusion radiomic model     Training set</td><td rowspan=1 colspan=1>0.900</td><td rowspan=1 colspan=2>0.810</td><td rowspan=1 colspan=1>0.765</td><td rowspan=1 colspan=1>0.898</td><td rowspan=1 colspan=1>0.938</td><td rowspan=1 colspan=1>0.657</td></tr><tr><td rowspan=3 colspan=3>Validation set</td><td rowspan=1 colspan=1>(0.879–0.916)</td><td rowspan=1 colspan=2>(0.785–0.834)</td><td rowspan=1 colspan=1>(0.733–0.797)</td><td rowspan=1 colspan=1>(0.866-0.931)</td><td rowspan=1 colspan=1>(0.917–0.959)</td><td rowspan=1 colspan=1>(0.612–0.700)</td></tr><tr><td rowspan=1 colspan=3>0.900           0.822</td><td rowspan=1 colspan=1>0.796</td><td rowspan=1 colspan=1>0.875</td><td rowspan=1 colspan=1>0.929</td><td rowspan=1 colspan=1>0.677</td></tr><tr><td rowspan=1 colspan=3>(0.879–0.919)     (0.798–0.846)</td><td rowspan=1 colspan=1>(0.765–0.827)</td><td rowspan=1 colspan=1>(0.840-0.910)</td><td rowspan=1 colspan=1>(0.907–0.950)</td><td rowspan=1 colspan=1>(0.633–0.722)</td></tr><tr><td rowspan=4 colspan=3>Clini-radiomic model      Training setValidation set</td><td rowspan=1 colspan=3>0.920           0.884</td><td rowspan=1 colspan=1>0.939</td><td rowspan=1 colspan=1>0.776</td><td rowspan=1 colspan=1>0.893</td><td rowspan=1 colspan=1>0.864</td></tr><tr><td rowspan=1 colspan=3>(0.902–0.942)     (0.865–0.905)</td><td rowspan=1 colspan=1>(0.921–0.957)</td><td rowspan=1 colspan=1>(0.732–0.821)</td><td rowspan=1 colspan=1>(0.871–0.916)</td><td rowspan=1 colspan=1>(0.825–0.904)</td></tr><tr><td rowspan=1 colspan=3>0.910           0.863</td><td rowspan=1 colspan=1>0.939</td><td rowspan=1 colspan=1>0.708</td><td rowspan=1 colspan=1>0.868</td><td rowspan=1 colspan=1>0.850</td></tr><tr><td rowspan=1 colspan=3>(0.894–0.935)     (0.842–0.883)</td><td rowspan=1 colspan=1>(0.921–0.956)</td><td rowspan=1 colspan=1>(0.658–0.757)</td><td rowspan=1 colspan=2>(0.843–0.892)     (0.809–0.891)</td></tr></table>

ACC, accuracy; AUC, area under curve; PPV, positive predict value; NPV, negative predictive value.

![](images/ffcadd8b1c4abd55bc939d8f0309f6b0bfbc09119572393c18fefda15efba484.jpg)

![](images/cffc63b465f7e41bd08c81d8938d2737485b6e76a6c0fce8b4d7d417f72297c1.jpg)  
FIGURE 5 | Bar plots for the clini-radiomic combined model in the training (A) and validation sets (B). The blue histogram above the horizontal axis and the green histogram below the horizontal axis indicate the patients with correct diagnosis of the clini-radiomic combined model.

Intracranial hemangiopericytoma is more aggressive, highly vascularized and prone to intraoperative hemorrhage, has a higher postoperative recurrence rate and a worse prognosis (1). However, angiomatous meningioma is benign and its clinical presentation, surgical management, and prognosis are almost similar to the classical meningioma (2). The surgical resection of angiomatous meningioma is more difficult than other types of meningioma, with more intraoperative bleeding and more serious complications such as neurological impairment (30). Therefore, accurate preoperative diagnosis of intracranial hemangiopericytoma and angiomatous meningioma is of great clinical significance for the planning of operation and the evaluation of prognosis.

![](images/5cac5df2d267e08b81e4a17fa3e5e994e1172fad8f150586e9ab55020f0b6107.jpg)  
FIGURE 6 | A nomogram derived from the clini-radiomic combined model. This nomogram is used based on the value of signature of radiomic model and clinical characteristics, namely, age, location 1 (supratentorial or infratentorial), location 2 (skull base or non-skull base), location 3 (paravenous sinus or non-paravenous sinus), dural tail, and peritumoral edema. Draw a vertical line from the corresponding axis of each factor until it reaches the first “Points” line. Next, summarize the points of all risk factors, and then draw a vertical line that falls vertically from the “Total Points” axis until it reaches the last axis to the diagnostic probability of intracranial hemangiopericytoma.

Due to the lack of effective molecular markers, the researchers tried to use preoperative images to identify intracranial hemangiopericytoma and angiomatous meningioma. Intracranial hemangiopericytoma have various manifestations in MRI, most of which are irregular or lobulated, with mixed signals and uneven enhancement due to cystic degeneration and necrosis (25). Benign meningiomas have smooth edges, uniform signals, few lobes, and may have signs of calcification and dural tail. However, different from benign meningiomas, MRI features of angiomatous meningiomas are similar to those of intracranial hemangiopericytoma, such as uneven signal, cystic necrosis, irregular lobulation, irregular meningeal tail, etc. Thus, in clinical practice, angiomatous meningiomas and intracranial hemangiopericytoma are difficult to distinguish accurately only by conventional imaging (7). Therefore, an effective, accurate and widely used tool for preoperative identification of angiomatous meningioma and intracranial hemangiopericytoma is in urgent need of development.

As an emerging study field, radiomics can possibly depict the intratumoral heterogeneity based on the quantitative and the classified high-throughput data (31). Typically, novel imagebased computational models have played increasingly important roles in the accurate diagnosis and also treatment guidance in neuro-oncology, thanks to the development of clinical imaging data (32). Radiomics has many applications in the central nervous system, such as differential diagnosis (10, 33–35) and classification (12, 15), prediction of molecular characteristics (11, 36), therapeutic response and progress of central nervous system diseases (32, 37). Radiomics mainly uses the following 4 steps to convert image images into mineable data, namely, image acquisition and reconstruction, tumor ROI segmentation, radiomic feature extraction and screening, model construction and verification (38). There is currently a study using radiomics to distinguish intracranial hemangiopericytoma and meningioma before surgery (7), but there are many types of meningiomas, and more attention should be paid to the identification of hemangiopericytoma that is easily confused with intracranial hemangiopericytoma. Meanwhile, previous studies have shown that Li et al. (13) intend to use the radiomic approach of texture analysis to identify intracranial hemangiopericytoma and angiomatous meningioma, but it has many shortcomings. First of all, the number of patients included in the study is small, with only 24 cases intracranial hemangiopericytoma and 43 cases angiomatous meningioma. A smaller number of patients make it more difficult to draw more accurate conclusions. Secondly, the study does not have a corresponding validation set, which limits the clinical applicability of the conclusions. Finally, the study only extracts the texture features of the tumor, and lacks high-latitude radiomic features and more complete model construction methods. Therefore, in the present study, we used the radiomic method to differentiate intracranial hemangiopericytoma from angiomatous meningioma preoperatively.

![](images/efc7f0d0defd81573d34e1926de8ccd5a4faf12f8ce7e399f7722941c91d3a78.jpg)

![](images/a17f80909bc55351b9f1cd33e7857f49065a889cfe141885b9ec81fa121e9517.jpg)

C  
![](images/f70144a4789f428517299a03a54f070f09554b7eb9563e43122159c3595e3b48.jpg)

D  
![](images/d6944d8ae422ec84f9005d087b0b6e30c5f6a4d4be7f5a9abc6ab421d540a979.jpg)  
FIGURE 7 | Calibration curve analysis and decision Curve Analysis for the clini-radiomic model. (A, B). Calibration curves of the clini-radiomic model in the training set (A) and validation set (B). Calibration curves depict the calibration of model in terms of the agreement between the actual observations and predictions of tumor diagnosis. The Y axis represents the actual rate. The X axis represents the predicted probability. The diagonal purple line represents perfect prediction by an ideal model. The blue (A) and green (B) lines represent the performance of the model, of which a closer fit to the diagonal purple line represents a better prediction. (C, D). Decision curve analysis for the clini-radiomic model in the training set (C) and validation set (D). The Y axis measures the net benefit. The blue (C) and green (D) line represents the clini-radiomic model. The purple line represents the assumption that all patients were diagnosed as intracranial hemangiopericytoma. The black line represents the assumption that all patients diagnosed as angiomatous meningioma.

In the current study, Mann–Whitney U test, elastic net, and RFE algorithm were sequentially utilized to reduce redundant features and select the most appropriate features for the construction of a fusion radiomic model. It is crucial to exclude irrelevant features, because these features may obscure important information and affect the performance of the prediction model (39). First, after the Mann–Whitney U test, we conducted a preliminary screening and obtained 399 radiomic features. Then, 37 radiomic features were further obtained through the elastic net algorithm, and a feasible number that balances insufficient fitting and over fitting is obtained. Finally, 6 features were determined by the RFE algorithm, and the constructed fusion radiomic model achieved balanced performance in both the training [0.900 (95% CI, 0.879–0.916)] and validation [0.900 (95% CI, 0.879– 0.919)] sets. Next, the clini-radiomic combined model was constructed in this study, which had incorporated both the fusion radiomic model and the clinical model, with the AUC of 0.920 (95% CI, 0.902–0.942) and 0.910 (95% CI, 0.894–0.935) in training set and validation set, respectively. Both fusion radiomic model and clini-radiomic combined model had displayed good calibration and discrimination. Thirdly, this clini-radiomic combined model was convenient in use, which could accurately differentiate angiomatous meningioma and intracranial hemangiopericytoma before surgery.

Research in intracranial hemangiopericytoma and angiomatous meningioma has been historically limited due to a relatively low incidence, we collected the imaging, clinical and pathological data of 147 cases of intracranial hemangiopericytoma and 73 cases of angiomatous meningioma from a single center for this radiomic research. It is very precious, and the large sample size enrolled in this study will lead to more reliable results than previous scattered case studies. This study also has some limitations. First, this was a single center study, more patients from multiple centers could be used to validate the robustness and repeatability of our clini-radiomic model. Second, prospective studies are necessary to verify the effectiveness and robustness of this clin-radiomics combined model. Thirdly, the research methods of radiomics are various, and different researchers adopt different analyses and preprocessing steps, namely, feature extraction, selection and model construction, so the results may be further optimized.

## CONCLUSION

Preoperative identification of angiomatous meningioma and intracranial hemangiopericytoma can greatly assist surgery plans making and improve patient prognosis. The clini-radiomic model incorporating the fusion radiomic model and clinical characteristics showed great performance and high sensitivity in the differential diagnoses of angiomatous meningioma and intracranial hemangiopericytoma, and to assist in the development of individualized treatment of patients with angiomatous meningioma and intracranial hemangiopericytoma.

## REFERENCES

1. Cohen-Inbar O. Nervous System Hemangiopericytoma. Can J Neurol Sci (2020) 47(1):18–29. doi: 10.1017/cjn.2019.311

2. Verma PK, Nangarwal B, Verma J, Dwivedi V, Mehrotra A, Das KK, et al. A Clinico-Pathological and Neuro-Radiological Study of Angiomatous Meningioma: Aggressive Look With Benign Behaviour. J Clin Neurosci (2021) 83:43–8. doi: 10.1016/j.jocn.2020.11.032

3. Louis DN, Perry A, Reifenberger G, von Deimling A, Figarella-Branger D, Cavenee WK, et al. The 2016 World Health Organization Classification of Tumors of the Central Nervous System: A Summary. Acta Neuropathol (2016) 131(6):803–20. doi: 10.1007/s00401-016-1545-1

4. Stout AP, Murray MR. Hemangiopericytoma: A Vascular Tumor Featuring Zimmermann’s Pericytes. Ann Surg (1942) 116(1):26–33. doi: 10.1097/ 00000658-194207000-00004

5. Schiariti M, Goetz P, El-Maghraby H, Tailor J, Kitchen N. Hemangiopericytoma: Long-Term Outcome Revisited. Clin Article J Neurosurg (2011) 114(3):747–55. doi: 10.3171/2010.6.JNS091660

6. Wu W, Shi JX, Cheng HL, Wang HD, Hang CH, Shi QL, et al. Hemangiopericytomas in the Central Nervous System. J Clin Neurosci (2009) 16(4):519–23. doi: 10.1016/j.jocn.2008.06.011

7. Wei J, Li L, Han Y, Gu D, Chen Q, Wang J, et al. Accurate Preoperative Distinction of Intracranial Hemangiopericytoma From Meningioma Using a Multihabitat and Multisequence-Based Radiomics Diagnostic Technique. Front Oncol (2020) 10:534. doi: 10.3389/fonc.2020.00534

8. Gillies RJ, Kinahan PE, Hricak H. Radiomics: Images Are More Than Pictures. They Are Data Radiol (2016) 278(2):563–77. doi: 10.1148/radiol. 2015151169

9. Lambin P, Leijenaar RTH, Deist TM, Peerlings J, de Jong EEC, van Timmeren J, et al. Radiomics: The Bridge Between Medical Imaging and Personalized Medicine. Nat Rev Clin Oncol (2017) 14(12):749–62. doi: 10.1038/ nrclinonc.2017.141

## DATA AVAILABILITY STATEMENT

The raw data supporting the conclusions of this article will be made available by the authors, without undue reservation.

## ETHICS STATEMENT

The studies involving human participants were reviewed and approved by the Beijing Tiantan Hospital. Written informed consent for participation was not required for this study in accordance with the national legislation and the institutional requirements.

## AUTHOR CONTRIBUTIONS

YF and PL revised the manuscript for important intellectual content. JZ, ZW, and LW take final responsibility for this article. All authors analyzed and interpreted the data. All authors contributed to the article and approved the submitted version.

## FUNDING

This work was supported by the Natural Science Foundation of China (Grant No: 82102144, 81472370 and 81672506) and the Natural Science Foundation of Beijing (Grant No. 7192056 and J180005).

10. Kang D, Park JE, Kim YH, Kim JH, Oh JY, Kim J, et al. Diffusion Radiomics as a Diagnostic Model for Atypical Manifestation of Primary Central Nervous System Lymphoma: Development and Multicenter External Validation. Neuro Oncol (2018) 20(9):1251–61. doi: 10.1093/neuonc/noy021

11. Zhou H, Vallieres M, Bai HX, Su C, Tang H, Oldridge D, et al. MRI Features Predict Survival and Molecular Markers in Diffuse Lower-Grade Gliomas. Neuro Oncol (2017) 19(6):862–70. doi: 10.1093/neuonc/now256

12. Fan Y, Hua M, Mou A, Wu M, Liu X, Bao X, et al. Preoperative Noninvasive Radiomics Approach Predicts Tumor Consistency in Patients With Acromegaly: Development and Multicenter Prospective Validation. Front Endocrinol (Lausanne) (2019) 10:403. doi: 10.3389/fendo.2019.00403

13. Li X, Lu Y, Xiong J, Wang D, She D, Kuai X, et al. Presurgical Differentiation Between Malignant Haemangiopericytoma and Angiomatous Meningioma by a Radiomics Approach Based on Texture Analysis. J Neuroradiol (2019) 46 (5):281–7. doi: 10.1016/j.neurad.2019.05.013

14. Hasselblatt M, Nolte KW, Paulus W. Angiomatous Meningioma: A Clinicopathologic Study of 38 Cases. Am J Surg Pathol (2004) 28(3):390–3. doi: 10.1097/00000478-200403000-00013

15. Fan Y, Chai Y, Li K, Fang H, Mou A, Feng S, et al. Non-Invasive and Real-Time Proliferative Activity Estimation Based on a Quantitative Radiomics Approach for Patients With Acromegaly: A Multicenter Study. J Endocrinol Invest (2020) 43(6):755–65. doi: 10.1007/s40618-019-01159-7

16. Xiao B, Fan Y, Zhang Z, Tan Z, Yang H, Tu W, et al. Three-Dimensional Radiomics Features From Multi-Parameter MRI Combined With Clinical Characteristics Predict Postoperative Cerebral Edema Exacerbation in Patients With Meningioma. Front Oncol (2021) 11:625220. doi: 10.3389/fonc.2021.625220

17. van Griethuysen JJM, Fedorov A, Parmar C, Hosny A, Aucoin N, Narayan V, et al. Computational Radiomics System to Decode the Radiographic Phenotype. Cancer Res (2017) 77(21):e104–7. doi: 10.1158/0008-5472.CAN-17-0339

18. Aerts HJ, Velazquez ER, Leijenaar RT, Parmar C, Grossmann P, Carvalho S, et al. Decoding Tumour Phenotype by Noninvasive Imaging Using a

Quantitative Radiomics Approach. Nat Commun (2014) 5:4006. doi: 10.1038/ ncomms5644

19. Wang Q, Li Q, Mi R, Ye H, Zhang H, Chen B, et al. Radiomics Nomogram Building From Multiparametric MRI to Predict Grade in Patients With Glioma: A Cohort Study. J Magn Reson Imaging (2019) 49(3):825–33. doi: 10.1002/jmri.26265

20. Qu J, Shen C, Qin J, Wang Z, Liu Z, Guo J, et al. The MR Radiomic Signature can Predict Preoperative Lymph Node Metastasis in Patients With Esophageal Cancer. Eur Radiol (2019) 29(2):906–14. doi: 10.1007/s00330-018-5583-z

21. Zinn PO, Singh SK, Kotrotsou A, Hassan I, Thomas G, Luedi MM, et al. A Coclinical Radiogenomic Validation Study: Conserved Magnetic Resonance Radiomic Appearance of Periostin-Expressing Glioblastoma in Patients and Xenograft Models. Clin Cancer Res (2018) 24(24):6288–99. doi: 10.1158/1078- 0432.CCR-17-3420

22. Kramer AA, Zimmerman JE. Assessing the Calibration of Mortality Benchmarks in Critical Care: The Hosmer-Lemeshow Test Revisited. Crit Care Med (2007) 35(9):2052–6. doi: 10.1097/01.CCM.0000275267.64078.B0

23. Vickers AJ, Cronin AM, Elkin EB, Gonen M. Extensions to Decision Curve Analysis, a Novel Method for Evaluating Diagnostic Tests, Prediction Models and Molecular Markers. BMC Med Inform Decis Mak (2008) 8:53. doi: 10.1186/1472-6947-8-53

24. Obuchowski NA. Receiver Operating Characteristic Curves and Their Use in Radiology. Radiology (2003) 229(1):3–8. 10.1148/radiol.2291010898

25. Liu F, Cai B, Du Y, Huang Y. Diagnosis and Treatment of Hemangiopericytoma in the Central Nervous System. J Cancer Res Ther (2018) 14(7):1578–82. doi: 10.4103/jcrt.JCRT\_210\_18

26. Melone AG, D’Elia A, Santoro F, Salvati M, Delfini R, Cantore G, et al. Intracranial Hemangiopericytoma–Our Experience in 30 Years: A Series of 43 Cases and Review of the Literature. World Neurosurg (2014) 81(3-4):556–62. doi: 10.1016/j.wneu.2013.11.009

27. Meng Y, Chaohu W, Yi L, Jun P, Songtao Q. Preoperative Radiologic Characters to Predict Hemangiopericytoma From Angiomatous Meningioma. Clin Neurol Neurosurg (2015) 138:78–82. doi: 10.1016/j.clineuro.2015.08.005

28. Liu L, Yin B, Geng DY, Li Y, Zhang BY, Peng WJ. Comparison of ADC Values of Intracranial Hemangiopericytomas and Angiomatous and Anaplastic Meningiomas. J Neuroradiol (2014) 41(3):188–94. doi: 10.1016/j.neurad. 2013.07.002

29. Hua L, Luan S, Li H, Zhu H, Tang H, Liu H, et al. Angiomatous Meningiomas Have a Very Benign Outcome Despite Frequent Peritumoral Edema at Onset. World Neurosurg (2017) 108:465–73. doi: 10.1016/j.wneu.2017.08.096

30. Yang L, Ren G, Tang J. Intracranial Angiomatous Meningioma: A Clinicopathological Study of 23 Cases. Int J Gen Med (2020) 13:1653–9. doi: 10.2147/IJGM.S292202

31. Park JE, Kim HS. Radiomics as a Quantitative Imaging Biomarker: Practical Considerations and the Current Standpoint in Neuro-Oncologic Studies. Nucl Med Mol Imaging (2018) 52(2):99–108. doi: 10.1007/s13139-017-0512-7

32. Zhou M, Scott J, Chaudhury B, Hall L, Goldgof D, Yeom KW, et al. Radiomics in Brain Tumor: Image Assessment, Quantitative Feature Descriptors, and Machine-Learning Approaches. AJNR Am J Neuroradiol (2018) 39(2):208–16. doi: 10.3174/ajnr.A5391

33. Artzi M, Bressler I, Ben Bashat D. Differentiation Between Glioblastoma, Brain Metastasis and Subtypes Using Radiomics Analysis. J Magn Reson Imaging (2019) 50(2):519–28. doi: 10.1002/jmri.26643

34. Qian Z, Li Y, Wang Y, Li L, Li R, Wang K, et al. Differentiation of Glioblastoma From Solitary Brain Metastases Using Radiomic Machine-Learning Classifiers. Cancer Lett (2019) 451:128–35. doi: 10.1016/j.canlet. 2019.02.054

35. Kim JY, Park JE, Jo Y, Shim WH, Nam SJ, Kim JH, et al. Incorporating Diffusion- and Perfusion-Weighted MRI Into a Radiomics Model Improves Diagnostic Performance for Pseudoprogression in Glioblastoma Patients. Neuro Oncol (2019) 21(3):404–14. doi: 10.1093/neuonc/noy133

36. Xi YB, Guo F, Xu ZL, Li C, Wei W, Tian P, et al. Radiomics Signature: A Potential Biomarker for the Prediction of MGMT Promoter Methylation in Glioblastoma. J Magn Reson Imaging (2018) 47(5):1380–7. doi: 10.1002/ jmri.25860

37. Fan Y, Jiang S, Hua M, Feng S, Feng M, Wang R. Machine Learning-Based Radiomics Predicts Radiotherapeutic Response in Patients With Acromegaly. Front Endocrinol (Lausanne) (2019) 10:588. doi: 10.3389/fendo.2019.00588

38. Fan Y, Feng M, Wang R. Application of Radiomics in Central Nervous System Diseases: A Systematic Literature Review. Clin Neurol Neurosurg (2019) 187:105565. doi: 10.1016/j.clineuro.2019.105565

39. Niu J, Zhang S, Ma S, Diao J, Zhou W, Tian J, et al. Preoperative Prediction of Cavernous Sinus Invasion by Pituitary Adenomas Using a Radiomics Method Based on Magnetic Resonance Images. Eur Radiol (2019) 29(3):1625–34. doi: 10.1007/s00330-018-5725-3

Conflict of Interest The authors declare that the research was conducted in the absence of any commercial or financial relationships that could be construed as a potential conflict of interest.

Publisher’s Note: All claims expressed in this article are solely those of the authors and do not necessarily represent those of their affiliated organizations, or those of the publisher, the editors and the reviewers. Any product that may be evaluated in this article, or claim that may be made by its manufacturer, is not guaranteed or endorsed by the publisher.

Copyright © 2022 Fan, Liu, Li, Liu, He, Wang, Zhang and Wu. This is an open-access article distributed under the terms of the Creative Commons Attribution License (CC BY). The use, distribution or reproduction in otherforums is permitted, provided the original author(s) and the copyright owner(s) are credited and that the original publication in this journal is cited, in accordance with accepted academic practice. No use, distribution or reproduction is permitted which does not comply with these terms.