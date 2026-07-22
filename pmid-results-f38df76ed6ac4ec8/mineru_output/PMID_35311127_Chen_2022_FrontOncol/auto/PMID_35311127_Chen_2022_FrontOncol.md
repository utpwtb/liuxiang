![](images/ffaad7104fd85672eb070c5b8edecd5d2e8c7106999c3c6d6993339dacaf393a.jpg)

# Deep Learning Model for Intracranial Hemangiopericytoma and Meningioma Classification

Ziyan Chen<sup>1,2</sup>, Ningrong Ye<sup>1,2\*</sup>, Nian Jiang<sup>1,2</sup>, Qi Yang<sup>1,2</sup>, Siyi Wanggou<sup>1,2</sup> and Xuejun Li<sup>1,2\*</sup>

<sup>1</sup> Department of Neurosurgery, Xiangya Hospital, Central South University, Changsha, China, <sup>2</sup> Hunan International Scientific and Technological Cooperation Base of Brain Tumor Research, Xiangya Hospital, Central South University, Changsha, China

OPEN ACCESS

Edited by: Hailiang Tang, Fudan University, China

Reviewed by: Muhammad Usman Tariq, Abu Dhabi School of Management, United Arab Emirates Sri Andreani Utomo, Airlangga University, Indonesia

\*Correspondence: Xuejun Li lxjneuro@csu.edu.cn Ningrong Ye yeningrong0@163.com

This article was submitted to Neuro-Oncology and Neurosurgical Oncology, a section of the journa Frontiers in Oncology

Received: 20 December 2021   
Accepted: 31 January 2022   
Published: 03 March 2022

## Citation:

Chen Z, Ye N, Jiang N, Yang Q, Wanggou S and Li X (2022) Deep Learning Model for Intracranial Hemangiopericytoma and Meningioma Classification. Front. Oncol. 12:839567. doi: 10.3389/fonc.2022.839567

Background: Intracranial hemangiopericytoma/solitary fibrous tumor (SFT/HPC) is a rare type of neoplasm containing malignancies of infiltration, peritumoral edema, bleeding, or bone destruction. However, SFT/HPC has similar radiological characteristics as meningioma, which had different clinical managements and outcomes. This study aims to discriminate SFT/HPC and meningioma via deep learning approaches based on routine preoperative MRI.

Methods: We enrolled 236 patients with histopathological diagnosis of SFT/HPC (n = 144) and meningioma (n = 122) from 2010 to 2020 in Xiangya Hospital. Radiological features were extracted manually, and a radiological diagnostic model was applied for classification. And a deep learning pretrained model ResNet-50 was adapted to train T1- contrast images for predicting tumor class. Deep learning model attention mechanism was visualized by class activation maps.

Results: Our study reports that SFT/HPC was found to have more invasion to venous sinus $( \wp \ = \ 0 . 0 0 1 )$ , more cystic components (p < 0.001), and more heterogeneous enhancement patterns (p < 0.001). Deep learning model achieved a high classification accuracy of 0.889 with receiver-operating characteristic curve area under the curve (AUC) of 0.91 in the validation set. Feature maps showed distinct clustering of SFT/HPC and meningioma in the training and test cohorts, respectively. And the attention of the deep learning model mainly focused on the tumor bulks that represented the solid texture features of both tumors for discrimination.

Keywords: hemangiopericytoma, meningioma, magnetic resonance imaging, deep learning, classification

## INTRODUCTION

Intracranial hemangiopericytoma (HPC) is a rare type of neoplasm developing from meningeal mesenchyme around vessels. Considering the overlapping molecular characteristics (1–3), the 2016 World Health Organization (WHO) classification of tumors of the central nervous system (CNS) combined HPC and solitary fibrous tumor (SFT) into one term SFT/HPC and assigned three grades within the entity (4). As such, this low proportion of intracranial tumors has a high risk of recurrence and systemic metastasis (5–7). Once diagnosed, SFT/ HPC must be treated aggressively with a more detailed surgical treatment followed by radiotherapy and chemotherapy due to its malignancy of infiltration, peritumoral edema, bleeding, and bone destruction (8–11). However, it might be difficult to discriminate SFT/HPC from meningioma because of the different incidences but similar characteristics on clinical and radiological manifestations (Supplementary Figure S1) (12). On the contrary, not all meningiomas need to be treated aggressively. Therefore, precise distinction between SFT/HPCs and meningiomas are essential before surgery or therapy.

Previous studies have revealed that MRI-based imaging may contribute to the diagnosis of SFT/HPC (13–15). Radiologically, SFT/HPCs exhibit more aggressive behaviors like necrosis and bone erosions and heterogenous enhancement (16). And preoperative multimodal MRI images could supply sufficient information on tumor location, size, and peritumoral tissues for surgical planning. Previous quantitative analysis provides effective markers such as apparent diffusion coefficient (ADC) values in diffusion-weighted imaging (DWI) and the degree of intratumoral susceptibility signal intensity (ITSS) in susceptibility weight imaging (SWI) (14, 15, 17). However, SFT/HPC has a very low incidence, so that physicians might neglect the prescription of multimodal imaging. And these multimodal images are not always obtainable due to the machine-hour shortage and patients economic condition in many developing countries. Preoperative classification by routine MRI images is urgently needed.

Artificial intelligence approaches for routine MRI images have been proven to be efficient ways to achieve semantic segmentation of lesions and extraction of multidimensional information (18–20). State-of-the-art deep learning architectures such as convolutional neural network (CNN) have powerful performance in brain tumor classification, objection, and segmentation (21–23). And another advantage is to implement transfer learning that uses large pretrained model weights and fine-tunes the classification layers to obtain higher accuracy with few data.

