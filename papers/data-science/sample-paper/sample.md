---
syllabus: data-science
run: sample-paper
difficulty: sample
paper_number: 1
marks: not specified in the source
duration_hours: not specified in the source
modules_covered: 11
question_types: [long-answer, numerical]
source: 'Sample-paper model answers from DS_study_guide.html; question stems reconstructed from the numbered answers'
---
# Data Science — Sample Paper (with model answers)
**Sample paper · 2 long questions · complete model answers included**

| Instructions | |
|---|---|
| Source | The model answers come from the professor-shared study guide; question stems are reconstructed from the numbered answers. |
| Marks and duration | Not allocated in the source; attempt both questions under timed, exam-like conditions before opening the answers. |
| Answers | Complete model answers for every part are in the Answer Key at the end. |

---

## Section A — Digital banking fraud (classification, ID3, evaluation) (1 question)

**Q1.** A retail bank wants to flag digital-banking fraud. Historical transactions are labelled with the target *Is Fraud* (Yes/No). Available attributes: Transaction Amount, Device Type, Location Mismatch, Merchant Category, Hour of Day, Account Age (Months), Previous Chargebacks. After training, the model's results on 200 transactions are TP = 36, FN = 14, FP = 6, TN = 144 (actual fraud 50, actual genuine 150).

Answer the following:
1. What type of learning is this (supervised/unsupervised), and why?
2. Why is this a classification problem and not regression?
3. Identify the independent variables and the dependent variable.
4. Explain the steps of the ID3 algorithm for building the decision tree.
5. Explain the roles of entropy and information gain in ID3.
6. Which attribute should be the root: Location Mismatch or Hour of Day? Justify.
7. Construct the confusion matrix and compute accuracy, precision, recall and F1.
8. What is the ROC curve?
9. What is AUC, and how do you choose between Model A (AUC 0.94) and Model B (AUC 0.78)?

---

## Section B — Online grocery and meal-kit platform (clustering, association rules) (1 question)

**Q2.** An online grocery and meal-kit platform wants to understand its customers. Per customer it knows: order value, order frequency and the share of organic products in the basket. No labels exist.

Answer the following:
1. State suitable data-mining goals for this platform (two goals).
2. Is this supervised or unsupervised learning, and why?
3. What does clustering achieve for customer segmentation?
4. Contrast supervised and unsupervised learning with one example each.
5. List the steps of the K-means algorithm.
6. What does K = 4 mean, and what are the practical caveats of K-means?
7. How would you profile and name the discovered customer segments?
8. Contrast agglomerative and divisive hierarchical clustering.
9. Describe the agglomerative procedure and the role of the linkage criterion.
10. The platform also wants product-combination offers: which technique applies, and which measures express how strong a rule is?

---

## Answer Key

