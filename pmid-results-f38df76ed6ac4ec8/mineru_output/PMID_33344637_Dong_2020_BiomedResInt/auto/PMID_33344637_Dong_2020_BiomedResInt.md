Research Article

# Differential Diagnosis of Solitary Fibrous Tumor/Hemangiopericytoma and Angiomatous Meningioma Using Three-Dimensional Magnetic Resonance Imaging Texture Feature Model

Junyi Dong,<sup>1</sup> Meimei Yu,<sup>2</sup> Yanwei Miao ,<sup>1</sup> Huicong Shen ,<sup>2</sup> Yi Sui,<sup>3</sup> Yangyingqiu Liu,<sup>1</sup> Liang Han,<sup>1</sup> Xiaoxin Li,<sup>1</sup> Meiying Lin,<sup>2</sup> Yan Guo,<sup>4</sup> and Lizhi Xie<sup>5</sup>

<sup>1</sup>Department of Radiology, The First Afiliated Hospital of Dalian Medical University, Dalian 116000, China   
<sup>2</sup>Department of Radiology, Beijing Tian Tan Hospital, Capital Medical University, Beijing 100050, China   
<sup>3</sup>Department of Hepatobiliary Surgery, The First Afiliated Hospital of Dalian Medical University, Dalian 116000, China   
<sup>4</sup>Life Science, GE Healthcare, Shenyang 110000, China   
<sup>5</sup>GE Healthcare, MR Research China, Beijing, China

Correspondence should be addressed to Yanwei Miao; ywmiao716@163.com and Huicong Shen; shenhuicong@126.com

Received 9 August 2020; Revised 25 October 2020; Accepted 16 November 2020; Published 2 December 2020

Academic Editor: Wenjian Qin

Copyright © 2020 Junyi Dong et al. This is an open access article distributed under the Creative Commons Attribution License, which permits unrestricted use, distribution, and reproduction in any medium, provided the original work is properly cited.

Background. Intracranial solitary fibrous tumor(SFT)/hemangiopericytoma (HPC) is an aggressive malignant tumor originating from the intracranial vasculature. Angiomatous meningioma (AM) is a benign tumor with a good prognosis. The imaging manifestations of the two are very similar. Thus, novel noninvasive diagnostic method is urgently needed in clinical practice. Texture analysis and model building through machine learning may have good prospects. Aim. To evaluate whether a 3D-MRI texture feature model could be used to diferentiate malignant intracranial SFT/HPC from AM. Method. A total of 97 patients with SFT/HPC and 95 with AM were included in this study. Patients from each group were randomly divided into the train (70%) and test (30%) sets. ROIs were drawn along the edge of the tumor on each section of T1WI, T2WI, and contrasted T1WI using ITK-SNAP software. The segmented image was imported into the AK software for texture feature extraction, and the 3D ROI signal intensity histograms of T1WI, T2WI, and contrasted T1WI were automatically obtained along with all the parameters. Modeling was performed using the language R. Confusion matrix was used to analyze the accuracy of the model. ROC curve was constructed to assess the grading ability of the logistic regression model. Results. After Lasso dimension reduction, 5, 9, and 7 texture features were extracted from T1WI, T2WI, and contrasted T1WI, respectively; additional 8 texture features were extracted from the combined sequence for modeling. The ROC analyses on four models resulted in an area under the curve (AUC) of 0.885 (sensitivity 76.1%, specificity 87.9%) for T1WI model, 0.918 (73.1%, 95.5%) for T2WI model, 0.815 (55.2%, 93.9%) for contrasted T1WI model, and 0.959 (92.5%, 84.8%) for the combined sequence model and were enough to correctly distinguish the two groups in 71.2%, 81.4%, 69.5%, and 83.1% of cases in test set, respectively. Conclusions. The radiological model based on texture features could be used to diferentiate SFT/HPC from AM.

## 1. Introduction

Intracranial solitary fibrous tumor (SFT)/hemangiopericytoma (HPC) is a rare malignant tumor originating from the intracranial vasculature, which comprises only 1% of all primary central nervous system (CNS) tumors [1]. In the past, it was believed that intracranial SFT/HPC originates from the meninges and thus was considered as a subtype of meningioma [1]. However, with the development of molecular genetics, it was discovered that SFT/HPC originates from arachnoid cap cells [2]. SFT/HPC is an aggressive type of neoplasma, which can easily relapse and metastasize to extracranial tissues.

Angiomatous meningioma (AM) is a rare World Health Organization (WHO) grade I histological subtype of meningioma with a good prognosis, accounting for 2.1% of all meningiomas [3]. AM can be efectively cured through resection. In radiological images, SFT/HPC mimics AM that is usually benign [3]. Therefore, preoperative identification of both is essential.