In this study, we retrospectively collected data from patients from Xiangya Hospital with histopathologically confirmed SFT/ HPCs and meningiomas. The aim was to adopt a pretrained deep learning neural network model ResNet-50 (24). By implementing the deep learning algorithms through single-modal conventional MRI images, our model achieved a high accuracy of preoperative diagnosis of SFT/HPCs and meningiomas. Hence, it can assist in surgical planning and treatment after the operation.

## MATERIALS AND METHODS

## Clinical Cohort and Data Acquisition

In our retrospectively study, a total of 236 patients with MRI data were enrolled in Xiangya Hospital from 2010 to 2020, with their clinical and pathological data collected from the Electronic Medical Record System. Considering that meningioma is way more common in our center, we selected similar numbers of patients to prevent model overfitting. Among them, 114 cases were pathologically diagnosed with SFT/HPC and 122 cases were pathologically diagnosed with meningioma. Exclusion criteria included previous relevant treatment history or recurring cases; patients without MRI images in our hospital or poor image qualities (Figure 1). Brain MRI was performed as part of routine clinical care on scanners from various manufacturers with different magnetic field strengths (Table 1) and acquisition parameters. This study was approved by the institutional review board of our hospital.

## Imaging Preprocessing

For each patient, presegmentation image registration was performed with T1, T2, T1-weighted contrast-enhanced (T1C), and T2-weighted fluid-attenuated inversion recovery (FLAIR) images. Affine images were coregistered into the same geometric space using the Elastic toolbox (25). Voxels of different sets of images were resliced into an average size of 0.52 mm × 0.52 mm × 4.74 mm. All the sequences of images were used for the segmentation of tumors, peritumoral edemas, and cysts. ITK-SNAP, an open-source 3D image analysis software (26), was implemented for delineating tumor boundaries in a semiautomated fashion on a slice-by-slice basis. All regions of interest (ROIs) containing the main disease components were manually delineated on each MRI image by two neuroradiologists (NY and NJ) who had 5 and 10 years of combined experience in neurosurgery and brain tumor imaging, respectively. They were blinded to the patients’ medical information.

We evaluated the interobserver (reader 1 vs. reader 2) and intraobserver (reader 1 twice) reproducibility of lesion labeling by calculating the interclass and intraclass correlation coefficients (ICCs). For interobserver reproducibility, reader 1 and reader 2 segmented the lesions independently and they were blinded to each other’s segmentations. In addition, and for intraobserver reproducibility, reader 1 repeated the segmentation procedure within 1 week of the first analysis. Generally, ICC >0.80 indicated a good agreement for segmentation.

Simultaneously, we extracted the radiological factors including tumor boundary, bone erosion, dural sign, T1C enhancement patterns, venous sinus invasion, cystic components, and peritumoral edema. And we adapted a logistic regression to train a radiological diagnostic model for classification.

## Deep Learning Training and Validation

ResNet-50 pretrained model was adapted to train the classification model, and we selected the center slice for each lesion to build our datasets. To fit the pretrained initial weights of 3 color channels, we applied the Jet colormap to convert the gray-level images into RGB images, then data augmentation was performed to prevent overfitting and extend the datasets. Concretely, 5 data augmentation approaches were used by TorchIO (27) including random flip random noise, random motion, random blur, and random ghosting. Finally, all images were normalized and recropped to 3 × 224 × 224 initial input size as expected by the model and divided into batches by batch size 16 for more efficient training (Figure 2). In this study, we compared different sequences including T1, T1C, and T2 and found superior model performance with a single T1C. Thus, we only used T1C and chose the center image of ROI in axial slice as input data. Given that T1C-based MRIs are commonplace among clinical protocols for patients with SFT/HPC or meningioma, our model would be broadly applicable.

![](images/4923e47c76c99e7ebcd2896e5bbd84e4f36e1dbb88446e31be53369a39b2c3ec.jpg)  
FIGURE 1 | Flowchart of the whole study.

We trained our model on an Ubuntu 18.04 computer with 1 Intel Core i9-7940 CPU using an NVIDIA GTX 1080Ti 11GB GPU, with 256 GB available system RAM. Training in all categories was run for 300 epochs by an SGD optimizer with momentum 0.9 and weight decay 4e-5 and cross entropy loss function. To fine-tune the pretrained model, we froze the convolutional layers and retrained the final fully connected classification layer. Learning rate was initially set as 2e-5 in the frozen layers and 1e-5 in the classification layer and utilized a decay rate of 0.9 for each of the 4 steps until the model reached convergence. In this study, we split our data into training set and validation set according to a 4:1 ratio (training cohort = 189, validation cohort = 47).

TABLE 1 | Clinical scanners used in the study.
<table><tr><td></td><td>SFT/HPC (n = 114)</td><td>Meningioma (n = 122)</td><td>p-value</td></tr><tr><td>All manufacturers</td><td></td><td></td><td>0.451</td></tr><tr><td>Total at 1.5T</td><td>81</td><td>68</td><td></td></tr><tr><td>Total at 3T</td><td>33</td><td>36</td><td></td></tr><tr><td>3.0T Scanners</td><td></td><td></td><td>0.847</td></tr><tr><td>SIEMENS</td><td>5</td><td>5</td><td></td></tr><tr><td>GE Medical Systems</td><td>28</td><td>31</td><td></td></tr><tr><td>1.5T Scanners</td><td></td><td></td><td>0.925</td></tr><tr><td>SIEMENS</td><td>53</td><td>58</td><td></td></tr><tr><td>TOSHIBA</td><td>18</td><td>19</td><td></td></tr><tr><td>Alltech Medical Systems</td><td>10</td><td>9</td><td></td></tr></table>