- **Q1.**

  **1. Supervised**: the historical data are labelled with the target *Is Fraud* (Yes/No); the model learns from labelled examples and predicts the label of new transactions.

  **2.** The target is a **discrete category** (fraud / not fraud), not a continuous number; the bank needs a class decision to trigger step-up authentication. Regression predicts a numeric value (e.g. fraud amount).

  **3.** **Independent variables:** Transaction Amount, Device Type, Location Mismatch, Merchant Category, Hour of Day, Account Age (Months), Previous Chargebacks. **Dependent variable:** Is Fraud.

  **4.** ID3: (i) compute entropy of the target; (ii) for each attribute compute the weighted entropy of its split; (iii) information gain = E(target) − weighted entropy; (iv) pick the highest-gain attribute as the root/decision node and branch on its values (numeric attributes such as Amount/Hour need discretising or thresholds); (v) branches with entropy 0 become leaves; (vi) recurse on impure branches with the remaining attributes until pure or attributes exhausted; top-down, greedy, no backtracking.

  **5.** Entropy $E=-\sum p_i\log_2p_i$ measures impurity (0 pure, 1 for 50/50 two-class). Information gain $=E(T)-E(T,X)$ is the reduction in entropy from splitting on X. At every node (including the root) ID3 computes the gain of each candidate attribute and splits on the one with the **maximum** gain, i.e. the one giving the purest children.

  **6.** Location Mismatch separates fraud from genuine transactions much better than Hour of Day: it becomes the **root** (most informative predictor), its branches are purer, the tree is shorter, and rules like "Mismatch = Yes → likely fraud" are interpretable; Hour of Day is less informative and appears lower in the tree or not at all. Validate on test data to avoid overfitting.

  **7.** Confusion matrix (Actual rows, Predicted columns): TP = 36, FN = 14, FP = 6, TN = 144, N = 200 (actual fraud 50, actual genuine 150).

  | Actual \ Predicted | Fraud: Yes | Fraud: No | Total |
  |---------------------|------------|-----------|-------|
  | Fraud: Yes          | 36 (TP)    | 14 (FN)   | 50    |
  | Fraud: No           | 6 (FP)     | 144 (TN)  | 150   |

  - Accuracy $=\frac{TP+TN}{N}=\frac{36+144}{200}=\frac{180}{200}=\mathbf{0.90}$ (90%)
  - Precision $=\frac{TP}{TP+FP}=\frac{36}{36+6}=\frac{36}{42}=\mathbf{0.857}$
  - Recall $=\frac{TP}{TP+FN}=\frac{36}{36+14}=\frac{36}{50}=\mathbf{0.72}$
  - $F_1=\frac{2pr}{p+r}=\frac{2(0.857)(0.72)}{0.857+0.72}=\frac{1.234}{1.577}=\mathbf{0.783}$ (check: $\frac{2\cdot36}{2\cdot36+6+14}=\frac{72}{92}=0.783$)
  - Extra: specificity = 144/150 = 0.96; FPR = 6/150 = 0.04; FNR = 14/50 = 0.28.

  **Interpretation:** 90% of transactions are classified correctly, but accuracy alone is misleading because fraud is the minority (always predicting "No" already gives 150/200 = 75%). Precision 85.7%: when the model raises a fraud flag it is right about 6 times in 7, so few genuine customers are bothered (6 false alarms). Recall 72%: it catches 36 of 50 frauds; 14 frauds (28%) slip through – the main risk. F1 = 0.78 balances the two. The bank may lower the threshold to raise recall if missed fraud is costlier than extra step-up authentication.

  **8.** The **ROC curve** plots the **True Positive Rate (TPR = TP/(TP+FN)) on the y-axis against the False Positive Rate (FPR = FP/(FP+TN)) on the x-axis** as the classification threshold varies; the diagonal is random guessing.

  **9.** **AUC** (area under the ROC curve) measures the model's ability to separate the classes over all thresholds: the probability that a randomly chosen fraud is scored higher than a randomly chosen legitimate transaction. 1 = perfect, 0.5 = random. Model A (AUC 0.94) separates fraud from legitimate transactions very well at almost every threshold – about a 94% chance of ranking a fraud above a genuine transaction; Model B (0.78) is only fair, with much more overlap, so more frauds missed or more false alarms. Model A is preferred (confirm with precision/recall at the chosen threshold, since fraud is imbalanced).

- **Q2.**

  **10–11.** Goal 10 = customer segmentation (clustering); goal 11 = market-basket association rules (support, confidence, lift; Apriori) for combos, recommendations and dark-store placement.

  **12.** **Unsupervised**: no predefined segment labels exist; the algorithm finds structure from order behaviour alone.

  **13.** Clustering groups customers so that members of a segment are similar (high intra-cluster similarity) and segments differ from each other (low inter-cluster similarity), revealing budget bulk-buyers, organic shoppers and meal-kit users without labels.

  **14.** Supervised: labelled history (e.g. "customer churned: Yes/No", or "will redeem a discount") → classifier predicts label for new customers; evaluated by accuracy/precision/recall. Unsupervised: no labels – segmenting customers, or finding baskets where {pasta, sauce} occur together. Supervised needs labels and predicts a known target; unsupervised discovers unknown structure.

  **15.** K-means: (1) choose K; (2) initialise K centroids (random points); (3) assign every customer to the nearest centroid (Euclidean distance on standardised features); (4) recompute each centroid as the mean of its cluster; (5) repeat 3–4 until assignments (centroids) no longer change.

  **16.** K = 4 = number of clusters (segments) to form. Different random initial centroids can give different final clusters (local optimum); use several runs/seeds or smarter initialisation (K-means++), and check K with the elbow method.

  **17.** Profile each cluster by its centroid/average values of order value, frequency and organic share, compare with the overall mean, and name it (e.g. high frequency + high organic = health shoppers; high order value + low frequency = bulk buyers; low value, frequent = convenience meal-kit users). Check size and stability, then target offers per segment.

  **18.** Agglomerative (bottom-up): each customer starts as its own cluster and the closest clusters are merged until one remains. Divisive (top-down): start with one cluster containing everyone and split repeatedly until each is separate. Both produce a dendrogram; no K needed in advance.

  **19.** Agglomerative: start with N singleton clusters, compute the distance matrix, merge the closest pair, update distances, repeat until one cluster; cut the dendrogram for the desired number of clusters. The **linkage criterion** defines the distance between two clusters: single = minimum pairwise distance, complete = maximum, average = mean of all pairs, Ward = merge that minimises the increase in within-cluster variance; different linkages can give different hierarchies.

  **10 (offers).** Market-basket **association rules**: strong rules are expressed with **support** (how often the itemset appears), **confidence** (how often Y is bought when X is) and **lift** (confidence relative to Y's baseline popularity; lift > 1 means the combination is genuinely associated), mined with Apriori.