Screening MRI is the primary method to identify SFT/HPC and AM; yet, considering that images of both tumors are very similar, tumor diferentiation can be very challenging. Imaging omics is aimed at maximizing the potential of medical imaging in disease diagnosis through high-dimensional image texture features containing pathophysiological information [4]. Previous studies have shown that texture analysis software can be used to segment the tumor area on the image and perform texture analysis [4– 6]; briefly, the characteristic parameters in the image can be extracted for diferential comparison, and the tumor imaging heterogeneity can be quantitatively analyzed to provide unrecognizable images by the naked eye. Objective information does not depend on the experience and subjective judgment of the imaging physician and has excellent clinical application value. So far, texture analysis has been applied to identify intracranial tumors [5, 6], grade meningioma [7], and for assessment and survival analysis of the therapeutic response of glioma to chemotherapy [6, 8–10]. More importantly, Kanazawa et al. [11] have suggested that magnetic resonance imaging texture analysis can be useful for distinguishing SFT/HPC from meningioma, especially AM. Still, his study has certain limitations: (1) it was a relatively small sample size retrospective study; (2) this study analyzed only three texture parameters.

This study adopted three-dimensional texture (3D texture) characteristics based on the overall tumor, which can more comprehensively and objectively reflect the heterogeneity of the tumor. The purpose of this study was to further improve the diagnostic levels of these two diseases by using the texture parameters of conventional MRI sequences and to build the models through machine learning.

## 2. Materials and Methods

2.1. Patient Selection. The institutional review board approved the current study. The preoperative MRI was performed on 95 patients with AM (47 males and 48 females; mean age: 51:54 ± 11:54 years) and 97 with SFT/HPC (47 males and 50 females; mean age: 42:97 ± 14:35 years) at our institution from May 2012 to March 2019. All MRI results were retrospectively analyzed.

2.2. Data Acquisition. All MR images were obtained with a 3.0 T MR imager (Signa HDxt; GE Medical Systems, Milwaukee, WI) with an eight-channel head coil. The imaging protocol included unenhanced axial and sagittal T1-weighted sequences, axial and coronal T2-weighted sequences, and contrast-enhanced axial, sagittal, and coronal T1-weighted sequences. The scanning parameters were T1WI (TR/TE, 350 msec/9 msec); T2WI (TR/TE, 3,500 msec/110 msec); thickness, 6.0 mm; spacing, 1.0 mm; FOV, 220 × 220 mm;

matrix, 448 × 256; sagittal and coronal slice, 8.0 mm; and layer spacing, 2.0 mm. An enhanced scan bolus Gd-DTPA (DTPA magnetic display) was given intravenously at a concentration of 0.1 mmol/kg body weight with a flow rate of 3 ml/sec.

2.3. Image Processing. First, based on image segmentation of the whole tumor, all T1WI, T2WI, and contrasted T1WI data with Digital Imaging and Communication in Medicine (DICOM) format were transferred from the picture archiving and communication system (PACS) workstation (Centricity PACS 3.1.1.4, GE Healthcare) to ITK-SNAP software. Two radiologists (residents and deputy chief physicians), who were blind to the grouping, manually selected the regions of interest (ROIs) along the edge of the tumor parenchyma on the contrasted T1WI, T1WI, and T2WI images; T2WI and contrastenhanced T1WI were used as a reference to determine tumor areas. The ROIs were then manually drawn along the margin of the tumor parenchyma in each slice, with the intent to encompass the whole tumor volume. Consequently, the ROIs of all layers were merged into a 3D ROI (see Figure 1). Finally, the segmented image was imported into the AK (Artificial intelligence kit) software for texture feature extraction, and the 3D ROI signal intensity histograms of T1WI, T2WI, and contrasted T1WI were automatically obtained along with all the parameters (see Figure 2).

2.4. Statistical Methods and Modeling. Modeling was performed using the language R (RStudio Version 1.0.143–© 2009-2016 RStudio, Inc.). Approx. 70% of cases from each group were classified into the train set (133 cases); AM group (66 cases) and SFT/HPC group (67 cases) were used to establish the model. The remaining 30% were classified into the test set (59 cases), AM group (29 cases) and SFT/HPC group (30 cases), to verify the accuracy of the established model.

A comparison of texture features in T1WI sequences was analyzed using independent sample t-test and Kruskal-Wallis test; a P value < 0.05 was considered statistically significant. Univariate logistic regression analysis (P < 0:05) and Spearman’s correlation analysis (P ≥ 0:05 or P < 0:05, r < 0:9) were used to screen for the parameters with high predictive power. T2WI and contrasted T1WI sequence texture feature used the Lasso method to reduce dimensionality and selected high-performance parameters. Parameters with high predictive power in the three sequences were further eliminated using the stepwise iterative method, and the remaining high-performance parameters were fed into a multivariate logistic regression analysis to determine an optimal logistic regression model for tumor classification. The confusion matrix was used to analyze the accuracy of the model. ROC curve was constructed to assess the grading ability of the logistic regression model.