HPC, hemangiopericytoma; SFT, solitary fibrous tumor.

## Feature Analysis

We applied classification activation maps (CAMs) to visualize network attention. Internal mechanisms of deep learning algorithms have often been referred to as a “black box.” Implementation of CAMs could improve transparency and understand the operations and attentions of the model. We applied Smooth Grad-CAM++ (28) that uses the gradients of the target concepts to produce a coarse localization heatmap highlighting the important regions in images for predicting the concept for model visualization. Specifically, in any class c, Grad-CAM firstly computed the gradient of the score y<sup>c</sup> before softmax with respect to feature maps $A ^ { k } ,$ then random samples in a neighborhood of inputs are taken to smooth the feature maps, and gradients flow back to obtain the importance weights from $A ^ { k } .$ To produce Smooth Grad-CAM++, we calculated the gradient of the ground truth with respect to the last layer before classification and used the pytorch-grad-cam github repository (https://github.com/jacobgil/pytorch-grad-cam). And we calculated the distance from the activation center to the center or edge of the tumor to compare the difference of the tumor recognition patterns.

![](images/255c250fc92f2f4405a21f82a3ba9bc23ec8bd18e3fe1321ab2b79d9974919cf.jpg)  
FIGURE 2 | Image preprocessing and model training. Regions of interest (ROIs) were extracted from the aligned images, and the jet colormap was applied to grayscale MRI images, followed by the use of 5 image augmentation techniques (A). After preprocessing, input image size was reshaped to 3 × 224 × 224. ResNet-50 convolutional layers were frozen, and the last classification layers were retrained for solitary fibrous tumor/hemangiopericytoma (SFT/HPC) and meningioma discrimination (B).

We also extracted feature maps of the last layer before classification in the ResNet model and analyzed them by an unsupervised algorithm t-distributed stochastic neighbor embedding (t-SNE). This showed similarity between data points to joint probabilities and reduce the number of dimensions of image features depending on the non-linear function. And t-SNE was also applied to visualize highdimensional radiological factors.

## Statistical Analysis

We used Student t and $\chi ^ { 2 }$ tests to evaluate differences in patient demographics between data split. Deep learning model performance was also assessed using positive predictive value (PPV), negative predictive value (NPV), sensitivity, specificity, f1- score, receiver-operating characteristic curve area under the curve (AUC), and average precision (AP) score. And $\textstyle P \ < \ 0 . 0 5$ was considered statistically significant. All statistical analysis and visualization were performed using scikit-learn, numpy, pandas, matplotlib, scipy, statsmodels, and seaborn libraries in Python 3.8.0.

## RESULTS

## Demographics and Radiological Characteristics

A total of 236 cases were enrolled in this study (Table 2), of which 114 cases were pathologically diagnosed as SFT/HPCs and 122 cases were pathologically diagnosed as meningiomas. There were no significant differences between the two groups in terms ofgender $( \mathtt { p } = 0 . 7 7 0 )$ and age $( \mathtt { p } = 0 . 1 6 3 )$ . Almost half the cases of both tumors occurred in the convexity, including cerebrum and cerebellum. Yet, 50 cases of meningiomas were located at the skull base compared to 32 cases ofHPCs. For radiological factors, most cases showed clear tumor boundary without bone erosion. Meningiomas displayed more dural tail sign, while only 9.3% of SFT/HPCs displayed the dural tail sign. However, SFT/HPC lesions showed more invasion to venous sinus $( \mathtt { p } = 0 . 0 0 1 )$ and more cystic components $( \mathrm { p } ~ < ~ 0 . 0 0 1 )$ . A heterogeneous enhancement pattern was observed in 79.6% of all SFT/HPCs and in 64.7% of all meningiomas with significant differences (p <

A  
![](images/1834990eef8b10fefeb60b59b566147c5cb173529e1968c59680e63fe1b521ad.jpg)

B  
![](images/ee765f9842c77428d5ef1a93755ef3fd8202347ac2c8818f5e011aabaafd02b2.jpg)

C  
![](images/2f0639aeef4b0bafc6b080a1c5bfa8f722ed7f76c2fc0a7d0db4910ca2077259.jpg)

D  
![](images/17c054c720c01b3171b70032029177fbf29f787bfd4693ab8ee5853264801ea8.jpg)  
FIGURE 3 | Deep learning training and validation. We trained 300 epochs and training and validation loss reached convergence at around 100 epochs. (A, B) showed loss curve of the transfer model in the training set and validation set, respectively. (C, D) showed the accuracy curve of the transfer model in the training set and validation set, respectively.

0.001). No significant differences in bone erosion $( \mathtt { p } = 0 . 3 9 )$ and peritumoral edema $( \mathtt { p } = 0 . 3 6 1 )$ were present.

## Diagnostic Performance of Radiological Features and Deep Learning Model

As shown in Figure 3, the transfer learning model reached a stable convergence at around 100 steps of training. After a model convergence, we got an average loss of $0 . 4 0 0 \pm 0 . 0 4 0$ [mean ± standard deviation (SD)] and an accuracy of 0.889 ± 0.024 in the validation set. The deep learning model reached satisfactory AUCs (Figures 4A C) of 0.92 and 0.91 in the training and validation cohorts, respectively. In comparison, applying these radiological features (tumor boundary, bone erosion, dural sign, T1C enhancement patterns, venous sinus invasion, cystic components, and peritumoral edema) for differentiating SFT/ HPC from meningiomas in our study only reached AUCs (Figures 4B D) of 0.74 and 0.78 in the training and validation cohorts, respectively. And for the validation set, quantitative metrics were calculated and shown in Table 3. The model achieved higher NPV (100% for SFT/HPC and 86.00% for meningioma) and sensitivity (100% for SFT/HPC and 84.21% for meningioma) for SFT/HPC compared to meningioma. And the model achieved higher PPV (85.71% for SFT/HPC and 100% for meningioma) and specificity (84.21% for SFT/HPC and 100% for meningioma) for meningioma compared to SFT/HPC. The f1-score for both tumors was similar (0.92 for SFT/HPC and 0.91 for meningioma). The AP value for SFT/HPC was 0.92 and for meningioma was 0.86.

TABLE 2 | Demographic table.
<table><tr><td></td><td>SFT/HPC (n = 114)</td><td>Meningioma (n = 122)</td><td>Total (n = 236)</td><td>p-value</td></tr><tr><td>Age (years)</td><td>42.72 ± 14.87</td><td>45.13 ± 11.64</td><td>43.97 ± 13.32</td><td>0.167</td></tr><tr><td>Female (n, %)</td><td>52 (45.6%)</td><td>59 (48.3%)</td><td>111 (47.0%)</td><td>0.77</td></tr><tr><td>Location</td><td></td><td></td><td></td><td>0.024</td></tr><tr><td>Convexity</td><td>74</td><td>58</td><td>132</td><td></td></tr><tr><td>Skull base</td><td>40</td><td>50</td><td>90</td><td></td></tr><tr><td>Falx</td><td>5</td><td>11</td><td>16</td><td></td></tr><tr><td>Intraventricular</td><td>5</td><td>3</td><td>8</td><td></td></tr><tr><td>Boundary Clear (n, %)</td><td>89 (78.1%)</td><td>108 (88.5%)</td><td>197 (83.5%)</td><td>0.05</td></tr><tr><td>Bone Erosion (n, %)</td><td>12 (10.5%)</td><td>8 (6.6%)</td><td>20 (8.5%)</td><td>0.39</td></tr><tr><td>Dural Tail (n, %)</td><td>10 (8.8%)</td><td>41 (33.6%)</td><td>51 (21.6%)</td><td>&lt;0.001</td></tr><tr><td>Enhancement</td><td>n = 109</td><td>n = 119</td><td></td><td>0.011</td></tr><tr><td>homogeneous</td><td>21</td><td>42</td><td>63</td><td></td></tr><tr><td>heterogeneous</td><td>88</td><td>77</td><td>165</td><td></td></tr><tr><td>Venous sinus invasion (n, %)</td><td>49 (43.0%)</td><td>28 (23.0%)</td><td>77 (32.6%)</td><td>0.001</td></tr><tr><td>Peritumoral edema (n, %)</td><td>41 (36.0%)</td><td>52 (42.6%)</td><td>93 (39.4%)</td><td>0.361</td></tr><tr><td>Cystic component (n, %)</td><td>26 (22.8%)</td><td>6 (4.9%)</td><td>35 (14.8%)</td><td>&lt;0.001</td></tr></table>

HPC, hemangiopericytoma; SFT, solitary fibrous tumor.

A  
![](images/bb32a0251a63cec24a9556022733c0320458840c2009e00047f814261acfbefd.jpg)

B  
![](images/078a6a734f54ca26e3758a1d47f3be87241c7a7debdc8352c002fae3b0900c02.jpg)

C  
![](images/2b37ee33caa7d37505f8b2acbeb5596c0825aef4dac381840739e85ac41306af.jpg)

D  
![](images/e08a71d82aad9e90a7bd80dfcb105f9475f866f956f3fb4e8ffd8cd6e8c28441.jpg)  
FIGURE 4 | Model evaluation. (A) Receiver-operating characteristic (ROC) curve of the transfer model in the training set with receiver-operating characteristic curve area under the curve (AUC) of 0.92. (B) ROC curve of the radiological feature classification model in the training set with AUC of 0.74. (C) ROC curve of the transfer model in the validation set with AUC of 0.91. (D) ROC curve of the radiological feature classification model in the validation set with AUC of 0.78.

## Analysis of Feature Maps in Convolutional Layers

The feature maps we extracted represent the average pooling layer before the classification layer. Furthermore, results from the t-SNE show a distinct clustering of SFT/HPC and meningioma in the training and test cohorts (Figures 5A C). However, t-SNE of patients based on radiological features did not show an obvious cluster tendency of the two kinds of tumor (Fi 5B D). By implementing Smooth Grad-CAM ++, we identified the regions within the image that mostly contributed to the prediction model (Figure 6C). The warm tones in the heatmap in the vicinity of the tumor show attention regions of the model. We found that for truly predicted groups, network attention overlapped with the tumor areas for SFT/HPC and meningioma. For incorrectly predicted groups, the attention regions of the model were deviated from the tumor bulks. And we calculated the distance from the attention focal point to the tumor bulk and found no significant differences between the SFT/HPC and meningioma for the ground truth group $( p = 0 . 1 2 4 )$ (Figure 6A, left) and the true predicted group $( p = 0 . 1 2 5 )$ (Figure 6A, right). Also, no significant differences in the distance were found from the focal points (when outside of the tumor) to the outer edge of the tumor for the truly predicted group $( p ~ = ~ 0 . 4 3 2 )$ (Figure 6B, right). But for the ground truth group, SFT/ HPC showed a little bit higher distance from the focal points to the outer edge of the tumor $( p = 0 . 0 3 )$ (Figure 6B, left). The results suggested tumor bulks of both tumors are the attention areas for the model.

TABLE 3 | Quantitative results for the validation set.
<table><tr><td></td><td>PPV</td><td>NPV</td><td>Sensitivity</td><td>Specificity</td><td>F1-score</td><td>AUC</td><td>AP</td></tr><tr><td>SFT/HPC</td><td>85.71%</td><td>100%</td><td>100%</td><td>84.21%</td><td>0.92</td><td>0.91</td><td>0.92</td></tr><tr><td>Meningioma</td><td>100%</td><td>86%</td><td>84.21%</td><td>100%</td><td>0.91</td><td>0.91</td><td>0.86</td></tr></table>

HPC, hemangiopericytoma; SFT, solitary fibrous tumor; PPV, positive predictive value; NPV, negative predictive value; AUC, receiver-operating characteristic curve area under the curve; AP score, average precision score.

## DISCUSSION

In our study, we established a neural network classification model to distinguish SFT/HPC from meningioma. State-of-theart deep learning architecture based on pretrained ResNet-50 was adapted on single T1C sequence images, and it achieved a high prediction accuracy of 0.899 with AUCs of 0.92 and 0.91 in the training and validation sets. Extracting the feature maps and applying unsupervised learning also showed good performance of image feature training. Our results suggest a promising approach for automated discriminating these two types of tumors.

Intracranial SFT/HPC is a rare tumor with a diagnostic age of 35–50 years and a similar male-to-female ratio (5, 29, 30).

Consistent with previous studies, our study reports that SFT/ HPC and meningioma occur on similar average age and gender ratios, and we also reported a similar location distribution in convexity and skull base. Using demographic features to diagnose SFT/HPC was difficult, so physicians relied on the preoperative radiological factors to make decisions. Specifically, firstly, the “dural tail” sign, described as the thickness of the dura adjacent and traditionally considered as a specific sign (31), was significantly different in SFT/HPC and meningioma. Thus, its appearance points toward diagnosing meningioma. Secondly, intracranial SFT/HPC has a rich blood supply, leading to marked heterogeneous enhancement detected in most cases, which may be explained by pathological characteristics (13, 32, 33). Thirdly, HPC is more aggressive and tends to have more sinus invasions,

A  
![](images/2d0da8bcd583cbcf7afaf2eaf9855d6856e77e783fc5818c1f523b2f898fd05a.jpg)

B  
![](images/9bdf42eaa8ac226e21f2971428ecd70db9b856d88fb8d601b1c8bee4eef7feb6.jpg)

C  
![](images/609e5c692566a7605b8bf996a7bf8b443b0db247673673653fc18c7947a32b60.jpg)

D  
![](images/4f58d5e506990032b5ce1908730d87a9d6a8904d5e7a3a384fc0398fde1c47eb.jpg)  
FIGURE 5 | Visualization of feature maps. Features extracted by transfer model and visualized by t-distributed stochastic neighbor embedding (t-SNE) showed distinct clustering in the training set (A) and validation set (C), respectively. Features extracted by radiological feature classification model and visualized by t-SNE showed non-distinct clustering in the training set (B) and validation set (D), respectively.

A Distacne from the model focal point to the tumor bulk center  
Distacne from the model focal point to the tumor edge  
![](images/1ea41c8a12c03ec76bb5a1f1ad14caa154131fe5563d4ded53fe4accdb193edb.jpg)  
FIGURE 6 | Classification activation maps. (A) Distance from the model’s focal point to the tumor bulk in the ground truth group (left) and truly predicted (right) group, respectively. Wilcoxon rank test, \*p < 0.05. (B) Distance from the model’s focal point (outside the tumor) to the tumor edge in the ground truth group (left) and truly predicted (right) group, respectively. Wilcoxon rank test, \*p < 0.05. (C) Coarse attention maps generated using Smooth Grad-CAM++ for correctly (upper row) and incorrectly (lower row) solitary fibrous tumor/hemangiopericytoma (SFT/HPC) and meningioma classification. For each pair, the postcontrast T1-weighted scan and the Smooth Grad-CAM++ attention maps (overlaid on scan) have been shown in the cropped images. In activation maps, warmer and colder colors represent high and low contribution of pixels toward a correct prediction, respectively. ns, no significance.

cysts components, and peritumoral edema (13, 34). Yet, our study reported no significant difference in edema. On the other hand, edema and cystic properties of the tumor indicate a high malignancy and the necessity of surgical resection. We also evaluated the classification performance by using radiological features. The results of the radiological diagnostic model in our study are not good; however, these features are quite important for a preliminary clinical impression to discriminate the tumors. Lastly, other studies (14, 15; 35, 36) examined DWI and SWI characteristics of these two tumors. These studies reported higher ADC values in SFT/HPC due to its redundant vascular spaces and increased perfusion. And mean ADC values in peritumoral edema in SFT/HPC were lower. It may be speculated that the rapid growth and infiltration into adjacent normal tissue caused the edema and lower ADC values (36).

Recent advances in deep learning-assisted approaches have been explored, extracting more quantitative information from limited data. In 2019, Li etal. (36) investigated the classification of the two tumors by a radiomics approach on texture analysis. They reported an accuracy of 77.3% and 87.5% based on DWI and T1 images. However, the small sample size and lack of validation set limited the confidence of their results. Wei et al.

(20) developed a clinic-radiomics diagnostic approach called Intracranial hemangiopericytoma (IHPC) and Meningioma Diagnostic Tool (HMDT). It achieved an AUC performance of 0.941 in classification of intracranial HPC and meningioma. And Dong et al. (37) also proposed similar radiomics classification methods. Compared to our model, radiomics semantic feature extraction and machine learning classification were independent and might be biased by different feature extraction and model classification approaches and researchers. And it mainly relied on feature fusion of multimodal MRI images, which limited the application in practice. Thus, our study proposed a transfer model that could combine feature extraction and prediction based on only single-modal images with a strong performance and it could accomplish an end-to-end deployment. In our training strategies, we also compared the T1 and T2 sequences with T1C, but they did not reach quite good performance. SFT/ HPC and meningioma often showed enhancement in T1C, which could appear different with normal brain tissue in signal intensity. This may help the neural network to recognize the tumor patterns. T2 sequences may provide more information about peritumoral edema. However, edema surrounding tumors showed similar signals with tumors that made the boundary hard to identify. On the other hand, we lack some T2 or FLAIR scanning images because those patients could have scanned in other hospitals or only have poor image qualities, and approximative edema pattern of SFT/HPC and meningioma also increased the difficulty of classification. Thus, our singlemodal model has wider implications in clinical work especially in primary hospitals, and it is easy to integrate the imaging systems.

By implementing CAMs, the attention area of the model suggested that the tumor bulk regions are quite essential for recognition. In other words, the tumor enhancement patterns play a critical role in model classification. And pseudo color reflection in our preprocessing steps also was useful for training by modifying the image contrasts. The results suggested that we should specifically focus on the enhancement regions and compare the characteristics of contrast differences. Texture features caused by abundant blood supply and necrosis in the tumor bulks made the heterogeneous enhancement patterns. Visualizing the model activation areas could assist us to pay more attention to these regions when suspecting a tumor of SFT/ HPC. In addition, postcontrast images that we used are more trustworthy for clinical explanation and model understanding in clinical practice.

Our study illustrates a classification model with an improved performance. Yet, there are several limitations in our study. First of all, only patients in one particular hospital were enrolled in the study. Hence, to better extend the robustness of the model, external validation datasets need to be applied to test the model reliability. Second, DWI and SWI and even functional MRI are reliable to predict tumor types that we need to explore and excavate in future studies. Third, both kinds of tumors have distinct subgroups that require different management strategies and prognoses. Our model only reached a generalized classification. More data such as age, gender, and laboratory tests need to be combined for a more precise prediction. Lastly, considering that tumor bulk is very important for both tumor recognition, further biological and molecular characteristics would be investigated in the future.

## CONCLUSIONS

We proposed a deep learning model to classify preoperative MRI of SFT/HPC and meningioma based on single T1C modal MRI images. Our model shows high performance to distinguish the two tumor types with an average accuracy of 0.899 and AUC of 0.91 in the validation set. The tumor bulks that represent the

## REFERENCES

1. Schweizer L, Koelsche C, Sahm F, Piro RM, Capper D, Reuss DE, et al. Meningeal Hemangiopericytoma and Solitary Fibrous Tumors Carry the NAB2-STAT6 Fusion and can be Diagnosed by Nuclear Expression of STAT6 Protein. Acta Neuropathol (2013) 125(5):651–8 doi: 10.1007/ s00401-013-1117-6

2. Barthelmess S, Geddert H, Boltze C, Moskalev EA, Bieg M, Sirbu H, et al. Solitary Fibrous Tumors/Hemangiopericytomas With Different Variants of the NAB2-STAT6 Gene Fusion are Characterized by Specific Histomorphology and

solid texture features of both tumors are essential for model discrimination. Hence, our study paves the way toward an improved clinical diagnosis and management of these tumor diseases.

## DATA AVAILABILITY STATEMENT

The data analyzed in this study are subject to the following licenses/restrictions: The data were collected from our hospital that contain the privacy of patients. Requests to access these datasets should be directed to lxjneuro@csu.edu.cn.

## ETHICS STATEMENT

The studies involving human participants were reviewed and approved by the Ethics Committee of the Xiangya Hospital, Central South University. Written informed consent to participate in this study was provided by the participants’ legal guardian/next of kin.

## AUTHOR CONTRIBUTIONS

XL and NY designed this study, NY, ZC, QY performed the analysis, ZC wrote the manuscript, NY, NJ, SW finished the segmentation of all MRI images, ZC, NY, QY contributed in acquisition of the data used in this study. All authors read and approved the final manuscript.

## FUNDING

This work was supported by the National Natural Science Foundation of China (for XL, Grant No. 81770781 and No. 81472594) and the Natural Science Foundation of Hunan Province of China (for SW, Grant No. 2019JJ50978).

## SUPPLEMENTARY MATERIAL

The Supplementary Material for this article can be found online at: https://www.frontiersin.org/articles/10.3389/fonc.2022.839567/ full#supplementary-material

Distinct Clinicopathological Features. Am J Pathol (2014) 184(4):1209–18. doi: 10.1016/j.ajpath.2013.12.016

3. Fritchie K, Jensch K, Moskalev EA, Caron A, Jenkins S, Link M, et al. The Impact ofHistopathology and NAB2-STAT6 Fusion Subtype in Classification and Grading of Meningeal Solitary Fibrous Tumor/Hemangiopericytoma. Acta Neuropathol (2019) 137(2):307–19. doi: 10.1007/s00401-018-1952-6

4. Louis DN, Perry A, Reifenberger G, von Deimling A, Figarella-Branger D, Cavenee WK, et al. The 2016 World Health Organization Classification of Tumors of the Central Nervous System: A Summary. Acta Neuropathol (2016) 131(6):803–20. doi: 10.1007/s00401-016-1545-1

5. Giordan E, Marton E, Wennberg AM, Guerriero A, Canova G. A Review of Solitary Fibrous Tumor/Hemangiopericytoma Tumor and a Comparison of Risk Factors for Recurrence, Metastases, and Death Among Patients With Spinal and Intracranial Tumors. Neurosurg Rev (2021) 44(3):1299–312. doi: 10.1007/s10143-020-01335-x

6. Kinslow CJ, Bruce SS, Rae AI, Sheth SA, McKhann GM, Sisti MB, et al. Solitary-Fibrous Tumor/Hemangiopericytoma of the Central Nervous System: A Population-Based Study. J Neurooncol (2018) 138(1):173–82. doi: 10.1007/s11060-018-2787-7

7. Rutkowski MJ, Jian BJ, Bloch O, Chen C, Sughrue ME, Tihan T, et al. Intracranial Hemangiopericytoma: Clinical Experience and Treatment Considerations in a Modern Series of 40 Adult Patients. Cancer (2012) 118 (6):1628–36. doi: 10.1002/cncr.26411

8. Melone AG, D’Elia A, Santoro F, Salvati M, Delfini R, Cantore G, et al. Intracranial Hemangiopericytoma-Our Experience in 30 Years: A Series of 43 Cases and Review of the Literature. World Neurosurg (2014) 81(3-4):556–62. doi: 10.1016/j.wneu.2013.11.009

9. Kim BS, Kim Y, Kong DS, Nam DH, Lee JI, Suh YL, et al. Clinical Outcomes of Intracranial Solitary Fibrous Tumor and Hemangiopericytoma: Analysis According to the 2016 WHO Classification of Central Nervous System Tumors. J Neurosurg (2018) 129(6):1384–96. doi: 10.3171/2017.7.JNS171226

10. Wang K, Mei F, Wu S, Tan Z. Hemangiopericytoma: Incidence, Treatment, and Prognosis Analysis Based on SEER Database. BioMed Res Int (2020) 2020:2468320. doi: 10.1155/2020/2468320

11. Shin DW, Kim JH, Chong S, Song SW, Kim YH, Cho YH, et al. Intracranial Solitary Fibrous Tumor/Hemangiopericytoma: Tumor Reclassification and Assessment of Treatment Outcome via the 2016 WHO Classification. J Neurooncol (2021) 154:171–8. doi: 10.1007/s11060-021-03733-7

12. Meng Y, Chaohu W, Yi L, Jun P, Songtao Q. Preoperative Radiologic Characters to Predict Hemangiopericytoma From Angiomatous Meningioma. Clin Neurol Neurosurg (2015) 138:78–82. doi: 10.1016/j.clineuro.2015.08.005

13. Zhou JL, Liu JL, Zhang J, Zhang M. Thirty-Nine Cases of Intracranial Hemangiopericytoma and Anaplastic Hemangiopericytoma: A Retrospective Review of MRI Features and Pathological Findings. Eur J Radiol (2012) 81(11):3504–10. doi: 10.1016/j.ejrad.2012.04.034

14. Shankar JJS, Hodgson L, Sinha N. Diffusion Weighted Imaging may Help Differentiate Intracranial Hemangiopericytoma From Meningioma. J Neuroradiol (2019) 46(4):263–7. doi: 10.1016/j.neurad.2018.11.002

15. Chen T, Jiang B, Zheng Y, She D, Zhang H, Xing Z, et al. Differentiating Intracranial Solitary Fibrous Tumor/Hemangiopericytoma From Meningioma Using Diffusion-Weighted Imaging and Susceptibility-Weighted Imaging. Neuroradiology (2020) 62(2):175–84. doi: 10.1007/s00234-019-02307-9

16. Liu L, Yin B, Geng DY, Li Y, Zhang BY, Peng WJ. Comparison of ADC Values of Intracranial Hemangiopericytomas and Angiomatous and Anaplastic Meningiomas. J Neuroradiol (2014) 41(3):188–94. doi: 10.1016/j.neurad.2013.07.002

17. He WL, Xiao X, Li XD, Guo YH, Guo LJ, Liu XM, et al. Whole-Tumor Histogram Analysis of Apparent Diffusion Coefficient in Differentiating Intracranial Solitary Fibrous Tumor/Hemangiopericytoma From Angiomatous Meningioma. Eur J Radiol (2019) 112:186–91. doi: 10.1016/j.ejrad.2019.01.023

18. Hosny A, Parmar C, Quackenbush J, Schwartz LH. And Hjwl Aerts. 2018. Artificial Intelligence in Radiology. Nat Rev Cancer (2018) 18(8):500–5105. doi: 10.1038/s41568-018-0016-5

19. Mazurowski MA, Buda M, Saha A, Bashir MR. Deep Learning in Radiology: An Overview of the Concepts and a Survey of the State of the Art With Focus on MRI. J Magn Reson Imaging (2019) 49(4):939–54. doi: 10.1002/jmri.26534

20. Wei J, Li L, Han Y, Gu D, Chen Q, Wang J, et al. Accurate Preoperative Distinction of Intracranial Hemangiopericytoma From Meningioma Using a Multihabitat and Multisequence-Based Radiomics Diagnostic Technique. Front Oncol (2020) 10:534. doi: 10.3389/fonc.2020.00534

21. Quon JL, Bala W, Chen LC, Wright J, Kim LH, Han M, et al. Deep Learning for Pediatric Posterior Fossa Tumor Detection and Classification: A Multi-Institutional Study. AJNR Am J Neuroradiol (2020) 41(9):1718–25. doi: 10.3174/ajnr.A6704

22. Muhammad K, Khan S, Ser JD, Albuquerque VHC. Deep Learning for Multigrade Brain Tumor Classification in Smart Healthcare Systems: A Prospective Survey. IEEE Trans Neural Netw Learn Syst (2021) 32(2):507– 22. doi: 10.1109/TNNLS.2020.2995800

23. Gauriau R, Bizzo BC, Kitamura FC, Landi Junior O, Ferraciolli SF, Macruz FBC, et al. A Deep Learning-Based Model for Detecting Abnormalities on Brain MR

Images for Triaging: Preliminary Results From a Multisite Experience. Radiol Artif Intell (2021) 3(4):e200184. doi: 10.1148/ryai.2021200184

24. He KM, Zhang XY, Ren SQ, Sun J. Deep Residual Learning for Image Recognition. 2016 IEEE Conf Comput Vision Pattern Recognit (Cvpr) (2016), 770–8. doi: 10.1109/Cvpr.2016.90

25. Chappelow J, Bloch BN, Rofsky N, Genega E, Lenkinski R, DeWolf W, et al. Elastic Registration of Multimodal Prostate MRI and Histology via Multiattribute Combined Mutual Information. Med Phys (2011) 38 (4):2005–18. doi: 10.1118/1.3560879

26. Yushkevich PA, Pashchinskiy A, Oguz I, Mohan S, Schmitt JE, Stein JM, et al. User-Guided Segmentation of Multi-Modality Medical Imaging Datasets With ITK-SNAP. Neuroinformatics (2019) 17(1):83–102. doi: 10.1007/s12021-018-9385-x

27. Pérez-Garcıa F, Sparks R, Ourselin S. TorchIO: A Python Library for Ef́ ficient Loading, Preprocessing, Augmentation and Patch-Based Sampling of Medical Images in Deep Learning. Comput Methods Programs Biomed (2021) 208:106236. doi: 10.1016/j.cmpb.2021.106236

28. Omeiza D, Speakman S, Cintas C, Weldermariam K. Smooth Grad-Cam++: An Enhanced Inference Level Visualization Technique for Deep Convolutional Neural Network Models. (2019). arXiv preprint arXiv:1908.01224.

29. Tian R, Hao S, Hou Z, Bian L, Zhang Y, Wu W, et al. Clinical Characteristics and Prognostic Analysis of Recurrent Hemangiopericytoma in the Central Nervous System: A Review of 46 Cases. J Neurooncol (2013) 115(1):53–9. doi: 10.1007/s11060-013-1193-4

30. Guthrie BL, Ebersold MJ, Scheithauer BW, Shaw EG. Meningeal Hemangiopericytoma: Histopathological Features, Treatment, and Long-Term Follow-Up of 44 Cases. Neurosurgery (1989) 25(4):514–22. doi: 10.1227/00006123-198910000-00003

31. Rokni-Yazdi H, Azmoudeh Ardalan F, Asadzandi Z, Sotoudeh H, Shakiba M, Adibi A, et al. Pathologic Significance of the Dural Tail Sign. Eur J Radiol (2009) 70(1):10–6. doi: 10.1016/j.ejrad.2008.01.010

32. Ma C, Xu F, Xiao YD, Paudel R, Sun Y, Xiao EH. Magnetic Resonance Imaging of Intracranial Hemangiopericytoma and Correlation With Pathological Findings. Oncol Lett (2014) 8(5):2140–4. doi: 10.3892/ol.2014.2503

33. Park BJ, Kim YI, Hong YK, Jeun SS, Lee KS, Lee YS. Clinical Analysis of Intracranial Hemangiopericytoma. J Korean Neurosurg Soc (2013) 54(4):309– 16. doi: 10.3340/jkns.2013.54.4.309

34. Mama N, Ben Abdallah A, Hasni I, Kadri K, Arifa N, Ladib M, et al. MR Imaging of Intracranial Hemangiopericytomas. J Neuroradiol (2014) 41 (5):296–306. doi: 10.1016/j.neurad.2013.10.007

35. Liu G, Chen ZY, Ma L, Lou X, Li SJ, Wang YL. Intracranial Hemangiopericytoma: MR Imaging Findings and Diagnostic Usefulness of Minimum ADC Values. J Magn Reson Imaging (2013) 38(5):1146–51. doi: 10.1002/jmri.24075

36. Li XX, Lu YP, Xiong J, Wang DD, She DJ, Kuai XP, et al. Presurgical Differentiation Between Malignant Haemangiopericytoma and Angiomatous Meningioma by a Radiomics Approach Based on Texture Analysis. J Neuroradiol (2019) 46(5):281–7. doi: 10.1016/j.neurad.2019.05.013

37. Dong JY, Yu MM, Miao YW, Shen HC, Sui Y, Liu YYQ, et al. Differential Diagnosis of Solitary Fibrous Tumor/Hemangiopericytoma and Angiomatous Meningioma Using Three-Dimensional Magnetic Resonance Imaging Texture Feature Model. BioMed Res Int (2020) 2020:5042356. doi: 10.1155/2020/5042356

Conflict of Interest The authors declare that the research was conducted in the absence of any commercial or financial relationships that could be construed as a potential conflict of interest.

Publisher’s Note: All claims expressed in this article are solely those of the authors and do not necessarily represent those of their affiliated organizations, or those of the publisher, the editors and the reviewers. Any product that may be evaluated in this article, or claim that may be made by its manufacturer, is not guaranteed or endorsed by the publisher.

Copyright © 2022 Chen, Ye, Jiang, Yang, Wanggou and Li. This is an open-access article distributed under the terms of the Creative Commons Attribution License (CC BY). The use, distribution or reproduction in otherforums is permitted, provided the original author(s) and the copyright owner(s) are credited and that the original publication in this journal is cited, in accordance with accepted academic practice. No use, distribution or reproduction is permitted which does not comply with these terms.