## 3. Results

3.1. Establishment of T1WI, T2WI, and Contrasted T1WI Texture Feature Models. After applying the dimension reduction and stepwise iterative method, the high-performance parameters of the T1WI texture feature model were kurtosis (KU), skewness (SK), stdDeviation (ST), GLCMEntropy\_ angle90\_ofset1 $( \mathrm { G L C M E } _ { 9 0 - 1 } )$ , and SmallAreaEmphasis (SAE). The T1WI texture feature modeling formula was the following:

![](images/e5a277ea2ba87db99dad8322d0c9133cbb0059bf0385d8a6687e82c87201f992.jpg)

![](images/a1fd36650079f67fd5e80a25cc097ae7cf4789b49a9c665de4d070dd077d0164.jpg)  
Figure 1: (a) Contrasted T1WI. (b) Contrasted T1WI image generated by ITK-SNAP software to depict the ROI of the tumor. (c) 3D ROI image of the tumor (red area) that is calculated to superimpose at all levels in the contrasted T1WI map. (d) A three-dimensional image of th tumor.

![](images/d292fafdae83b1b55b8ed3d1a4006341d76eac7757023d3f4cd0201a2cf4caf1.jpg)  
Figure 2: A total of 396 texture parameters extracted by AK software.

![](images/dcd5be22ae4d7608f254122dc5bca95d077a748154509bb73765efe9430446ce.jpg)

![](images/a1cef05d1048a0e5842fdc9739dfef54fda5f3e6408afdc922413188373784ed.jpg)  
Figure 3: T1WI texture feature model for identification of HPC and AM performance.

![](images/563cc469cda0765ad82b7f5e146d99ef3b8fa37026d458b3a40772bb4fbc7c41.jpg)

![](images/585472cd12934ee9bd4b699be645314fc3d5d657f267a54053aff8d4ea08ae30.jpg)  
Figure 4: T2WI texture feature model for identification of HPC and AM performance.

$$
\begin{array} { r } { f \mathrm { ( T 1 W I ) } = - 1 3 . 4 0 7 8 + 0 . 3 0 6 6 \times \mathrm { K U } - 1 . 2 1 4 3 \times \mathrm { S K } } \\ { + 0 . 0 3 5 1 \times \mathrm { S T } - 1 . 1 4 4 1 \times \mathrm { G L C M E } _ { 9 0 - 1 } } \\ { + 2 3 . 9 0 3 0 \times \mathrm { S A E } . } \end{array}\tag{ð<sup>1</sup>Þ}
$$

In the train set, the ACC of the T1WI model in identifying SFT/HPC and AM was 0.820, and the area under the ROC curve (AUC) was 0.885, with the cutof value of 0.598, a sensitivity of 76.1%, and a specificity of 87.9%. In the test set, ACC was 0.712 and AUC was 0.830, with a cutof value of 0.598, a sensitivity of 60.0%, and a specificity of 82.8% (see Figure 3).

The high-performance parameters of the T2WI texture feature model were GLCMEnergy\_AllDirection\_ofset1\_SD $( \mathrm { G L C M E } _ { \mathrm { A - 1 - S D } } )$ , Inertia\_angle90\_ofset7 $( \mathrm { I N } _ { 9 0 - 7 } ) ;$ InverseDifferenceMoment\_AllDdirection\_ofset7\_SD $( \mathrm { I D M } _ { \mathrm { A - 7 - S D } } ) .$ LongRunLowGreyLevelEmphasis\_AllDirection\_ofset4\_SD (LRLGL $\mathrm { { . E _ { A - 4 - S D } } ) }$ , LowGreyLevelRunEmphasis\_AllDirection\_ ofset7\_SD $( \mathrm { L G L R E } _ { \mathrm { A - 7 - S D } } )$ , ShortRunEmphasis\_angle135\_ofset1 $( \mathrm { S R E } _ { 1 3 5 - 1 } ) ,$ ShortRunHighGreyLevelEmphasis\_angle90\_ ofset4 $( \mathrm { \bar { S R H G L E } } _ { 9 0 - 4 } ) _ { \div }$ HighIntensitySmallAreaEmphasis (HISAE), and LowIntensityLargeAreaEmphasis (LILAE). The T2WI texture feature modeling formula was the following:

$$
\begin{array} { r l } & { f \mathrm { ( T 2 W I ) } = 9 . 7 8 \mathrm { e } ^ { 2 } + 1 . 2 3 \mathrm { e } ^ { 8 } \times \mathrm { G L C M E _ { A - 1 . 5 D } } - 2 . 8 1 \mathrm { e } ^ { - 3 } } \\ & { \qquad \times \mathrm { I N _ { 9 0 . 7 } } - 2 . 5 3 \mathrm { e } ^ { 4 } \times \mathrm { I D M _ { A - 7 . 5 D } } + 8 . 5 6 \mathrm { e } ^ { - 1 } } \\ & { \qquad \times \mathrm { L R L G L E _ { A - 4 . 5 D } } - 9 . 7 2 \mathrm { e } ^ { 1 0 } \times \mathrm { L G L R E _ { A - 7 . 5 D } } } \\ & { \qquad - 9 . 7 9 \mathrm { e } ^ { 2 } \times \mathrm { S R E _ { 1 3 5 . 1 } } - 1 . 3 8 \mathrm { e } ^ { - 4 } \times \mathrm { S R H G L E _ { 9 0 . 4 } } } \\ & { \qquad + 9 . 6 6 \mathrm { e } ^ { - 7 } \times \mathrm { H I S A E } + 8 . 0 4 \mathrm { e } ^ { 4 } \times \mathrm { L I L A E } . } \end{array}\tag{ð<sup>2</sup>Þ}
$$

In the train set, the ACC of T2WI model in identifying SFT/HPC and AM was 0.842, and the area under the ROC curve (AUC) was 0.918, with a cutofvalue of 0.678, a sensitivity of73.1%, and a specificity of95.5%. In the test set, ACC was 0.814 and AUC was 0.864, with a cutof value of 0.678, a sensitivity of 73.3%, and a specificity of 89.7% (see Figure 4).

The high-performance parameters involved in the contrasted T1WI texture feature model were $\mathrm { Q u a n t i l e } _ { 0 . 0 2 5 } ,$ RelativeDeviation (RD), VoxelValueSum (VVS), ClusterProminence\_AllDirection\_ofset1\_SD $( \mathrm { C P _ { A - 1 - S D } ) , }$ GLCMEntropy\_AllDirection\_ofset7\_SD $( \mathrm { G L C M E } _ { \mathrm { A - 1 - S D } } ) _ { \mathrm { : } }$ LongRunHighGreyLevelEmphasis\_AllDirection\_ofset1\_SD $( \mathrm { L R } \mathrm { \check { H } G L E } _ { \mathrm { A - 1 - S D } } ) .$ , and ShortRunHighGreyLevelEmphasis\_ AllDirection\_ofset4\_SD $\mathrm { ( S R H G L E _ { A - 4 - S D } ) }$ . The contrasted T1WI texture feature model modeling formula was the following:

$$
\begin{array} { r l } { f \mathrm { ( c o n t r a s t e d T 1 W I ) } = - 6 . 0 5 \mathrm { e } ^ { - 1 } + 2 . 8 4 \mathrm { e } ^ { - 3 } \times \mathrm { Q u a n t i l e _ { 0 . 0 2 5 } } } \\ { + 8 . 3 8 \mathrm { e } ^ { - 1 } \times \mathrm { R D } + 3 . 1 2 \mathrm { e } ^ { - 8 } \times \mathrm { V V S } } \\ { - 1 . 6 8 \mathrm { e } ^ { - 1 4 } \times \mathrm { C P } _ { \mathrm { A - 1 . 5 D } } + 2 . 8 9 \mathrm { e } ^ { - 1 } } \\ { \times \mathrm { G L C M E } _ { \mathrm { A - 1 . 5 D } } - 1 . 0 5 \mathrm { e } ^ { - 4 } } \\ { \times \mathrm { L R H G L E } _ { \mathrm { A - 1 . 5 D } } - 1 . 0 7 \mathrm { e } ^ { - 5 } } \\ { \times \mathrm { S R H G L E } _ { \mathrm { A - 4 . 5 D } } . } \end{array}\tag{ð<sup>3</sup>Þ}
$$

In the train set, the ACC of contrasted T1WI model in identifying SFT/HPC and AM was 0.744, and the area under the ROC curve (AUC) was 0.815, which had a cutof value of 0.676, a sensitivity of 55.2%, and a specificity of 93.9%. In the test set, ACC was 0.695 and AUC was 0.772, which had a cutof value of 0.676, a sensitivity of 60.0%, and a specificity of 79.3% (see Figure 5).

3.2. Establishment of Total Sequences Combine Texture Feature Model. After the dimension reduction and stepwise iterative method, the high-performance parameters of the total sequences combined texture feature model were Percen-$\mathrm { \bf t i l e _ { 9 5 T 1 W I } , ~ } \qquad \mathrm { K U } _ { \mathrm { T 1 W I } } ,$ GLCMEntropy\_angle90\_of-$\mathrm { s e t 1 ( G L C M E _ { 9 0 - 1 } ) _ { T 1 W I } } ,$ HaraEntroy $\mathrm { ( H E ) _ { c o n t r a s t e d } }$ <sub>T1WI</sub>, RunLengthNonuniformity\_angle90\_ofset $\mathrm { \Delta \mathrm { 7 ( R L N U _ { 9 0 - 1 } ) } }$ con-<sub>trasted T1WI</sub>, $\mathrm { R a n g e ( R A ) _ { T 2 W I } } ,$ ClusterProminence\_angle135\_ of $\mathrm { \cdot \mathrm { e t } 4 ( C P _ { 1 3 5 - 4 } ) _ { T 2 W I } } $ and LongRunHighGreyLevelEmphasis\_angle45\_ofset4(LRHGL $\mathrm { E } _ { 4 5 - 4 } \mathrm { \partial } _ { \mathrm { T } 2 \mathrm { W I } } .$ The total sequences combined model modeling formula was the following:

![](images/e66292274c10b798e8cb804d7f12b2f189711dbe7dd7d3a3430554f338e915ef.jpg)

![](images/62f0b2f859e1ff93a4f70d574579cc1c97d1a5174e854481db3f6ec6fee1c498.jpg)  
Figure 5: Contrasted T1WI texture feature model for identification of HPC and AM performance.

![](images/0f9b931656193fa7c447bf83c38f447130ee7f93268a90a9c6ce15a12784561e.jpg)

![](images/0b7d212c40e261793e2b638ba952fec31e877d13ef9a8530a99ecf89e64bb197.jpg)  
Figure 6: Total sequences combine the texture feature model for identification of HPC and AM performance.

Table 1: AUC, ACC, cut-of, sensitivity, and specificity of the four texture feature model.
<table><tr><td>Task</td><td>ACC</td><td>AUC</td><td>Cut-off</td><td>Sensitivity</td><td>Specificity</td></tr><tr><td>Train (TiWI)</td><td>0.820</td><td>0.885</td><td>0.598</td><td>76.1%</td><td>87.9%</td></tr><tr><td>Test (T1WI)</td><td>0.712</td><td>0.830</td><td>0.598</td><td>60.0%</td><td>82.8%</td></tr><tr><td>Train (T2WI)</td><td>0.842</td><td>0.918</td><td>0.678</td><td>73.1%</td><td>95.5%</td></tr><tr><td>Test (T2WI)</td><td>0.814</td><td>0.864</td><td>0.678</td><td>73.3%</td><td>89.7%</td></tr><tr><td>Train (contrasted-T1WI)</td><td>0.744</td><td>0.815</td><td>0.676</td><td>55.2%</td><td>93.9%</td></tr><tr><td>Test (contrasted-TiWI)</td><td>0.695</td><td>0.772</td><td>0.676</td><td>60.0%</td><td>79.3%</td></tr><tr><td>Train (combined)</td><td>0.887</td><td>0.959</td><td>0.318</td><td>92.5%</td><td>84.8%</td></tr><tr><td>Test (combined)</td><td>0.831</td><td>0.939</td><td>0.318</td><td>90.0%</td><td>75.9%</td></tr></table>

$$
\begin{array} { r l } { f _ { \mathrm { ( t o t a l s e q u e n c e s c o m b i n e ) } } = - 8 . 9 1 + 1 . 9 3 \mathrm { { e } } ^ { - 2 } \times \mathrm { P e r c e n t i l e _ { 9 5 ( \mathrm { T I W I } ) } } } \\ & { + 3 . 0 9 \mathrm { { e } } ^ { - 1 } \times \mathrm { K U _ { ( \mathrm { T I W I } ) } } - 1 . 2 2 } \\ & { \times \mathrm { G L C M E _ { 9 - 1 ( \mathrm { T I W I } ) } } + 2 . 5 6 \mathrm { { e } } ^ { 1 } } \\ & { \times \mathrm { H E _ { ( \mathrm { c o m b a r i o n } ) } } + 3 . 1 4 \mathrm { { e } } ^ { - 5 } } \\ & { \times \mathrm { R L N U _ { 9 0 - 1 ( \mathrm { c o m u r a t e d T I W I } ) } } - 3 . 7 6 \mathrm { { e } } ^ { - 3 } } \\ & { \times \mathrm { R A _ { ( \mathrm { T 2 W I } ) } } + 1 . 0 1 \mathrm { { e } } ^ { - 8 } \times \mathrm { { C P _ { 1 3 5 - 4 ( \mathrm { T 2 W I } ) } } } } \\ & { - 1 . 4 1 \mathrm { { e } } ^ { - 4 } \times \mathrm { { R H G I E } } _ { 4 5 4 \times ( \mathrm { T 2 W I } ) } . } \end{array}\tag{ð<sup>4</sup>Þ}
$$

According to ROC analysis, the combined model used to identify AM and SFT/HPC in the train set had an AUC of 0.959 (cutoff value = 0:318, specificity of 84.8%, and sensitivity of 92.5%), and the accuracy of the combined model was 0.887. In the test set, AUC was 0.939, with a cutof value of 0.318, a sensitivity of 90.0%, and a specificity of 75.9%, and the accuracy of the combined model was 0.831 (see Figure 6).

Finally, the AUC, ACC, cut-of, sensitivity, and specificity of the four models are summarized in Table 1.

## 4. Discussion

Image segmentation is a critical session for the MRI images to be used in brain tumor studies. In recent years, semiautomatic and fully automatic algorithms for brain tumor segmentation have been developed rapidly. A study presented a fully automatic brain tumor detection and segmentation method using the U-Net based deep convolution network and demonstrated that this method can provide both eficient and robust segmentation compared to manual delineated ground truth [12]. Soltaninejad et al. [13] proposed a supervised learning based method for segmentation tumour in multimodal MRI brain images. Supervoxels were calculated using information fusion from multimodal MRI images, which also demonstrated promising results in the segmentation of brain tumor. Even so, there are still several opening challenges for this task mainly due to the high variation of brain tumors in size, shape, regularity, location, and their heterogeneous appearance. In addition, AM and HPC/SFP are rare diseases, and the data is relatively rare compared to common diseases. We have certain reasons to believe that segmentation based on big data may have certain errors. Considering the above reasons, the segmentation was still relied on manual delineation by human operators in this study.

In this study, radiomics method was used to construct four models to identify the 3D-texture features of SFT/HPC and AM based on conventional MRI sequence images, including the T1WI model, T2WI model, contrasted T1WI model, and a combined sequence model. Briefly, the combined sequence model showed the best performance, followed by the T2WI model. As a noninvasive predictive method, all four models can provide reference information for preoperative treatment planning and patient prognosis. Due to the relatively large number of cases, we have established a relatively accurate MRI radiological model for preoperative identification of SFT/HPC and AM. To the best of our knowledge, this is the first study that established an MRI radiological model, which can be used to diferentiate SFT/HPC from AM.

Texture features are essential markers for intratumoral homogeneity. Among the twenty-three texture features that were involved in building our models, eight were histogram-based features (KU, SK, ST, RD,VVS, RA, Quan-${ \mathrm { t i l e } } _ { 0 . 0 2 5 } ,$ and $\mathrm { P e r c e n t i l e } _ { 9 5 } ) _ { : }$ , and twelve were matrix-based features, including five GLCM features (GLCMEnergy, GLCMEntropy, IN, IDM, and CP) and one Haralick feature (HE). Besides, there were six GLRM features (LRHGLE, LRLGLE, LGLRE, RLNU, SRE, and SRHGLE), and three GLZSM features (HISAE, LILAE, SAE). Histogram-based features are first-order statistics that primarily rely on intensity information (or brightness information) within and around the tumor. These features are used to investigate the overall distribution of intensity information within and around the tumor. For example, “kurtosis” is a measure of the “tailedness” of the median distribution of image ROI, which can be used to describe the concentration of image brightness information. Higher kurtosis means that the mass of the distribution is concentrated at the tail. “Skewness” represents the measure of “skewness” of the median distribution of the image ROI and is used to describe the degree of asymmetric distribution in the histogram. The percentile (%) of a distribution is defined as the brightness value. IDM represents the uniformity of pixel signal strength in the image, which can reflect the heterogeneity of tumor tissues.

Matrix-based features are second-order statistics that can be used to analyze the complexity within the tumor and around the tumor, changes in the hierarchy, and thickness of the texture. For example, inertia reflects the clarity of the image and texture groove depth. The contrast is proportional to the texture groove; high groove values produce more clarity, while small values lead to small contrast and fuzzy image. GLCMEntropy measures the average amount of information required to encode an image value. SRHGLE measures the joint distribution of shorter run lengths with higher greylevel values. Larger value leads to a more complex image and smaller image grey value. LRLGLE measures the joint distribution of longer-run lengths with lower grey-level values. SRE is a measure of short lengths, with larger values representing shorter lengths and finer textures. GLZSM is particularly eficient to characterize the texture homogeneity, nonperiodicity, or speckle like texture.

So far, many studies have reported the use of radiological models based on the texture features of CT and MRI images for the identification/diferentiation of tumors. Chen et al. [14] found that the radiomics model based on contrastenhanced computed tomography (CECT) could be used for predicting acute pancreatitis (AP) recurrence. As a quantitative method, radiomics exhibits promising performance in alerting relapsed patients to potential preventive measures. Kang et al. [15] tested the technical feasibility, generalizability, and diagnostic performance of a radiomics model using ADC maps for identification of atypical primary central nervous system lymphoma (PCNSL) mimicking glioblastoma. His model showed good generalizability and improved diagnostic performance than single-parameter measurements in identifying atypical PCNSL mimicking glioblastoma by providing robust high-dimensional analyses of conventional and physiological imaging features. Furthermore, Chen and colleagues [16] confirmed that an MRI-based combined radiography nomogram can efectively predict the immune score of HCC and help to make treatment decisions.

Our study showed that the combined sequence model was superior to any single sequence model in diferentiating SFT/HPC from AM. T2WI sequence is the most commonly used sequence to evaluate brain pathology and the degree of tumor invasion. T1WI and contrasted T1WI sequences provide anatomical information, while tissue enhancement reflects increased blood-brain barrier permeability [17]. Considering that each sequence has diferent functions, combining multiple sequences may improve the accuracy in diferentiating SFT/HPC from AM. Also, Tian et al. [18] verified the superiority of radiomics features extracted by multiparameter MRI in glioma grading and found that the combined application of multiparameter MRI has higher classification eficiency, which was consistent with our data. It is worth noting that in the three sequences of conventional MRI, the AUC of the radiological model based on T2WI image texture features was higher than in the other two sequences. One explanation for this may be that the T2WI sequence has a rel atively long echo time and high contrast between tissues, so the image contains many diferential texture features with discriminative value. Among the related studies on breast, one study suggested that T2WI images have a significant role in the diferentiation of benign and malignant diseases of nonmass breast tumors [19]. Li et al. [20] confirmed that texture features ofSPAIR T2W-MRI can be classified into three diferent types of single-liver lesions and may serve as an adjunct tool for accurate diagnosis of these diseases. Surprisingly, we also found that the contrasted T1WI model had the lowest AUC among the three conventional MRI sequence models. Furthermore, Zhang et al. [21] found that T1w+Gd had the lowest AUC in all MRI sequences when evaluating the feasibility of texture analysis on preoperative conventional MRI images in predicting early malignant transformation from low- to high-grade glioma, which was consistent with our results. Nevertheless, T1WI+C were very useful for visual evaluation of tumors.

## 5. Conclusions

The radiological model based on texture features could be used to diferentiate SFT/HPC from AM. Besides, our texture analysis results, which extract many quantitative features from various kinds of digital images, provide the basis for further radiomics analyses and are a rapidly expanding research area [22, 23].

5.1. Limitations of the Study. Limitations of this study must be addressed. (1) This study was a retrospective study, which means that further prospective studies of a larger range of patients and multivariate analysis are necessary to verify these results. (2) In this study, only the parenchymal part of the tumor was selected for texture analysis. The peritumoral edema area of the two tumors was not analyzed, and the MRI signs were further combined with the texture parameters to improve the discrimination eficiency. (3) The ROIs were manually determined. Automatic segmentation algorithms may facilitate the procedure. (4) The correlation between the significance of various parameters of texture analysis and the biological mechanism of tumors was still insuficient; thus, further research is required to confirm our findings.

## Data Availability

The data of this study are available from the corresponding author upon request.

## Conflicts of Interest

The authors declared that they have no conflicts of interest to this work.

## Authors’ Contributions

Junyi Dong and Meimei Yu contributed equally to this work.

## Acknowledgments

This work was supported by the National Natural Science Foundation of China (No. 81671646).

## References

[1] D. Choi, D. Na, H. Byun et al., “Salivary gland tumors: evaluation with two-phase helical CT,” Radiology, vol. 214, no. 1, pp. 231–236, 2000.

[2] Y. Tsushima, M. Matsumoto, and K. Endo, “Parotid and parapharyngeal tumours: tissue characterization with dynamic magnetic resonance imaging,” The British Journal of Radiology, vol. 67, no. 796, pp. 342–345, 1994.

[3] M. Hasselblatt, K. Nolte, and W. Paulus, “Angiomatous meningioma: a clinicopathologic study of 38 cases,” The American Journal of Surgical Pathology, vol. 28, no. 3, pp. 390–393, 2004.

[4] P. Lambin, E. Rios-Velazquez, R. Leijenaar et al., “Radiomics: extracting more information from medical images using advanced feature analysis,” European Journal of Cancer, vol. 48, no. 4, pp. 441–446, 2012.

[5] G. Yang, T. L. Jones, T. R. Barrick, and F. A. Howe, “Discrimination between glioblastoma multiforme and solitary metastasis using morphological features derived from thep:qtensor decomposition of difusion tensor imaging,” NMR in Biomedicine, vol. 27, no. 9, pp. 1103–1111, 2014.

[6] G. Yang, T. L. Jones, F. A. Howe, and T. R. Barrick, “Morphometric model for discrimination between glioblastoma multiforme and solitary metastasis using three-dimensional shape analysis,” Magnetic Resonance in Medicine, vol. 75, no. 6, pp. 2505–2516, 2016.

[7] X. Li, Y. Miao, L. Han et al., “Meningioma grading using conventional MRI histogram analysis based on 3D tumor measurement,” European Journal of Radiology, vol. 110, pp. 45– 53, 2019.

[8] R. Rahman, A. Hamdan, R. Zweifler et al., “Histogram analysis of apparent difusion coeficient within enhancing and nonenhancing tumor volumes in recurrent glioblastoma patients treated with bevacizumab,” Journal of Neuro-Oncology, vol. 119, no. 1, pp. 149–158, 2014.

[9] Y. Choi, S. S. Ahn, D. W. Kim et al., “Incremental prognostic value of ADC histogram analysis over MGMT promoter methylation status in patients with glioblastoma,” Radiology, vol. 281, no. 1, pp. 175–184, 2016.

[10] A. Zolal, T. Juratli, J. Linn et al., “Enhancing tumor apparent difusion coeficient histogram skewness stratifies the postoperative survival in recurrent glioblastoma multiforme patients undergoing salvage surgery,” Journal of Neuro-Oncology, vol. 127, no. 3, pp. 551–557, 2016.

[11] T. Kanazawa, Y. Minami, M. Jinzaki, M. Toda, K. Yoshida, and H. Sasaki, “Preoperative prediction of solitary fibrous tumor/- hemangiopericytoma and angiomatous meningioma using magnetic resonance imaging texture analysis,” World Neurosurgery, vol. 120, pp. e1208–e1216, 2018.

[12] H. Dong, G. Yang, F. Liu, Y. Mo, and Y. Guo, “Automatic brain tumor detection and segmentation using U-net based fully convolutional networks,” in Medical Image Understanding and Analysis. MIUA 2017, Communications in Computer and Information Science, M. Valdés Hernández and V. Gonzá- lez-Castro, Eds., pp. 506–517, Springer, Cham, 2017.

[13] M. Soltaninejad, G. Yang, T. Lambrou et al., “Supervised learning based multimodal MRI brain tumour segmentation using texture features from supervoxels,” Computer Methods and Programs in Biomedicine, vol. 157, pp. 69–84, 2018.

[14] Y. Chen, T.-w. Chen, C.-q. Wu et al., “Radiomics model of contrast-enhanced computed tomography for predicting the recurrence of acute pancreatitis,” European Radiology, vol. 29, no. 8, pp. 4408–4417, 2019.

[15] D. Kang, J. E. Park, Y.-H. Kim et al., “Difusion radiomics as a diagnostic model for atypical manifestation of primary central nervous system lymphoma: development and multicenter external validation,” Neuro-Oncology, vol. 20, no. 9, pp. 1251–1261, 2018.

[16] S. Chen, S. Feng, J. Wei et al., “Pretreatment prediction of immunoscore in hepatocellular cancer: a radiomics-based clinical model based on Gd-EOB-DTPA-enhanced MRI imaging,” European Radiology, vol. 29, no. 8, pp. 4177–4187, 2019.

[17] K. I. Ly and E. R. Gerstner, “The role of advanced brain tumor imaging in the care of patients with central nervous system malignancies,” Current Treatment Options in Oncology, vol. 19, no. 8, p. 40, 2018.

[18] Q. Tian, L.-F. Yan, X. Zhang et al., “Radiomics strategy for glioma grading using texture features from multiparametric MRI,” Journal of Magnetic Resonance Imaging, vol. 48, no. 6, pp. 1518–1528, 2018.

[19] P. A. T. Baltzer, M. Dietzel, and W. A. Kaiser, “Nonmass lesions in magnetic resonance imaging of the breast: additional T2-weighted images improve diagnostic accuracy,” Journal of

Computer Assisted Tomography, vol. 35, no. 3, pp. 361–366, 2011.

[20] Z. Li, Y. Mao, W. Huang et al., “Texture-based classification of diferent single liver lesion based on SPAIR T2W MRI images,” BMC Medical Imaging, vol. 17, no. 1, p. 42, 2017.

[21] S. Zhang, G. C.-Y. Chiang, R. S. Magge et al., “Texture analysis on conventional MRI images accurately predicts early malignant transformation of low-grade gliomas,” European Radiology, vol. 29, no. 6, pp. 2751–2759, 2019.

[22] I. Hassan, A. Kotrotsou, A. S. Bakhtiari et al., “Radiomic texture analysis mapping predicts areas of true functional MRI activity,” Scientific reports, vol. 6, no. 1, article 25295, 2016.

[23] H. J. W. L. Aerts, “The potential of radiomic-based phenotyping in precision medicine: a review,” JAMA Oncology, vol. 2, no. 12, pp. 1636–1642, 2016.