<!-- Converted from DS_study_guide.html; figures in figure-*.svg. Math uses $...$ (GitHub/MathJax). -->
# Data Science — End-Semester Study Guide

> Source: `DS_study_guide.html`. Converted to Markdown 2026-12-06; figures are the original inline SVGs, extracted unchanged. Blue question boxes from the source are shown as **Exam questions** notes.

A study guide for the Data Science end-semester exam.

The blue boxes list possible exam questions for each topic.

1.  [Data science, analytics, data mining, KDD](#1-data-science-analytics-data-mining-kdd)
2.  [Classification basics (supervised vs unsupervised)](#2-classification-basics)
3.  [Decision tree, entropy, information gain (ID3), Play-Golf](#3-decision-tree-entropy-information-gain)
4.  [Evaluation methods: hold-out, N-fold, leave-one-out](#4-evaluation-methods)
5.  [Confusion matrix, precision, recall, F1, ROC, AUC](#5-confusion-matrix-metrics-roc)
6.  [Ensembles: bagging, random forest, boosting](#6-ensembles-bagging-random-forest-boosting)
7.  [Distance measures](#7-distance-measures)
8.  [Clustering and K-means](#8-clustering-and-k-means)
9.  [Hierarchical clustering](#9-hierarchical-clustering)
10. [Association rules, Apriori](#10-association-rules-and-apriori)
11. [Business intelligence, OLTP, OLAP, data warehouse](#11-business-intelligence-oltp-olap-data-warehouse)
12. [Sample paper – complete model answers](#12-sample-paper---complete-model-answers)
13. [Formula sheet](#13-formula-sheet)
14. [Question-type catalogue](#14-question-type-catalogue)
15. [Revision, common mistakes, glossary](#15-revision-common-mistakes-glossary)

## 1. Data science, analytics, data mining, KDD

- **Business analytics** = analysing business data to drive decisions. **4 types:** Descriptive (what happened), Diagnostic (why), Predictive (what will happen), Prescriptive (what should we do).
- **DS vs AI:** AI = create machines that can think, analyse and take decisions. DS = analyse data and extract insights to support decisions.
- **Theory of Bounded Rationality:** decisions are limited by available information, tractability of the problem, cognitive limits and time. Decision makers are *satisficers* (seek a satisfactory, not optimal, solution); time is very limited.
- **Data mining** (knowledge discovery from data) = extraction of interesting (non-trivial, implicit, previously unknown, potentially useful) patterns from huge data. Alternative name: **KDD**.
- **KDD process:** Data Cleaning → Data Warehouse → Task-relevant data → Data Mining → Pattern Evaluation → Knowledge. **ETL** = Extraction, Transformation, Loading (feeds the warehouse).
- **Evolution of data-mining eras:** (1) Traditional, 1980–2000: statistical/rule-based/classical ML (regression, decision tree, K-means) on structured data; classification, forecasting, segmentation. (2) ML & deep learning, 2000–2010: ensembles (Random Forest, Gradient Boosting), ANNs, MLPs, CNNs; large, high-dimensional, unstructured data (text, image, speech, sensor). (3) Gen-AI & foundation-model era, 2020–present.
- **Decision tree** is the first classification algorithm studied; C4.5 (Ross Quinlan) is the best-known system; J48 is its Weka implementation; efficient and competitive.

![the KDD process.](figure-1.svg)

> **Exam questions** — **Questions:** MCQ: name the 4 types of analytics. Fill-blank: KDD process stage after pattern evaluation = ___. Short: DS vs AI; bounded rationality; ETL. Long: evolution of data-mining eras.


## 2. Classification basics

- **Dataset D** = instances (rows) × attributes/features $X_1..X_k$ (independent variables, predictors) + target/class $Y$ (dependent variable, outcome).
- **Task T:** predict classes for unseen data. **Performance M:** accuracy = $\dfrac{\text{no. of correct classifications}}{\text{total no. of test cases}}$.
- **Learning:** given D, T, M, a system learns if its performance on T improves (as measured by M) compared with no learning. **No learning = Zero-R** (always predict the majority class). Example: loan data 9 Yes/6 No → Zero-R accuracy = 9/15 = 60%.
- **Supervised** (classification, regression): data have labels; train on labelled data, test on unseen data. **Unsupervised** (clustering): no labels; find structure. **Classification** predicts a discrete class; **regression** predicts a continuous number.
- **Assumption:** training and test data come from (roughly) the same distribution.
- Applications: ICU triage (17 variables of admitted patient → high/low risk), credit-card approval (age, salary, debts, rating → approve/not), loan approval, fraud detection, churn.
- Other models: ZeroR (no predictor), OneR (best single predictor), Naïve Bayes (all predictors, independence), decision tree (all predictors, dependence).

| Supervised | Unsupervised |
|----|----|
| Labelled target | No target |
| Classification, regression | Clustering, association rules |
| Fraud yes/no; churn prediction | Customer segments; market basket |
| Measured by accuracy, F1, AUC | Measured by cluster quality (tight within, far between) |

> **Exam questions** — **Questions:** Short: supervised vs unsupervised with examples. Fill-blank: no-learning classifier = ___ (Zero-R). MCQ: dependent variable is the ___ (target). Numerical: Zero-R accuracy of 9 Yes / 5 No = 9/14 = 64.3%.


## 3. Decision tree, entropy, information gain

**Tree parts:** root node (best predictor), decision (internal) nodes, branches, leaf nodes (class). Each root-to-leaf path = a rule. Handles categorical and numeric data. Trees are not unique; smaller, accurate trees preferred; finding the best tree is NP-hard so algorithms are greedy heuristics.

**Entropy** (randomness/impurity): $E(S)=-\sum_{i=1}^{c}p_i\log_2 p_i$; for two classes $-p\log_2p-q\log_2q$, $p+q=1$. Pure node → 0; 50/50 → 1 (maximum).  
**Entropy with an attribute X:** $E(T,X)=\sum_{c\in X}P(c)\\E(c)$. **Information gain:** $\text{Gain}(T,X)=E(T)-E(T,X)$.

**ID3 algorithm** (Quinlan; top-down, greedy, no backtracking):

1.  Compute entropy of the target.
2.  For every attribute compute weighted entropy of the split, then its gain.
3.  Choose the attribute with the largest gain as the decision node (root first).
4.  Branch with entropy 0 → leaf. Branch with entropy > 0 → split further.
5.  Recurse on non-leaf branches until all data are classified (or no attributes left).

**Play-Golf data** (14 rows; 9 Yes, 5 No):

| \#  | Outlook  | Temp | Humidity | Windy | Play |
|-----|----------|------|----------|-------|------|
| 1   | Rainy    | Hot  | High     | F     | No   |
| 2   | Rainy    | Hot  | High     | T     | No   |
| 3   | Overcast | Hot  | High     | F     | Yes  |
| 4   | Sunny    | Mild | High     | F     | Yes  |
| 5   | Sunny    | Cool | Normal   | F     | Yes  |
| 6   | Sunny    | Cool | Normal   | T     | No   |
| 7   | Overcast | Cool | Normal   | T     | Yes  |
| 8   | Rainy    | Mild | High     | F     | No   |
| 9   | Rainy    | Cool | Normal   | F     | Yes  |
| 10  | Sunny    | Mild | Normal   | F     | Yes  |
| 11  | Rainy    | Mild | Normal   | T     | Yes  |
| 12  | Overcast | Mild | High     | T     | Yes  |
| 13  | Overcast | Hot  | Normal   | F     | Yes  |
| 14  | Sunny    | Mild | High     | T     | No   |

**Step 1:** $P_{yes}=9/14=0.64$, $P_{no}=5/14=0.36$; $E(S)=-0.64\log_2 0.64-0.36\log_2 0.36=\mathbf{0.940}$.

| Attribute | Counts (Yes,No) | Weighted entropy | Gain |
|----|----|----|----|
| Outlook | Sunny (3,2), Overcast (4,0), Rainy (2,3) | $\frac5{14}(0.971)+\frac4{14}(0)+\frac5{14}(0.971)=0.693$ | **0.247** |
| Temp | Hot (2,2), Mild (4,2), Cool (3,1) | $\frac4{14}(1)+\frac6{14}(0.918)+\frac4{14}(0.811)=0.911$ | 0.029 |
| Humidity | High (3,4), Normal (6,1) | $\frac7{14}(0.985)+\frac7{14}(0.592)=0.788$ | 0.152 |
| Windy | False (6,2), True (3,3) | $\frac8{14}(0.811)+\frac6{14}(1)=0.892$ | 0.048 |

Example entropy: $E(3,2)=-0.6\log_2 0.6-0.4\log_2 0.4=0.971$; $E(4,0)=0$; $E(2,2)=1$; $E(4,2)=0.918$; $E(3,1)=0.811$.

**Root = Outlook** (gain 0.247). Overcast is pure (Yes). **Sunny** (3Y,2N, entropy 0.971): gains Windy 0.971, Temp 0.020, Humidity 0.020 → split on Windy (False → Yes, True → No). **Rainy** (2Y,3N): gains Humidity 0.971, Temp 0.571, Windy 0.020 → split on Humidity (High → No, Normal → Yes).

![decision tree for the Play-Golf data.](figure-2.svg)

Rules: Outlook=Overcast → Yes; Sunny & Windy=F → Yes; Sunny & Windy=T → No; Rainy & Humidity=High → No; Rainy & Humidity=Normal → Yes.

**Overfitting:** good on training, poor on test; tree too deep. Avoid by pre-pruning (stop early) or post-pruning (cut branches of a full tree; C4.5 uses error estimates; a validation set can help). C4.5 chooses by gain (or gain ratio). CART (classification and regression trees) uses entropy for classification and mean squared error for regression.

> **Exam questions** — **Questions:** Long: explain ID3 and build a tree. Numerical: entropy of (9,5)=0.940; gain of Outlook=0.247; entropy of a 7/7 split=1. MCQ: attribute with highest gain becomes ___ (root). Fill-blank: entropy of a pure node = ___ (0). Short: why trees overfit; how to prune.


## 4. Evaluation methods

- **Hold-out:** split D into training and test (disjoint; test never used for learning); simple but *not statistically robust*; used for large data. Optional **validation set** (train / validation / test) for **hyper-parameter tuning**.
- **N-fold CV (5- or 10-fold):** split data into N equal parts $S_1..S_N$; each part is the test set once, the rest train; average the N accuracies. Example (5-fold): train $S_2$–$S_5$ test $S_1$ → accuracy 76; test $S_2$ → 75; $S_3$ → 60; $S_4$ → 75; the final accuracy is the average over all folds.
- **Leave-one-out CV:** for very small datasets; N = number of rows (1000 rows → 1000 folds: $R_1$ test, $R_2..R_{1000}$ train → $A_1$, …); final accuracy = average of $A_1..A_{1000}$.
- Test data have the class hidden; compare **predicted** classes with **actual** classes, then accuracy. Always compute accuracy on test data.

> **Exam questions** — **Questions:** Short: hold-out vs 10-fold; why LOOCV. Numerical: accuracies 76, 75, 60, 75, 74 → mean 72.0. Fill-blank: LOOCV on m rows = ___-fold.


## 5. Confusion matrix, metrics, ROC

Layout used here: **Actual = rows, Predicted = columns**.

|          | Predicted + | Predicted − |
|----------|-------------|-------------|
| Actual + | TP          | FN          |
| Actual − | FP          | TN          |

$\text{Accuracy}=\frac{TP+TN}{N}$; error $=1-$accuracy; $\text{Precision }p=\frac{TP}{TP+FP}$; $\text{Recall }r=\text{TPR}=\text{Sensitivity}=\frac{TP}{TP+FN}$; $F_1=\frac{2pr}{p+r}=\frac{2}{1/p+1/r}$ (harmonic mean – close to the smaller value); $\text{FPR}=\frac{FP}{TN+FP}=1-\text{Specificity}$; $\text{Specificity}=\text{TNR}=\frac{TN}{TN+FP}$.

**Worked example** (TP=6, FN=4, FP=3, TN=7, N=20): accuracy = 13/20 = 0.65; precision = 6/9 = 0.667; recall = 6/10 = 0.6; $F_1=\frac{2\times0.667\times0.6}{0.667+0.6}=0.632$; specificity = 7/10 = 0.7; FPR = 3/10 = 0.3; FNR = 4/10 = 0.4.

**Why accuracy can mislead:** imbalanced data (fraud, intrusion: 1% positives → 99% accuracy by predicting all negative). Example: TP=1, FN=99, FP=0, TN=1000 → precision 100%, recall 1%.

**ROC curve:** plot TPR (y) against FPR (x) at all thresholds; diagonal = random guessing (AUC 0.5); top-left corner = perfect (AUC 1). **AUC** = area under ROC; probability that a random positive is ranked above a random negative. Higher curve/AUC = better; if curves cross (C1 vs C2), the better one depends on region, so use AUC.

![ROC curves for two classifiers C1 and C2 with the random-guess diagonal.](figure-3.svg)

**Drawing an ROC:** rank 10 test cases by score: + + − − + − − + − −. Each + moves up by 1/4 (4 positives), each − moves right by 1/6 (6 negatives): points (0,.25),(0,.5),(.17,.5),(.33,.5),(.33,.75),(.5,.75),(.67,.75),(.67,1),(.83,1),(1,1). AUC = 18/24 = **0.75**.

> **Exam questions** — **Questions:** Numerical: all metrics from a given matrix (see §12). Short: precision vs recall; why F1; why not only accuracy. Fill-blank: FPR = 1 − ___ (specificity). Long: ROC/AUC and comparing two classifiers.


## 6. Ensembles: bagging, random forest, boosting

- **Ensemble** = group of models working together; combine predictions $\hat y=\text{Combine}(\hat y_1..\hat y_M)$; works best when models make *different* errors (diversity). 3 methods: **Bagging, Boosting, Stacking**.
- **Bootstrapping** = random sampling **with replacement** (repeats allowed). Example: training data A–G (7 items), sample size 6: $S_1$ = C,D,E,A,B,C; $S_2$ = G,G,F,A,B,A. A bootstrap sample of size m leaves out about 37% ($1/e$) of the rows (out-of-bag).
- **Bagging** = Bootstrap + Aggregation: train models independently on bootstrap samples; classification: **majority vote** $y=\text{Maj}(C_0,C_0,C_1,\dots)$; regression: average $\frac1M\sum f_m(x)$ (e.g. 50,52,48,51,49 → 50 lakh). Reduces variance; helps unstable learners (trees, ANN), not k-NN/Naïve Bayes. Example: 3 of 5 models say Yes → Yes.
- **Random forest** = many decision trees + bootstrap sampling + random feature selection + aggregation (most important ensemble method). Example: 10,000 rows, 100 trees $M_1..M_{100}$; $S_1,S_2,S_3$ of ~500 rows each; each tree uses randomly chosen attributes (e.g. $A_3,A_6,A_7$ for $S_1$; $A_1,A_7,A_4$ for $S_2$). Trees are CART (classification and regression trees: entropy for classification, mean squared error for regression).
- **RF steps:** (1) draw B bootstrap samples; (2) grow a tree on each, at each split consider only a random subset of m < n predictors; (3) grow fully; (4) vote (classification) or average (regression). **OOB** rows validate the model.
- **Boosting:** models trained *sequentially*, each focusing on previous errors ($M_1\to M_2\to M_3$). **AdaBoost:** start $w_i=1/N$; error $\epsilon_t=\sum w_i I(y_i\ne h_t(x_i))$; model weight $\alpha_t=\frac12\ln\frac{1-\epsilon_t}{\epsilon_t}$; misclassified points get higher weight; final $H(x)=\text{sign}(\sum\alpha_t h_t(x))$. Worked: 5 points, one wrong, $\epsilon=0.2$ → $\alpha=0.693$; weights after normalising: wrong point 0.5, others 0.125 each. Others: Gradient Boosting, XGBoost, LightGBM, CatBoost. **Stacking:** different models combined by a meta-model.

|          | Bagging / RF           | Boosting                         |
|----------|------------------------|----------------------------------|
| Training | Parallel, independent  | Sequential                       |
| Focus    | Reduces variance       | Reduces bias (fixes errors)      |
| Sampling | Bootstrap, equal votes | Re-weighted data, weighted votes |

RF pros: strong accuracy, nonlinear, feature importance, less overfitting than one tree. Cons: less interpretable, heavy computation/memory.

> **Exam questions** — **Questions:** Short: bagging vs boosting; why random features. Fill-blank: bagging = ___ + ___ (bootstrap, aggregation). Numerical: vote 3 Churn : 2 Stay → Churn. Long: random-forest algorithm.


## 7. Distance measures

Euclidean: $d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}$ (straight line). Manhattan: $|x_2-x_1|+|y_2-y_1|$ (taxicab). Minkowski: $d=\big(\sum_i|x_i-y_i|^p\big)^{1/p}$; $p=1$ → Manhattan, $p=2$ → Euclidean. Smaller distance = more similar.

**Example:** A(2,3), B(5,7): Euclidean = $\sqrt{9+16}=5$; Manhattan = 3+4 = 7; Minkowski $p=3$: $(27+64)^{1/3}=4.50$.

Scale features (standardise) before distances, otherwise income (₹) swamps age.

## 8. Clustering and K-means

- **Clustering** (unsupervised): group objects so that similarity is high **within** a cluster and low **between** clusters (minimise within-cluster distance, maximise between-cluster distance). Use: customer segmentation.
- **2 groups:** Hierarchical (agglomerative, divisive) and Partitive (K-means). K = number of clusters. Distances: Euclidean, Manhattan, Minkowski.
- **K-means objective:** minimise $J=\sum_{j=1}^{K}\sum_{x\in C_j}\|x-\mu_j\|^2$.
- **Algorithm:** (1) choose K; (2) pick K initial centroids at random; (3) assign each point to its nearest centroid; (4) recompute each centroid as the cluster mean; (5) repeat 3–4 until assignments stop changing. Result depends on initialisation (try several runs); choose K by the elbow method; sensitive to outliers; assumes roughly spherical clusters.

**Worked example:** data 31, 2, 15, 3, 17, 25, 33, 0, 5, 5, 7, 9, 2, 11, 1, 35; K=3; initial centroids 2, 17, 31.  
Iteration 1: $C_1$ = {0,1,2,2,3,5,5,7,9} → mean 34/9 = 3.78; $C_2$ = {11,15,17} → 14.33; $C_3$ = {25,31,33,35} → 31.  
Iteration 2 with centroids 3.78, 14.33, 31: no point changes (e.g. 9: |9−3.78|=5.22 < |9−14.33|=5.33) → **converged**.

**Example (ages):** 15,15,16,19,19,20,20,21,22,28,35,40,41,42,43,44,60,61,65; $C_1=16,C_2=22$ (ties go to $C_2$). Iter 1: 15.33 | 36.25; iter 2: 18.56 | 45.90; iter 3: 19.50 | 47.89; iter 4 unchanged → stop.

> **Exam questions** — **Questions:** Long: K-means steps. Numerical: one iteration on small 1-D data. Short: effect of K and initialisation; interpreting clusters. MCQ: K-means is partitive / unsupervised.


## 9. Hierarchical clustering

- **Agglomerative (bottom-up):** start with each point as its own cluster; repeatedly merge the two closest clusters until one remains. **Divisive (top-down):** start with one cluster and split repeatedly (e.g. recursive K-means) until each point is alone. K not needed in advance; cut the **dendrogram** at a height to get clusters (merge height = distance).
- **Linkage = how the distance between two clusters is defined:** Single $\min d(x,y)$ (chaining effect, elongated clusters); Complete $\max d(x,y)$ (compact clusters); Average = mean of all pairwise distances; Ward = merge giving the smallest increase in within-cluster variance.

**Worked example** (distances AB=2, AC=8, AD=9, BC=7, BD=8, CD=3): smallest = AB (2) → {A,B}; then CD (3) → {C,D}; final merge distance: single $\min(8,9,7,8)=7$; complete $\max=9$; average $(8+9+7+8)/4=8$.

|             | K-means                      | Hierarchical                   |
|-------------|------------------------------|--------------------------------|
| K           | Fixed in advance             | Not needed; cut dendrogram     |
| Output      | One partition                | Dendrogram                     |
| Determinism | Depends on initial centroids | Agglomerative is deterministic |
| Input       | Numeric features             | Distance matrix                |

> **Exam questions** — **Questions:** Short: agglomerative vs divisive; role of linkage. Numerical: single/complete/average distance from a matrix. Long: agglomerative steps and dendrogram.


## 10. Association rules and Apriori

Market basket analysis (affinity grouping): which items sell together → shelf placement, combos, recommendations (e.g. cola next to snacks; Amazon “also bought”). Rule $X\Rightarrow Y$ (X, Y disjoint itemsets): customers who buy X tend to buy Y (association, not causation). Example {Bread, Butter} ⇒ {Milk}.

$\text{Support}=\frac{\text{freq}(X,Y)}{N}$; $\text{Confidence}=\frac{\text{freq}(X,Y)}{\text{freq}(X)}$; $\text{Lift}=\frac{\text{Support}(X\Rightarrow Y)}{\text{Supp}(X)\,\text{Supp}(Y)}$ (>1 positive association, =1 independent, <1 negative).

**Worked example:** 5 baskets: ABC, ACD, BCD, ADE, BCE.

| Rule  | Support | Confidence | Lift                 |
|-------|---------|------------|----------------------|
| A⇒D   | 2/5     | 2/3        | (2/5)/(3/5·3/5)=10/9 |
| C⇒A   | 2/5     | 2/4        | (2/5)/(4/5·3/5)=5/6  |
| A⇒C   | 2/5     | 2/3        | (2/5)/(3/5·4/5)=5/6  |
| B,C⇒D | 1/5     | 1/3        | (1/5)/(3/5·3/5)=5/9  |

**Apriori** (2 steps): (1) find all frequent itemsets (support ≥ minsup), using the rule that every subset of a frequent itemset is frequent; (2) generate rules from them with confidence ≥ minconf. Any algorithm gives the same rules for the same minsup/minconf.  
**Example** (minsup 0.5 = 2 of 4): T100 {1,3,4}; T200 {2,3,5}; T300 {1,2,3,5}; T400 {2,5}. $C_1$: {1}:2, {2}:3, {3}:3, {4}:1, {5}:3 → $F_1$ = {1},{2},{3},{5}. $C_2$: {1,2}:1, {1,3}:2, {1,5}:1, {2,3}:2, {2,5}:3, {3,5}:2 → $F_2$ = {1,3},{2,3},{2,5},{3,5}. $C_3$ = {2,3,5}:2 → $F_3$ = {2,3,5}. Rules from {2,3,5}: {2,3}⇒{5} conf 2/2 = 1; {3,5}⇒{2} 1; {2,5}⇒{3} 2/3; {5}⇒{2,3} 2/3.  
Chicken example (minsup 30%, minconf 80%, 7 transactions): {Chicken,Clothes,Milk} sup = 3/7; Clothes ⇒ Milk,Chicken conf = 3/3.

> **Exam questions** — **Questions:** Numerical: support/confidence/lift from baskets. Short: meaning of lift; Apriori steps. Fill-blank: Support = freq(X,Y)/___ (N).


## 11. Business intelligence, OLTP, OLAP, data warehouse

- **BI** (different from business analytics): analysis of facts to improve decisions (BI = what happened/how many; BA = why/what will happen). **Business process** = sequence of steps; physically enabled (paper) or digitally enabled; flows of 1) information/data, 2) materials/goods, 3) money.
- Example (procurement): an institute needing 5000 chairs / 1000 tables floats a **tender** (RFP = Request for Proposal, RFQ = Request for Quotation) → request/purchase order to vendor V1 → procurement dept + store/quality check → V1 manufactures (needs raw material) → payment receipt → finance confirms with procurement and pays (partially).
- **BI architecture** (nested layers): macro environment → business processes → decision maker → OLAP, data mining, reports → data storage → ETL ← sources (CRM, HR, Finance, Manufacturing) in the micro environment.
- **OLTP:** systems for day-to-day transactions (purchasing, inventory, payroll): many short INSERT/UPDATE/DELETE operations. SQL: DDL (CREATE, ALTER, DROP); DML (SELECT, INSERT, UPDATE, DELETE).

|  | OLTP | OLAP / Data warehouse |
|----|----|----|
| Purpose | Run business tasks | Planning, decision support |
| Data | Current snapshot, original source | Historical, consolidated from many OLTP |
| Queries | Simple, few records, fast | Complex aggregations |
| Updates | Short, frequent by users | Periodic batch loads |
| Design | Highly normalised | De-normalised (star/snowflake) |

- **Multidimensional data (cube):** measure (e.g. sales) over dimensions such as Product × Date × City; dimension hierarchies (Year → Quarter → Month → Week → Day).
- **OLAP operations:** **Slice** = cut the cube on one dimension value (e.g. only product CellPhone); **Dice** = select a sub-cube (a sub-cube down to a single cell, e.g. Armonk plant, CellPhone 1001, January); **Pivot** = rotate the cube (Region×Product → Region×Time); **Roll-up** = summarise up the hierarchy (month → quarter); **Drill-down** = more detail (region → plant → team; Year→…→Day). Drill-down means navigating to a higher level of detail, i.e. more detail.
- **Data warehouse:** relational database designed for query and analysis, holding historical data from transactions and other sources; includes ETL, OLAP. **4 characteristics (Inmon):** Subject-oriented, Integrated, Non-volatile (loaded, not updated), Time-variant (data accurate as of a time).

### Additional topics (lower priority)

- Decision levels: Strategic (long term, whole business), Tactical (≈1 year), Operational (day to day). Dashboard = one-page real-time view of KPIs. Primitive (operational) vs derived (DSS) data. “OLAP is FASMI”: Fast Analysis of Shared Multidimensional Information. Weka labs: J48, Random Forest, SimpleKMeans, HierarchicalClusterer, Apriori.

> **Exam questions** — **Questions:** MCQ: slice vs dice; roll-up vs drill-down. Fill-blank: Inmon’s 4 characteristics. Short: OLTP vs OLAP; role of ETL. Long: BI architecture and data warehouse.


## 12. Sample paper – complete model answers

### Q1 – Digital banking fraud

**1.** **Supervised**: the historical data are labelled with the target *Is Fraud* (Yes/No); the model learns from labelled examples and predicts the label of new transactions.  
**2.** The target is a **discrete category** (fraud / not fraud), not a continuous number; the bank needs a class decision to trigger step-up authentication. Regression predicts a numeric value (e.g. fraud amount).  
**3.** **Independent variables:** Transaction Amount, Device Type, Location Mismatch, Merchant Category, Hour of Day, Account Age (Months), Previous Chargebacks. **Dependent variable:** Is Fraud.  
**4.** ID3: (i) compute entropy of the target; (ii) for each attribute compute the weighted entropy of its split; (iii) information gain = E(target) − weighted entropy; (iv) pick the highest-gain attribute as the root/decision node and branch on its values (numeric attributes such as Amount/Hour need discretising or thresholds); (v) branches with entropy 0 become leaves; (vi) recurse on impure branches with the remaining attributes until pure or attributes exhausted; top-down, greedy, no backtracking.  
**5.** Entropy $E=-\sum p_i\log_2p_i$ measures impurity (0 pure, 1 for 50/50 two-class). Information gain $=E(T)-E(T,X)$ is the reduction in entropy from splitting on X. At every node (including the root) ID3 computes the gain of each candidate attribute and splits on the one with the **maximum** gain, i.e. the one giving the purest children.  
**6.** Location Mismatch separates fraud from genuine transactions much better than Hour of Day: it becomes the **root** (most informative predictor), its branches are purer, the tree is shorter, and rules like “Mismatch = Yes → likely fraud” are interpretable; Hour of Day is less informative and appears lower in the tree or not at all. Validate on test data to avoid overfitting.

**Confusion matrix** (Actual rows, Predicted columns): TP = 36, FN = 14, FP = 6, TN = 144, N = 200 (actual fraud 50, actual genuine 150).

| Actual \\ Predicted | Fraud: Yes | Fraud: No | Total |
|---------------------|------------|-----------|-------|
| Fraud: Yes          | 36 (TP)    | 14 (FN)   | 50    |
| Fraud: No           | 6 (FP)     | 144 (TN)  | 150   |

- Accuracy $=\frac{TP+TN}{N}=\frac{36+144}{200}=\frac{180}{200}=\mathbf{0.90}$ (90%)
- Precision $=\frac{TP}{TP+FP}=\frac{36}{36+6}=\frac{36}{42}=\mathbf{0.857}$
- Recall $=\frac{TP}{TP+FN}=\frac{36}{36+14}=\frac{36}{50}=\mathbf{0.72}$
- $F_1=\frac{2pr}{p+r}=\frac{2(0.857)(0.72)}{0.857+0.72}=\frac{1.234}{1.577}=\mathbf{0.783}$ (check: $\frac{2\cdot36}{2\cdot36+6+14}=\frac{72}{92}=0.783$)
- Extra: specificity = 144/150 = 0.96; FPR = 6/150 = 0.04; FNR = 14/50 = 0.28.

**Interpretation:** 90% of transactions are classified correctly, but accuracy alone is misleading because fraud is the minority (always predicting “No” already gives 150/200 = 75%). Precision 85.7%: when the model raises a fraud flag it is right about 6 times in 7, so few genuine customers are bothered (6 false alarms). Recall 72%: it catches 36 of 50 frauds; 14 frauds (28%) slip through – the main risk. F1 = 0.78 balances the two. The bank may lower the threshold to raise recall if missed fraud is costlier than extra step-up authentication.

**7.** The **ROC curve** plots the **True Positive Rate (TPR = TP/(TP+FN)) on the y-axis against the False Positive Rate (FPR = FP/(FP+TN)) on the x-axis** as the classification threshold varies; the diagonal is random guessing.  
**8.** **AUC** (area under the ROC curve) measures the model’s ability to separate the classes over all thresholds: the probability that a randomly chosen fraud is scored higher than a randomly chosen legitimate transaction. 1 = perfect, 0.5 = random.  
**9.** Model A (AUC 0.94) separates fraud from legitimate transactions very well at almost every threshold – about a 94% chance of ranking a fraud above a genuine transaction; Model B (0.78) is only fair, with much more overlap, so more frauds missed or more false alarms. Model A is preferred (confirm with precision/recall at the chosen threshold, since fraud is imbalanced).

### Q2 – Online grocery and meal-kit platform

**10–11.** Goal 10 = customer segmentation (clustering); goal 11 = market-basket association rules (support, confidence, lift; Apriori) for combos, recommendations and dark-store placement.  
**12.** **Unsupervised**: no predefined segment labels exist; the algorithm finds structure from order behaviour alone.  
**13.** Clustering groups customers so that members of a segment are similar (high intra-cluster similarity) and segments differ from each other (low inter-cluster similarity), revealing budget bulk-buyers, organic shoppers and meal-kit users without labels.  
**14.** Supervised: labelled history (e.g. “customer churned: Yes/No”, or “will redeem a discount”) → classifier predicts label for new customers; evaluated by accuracy/precision/recall. Unsupervised: no labels – segmenting customers, or finding baskets where {pasta, sauce} occur together. Supervised needs labels and predicts a known target; unsupervised discovers unknown structure.  
**15.** K-means: (1) choose K; (2) initialise K centroids (random points); (3) assign every customer to the nearest centroid (Euclidean distance on standardised features); (4) recompute each centroid as the mean of its cluster; (5) repeat 3–4 until assignments (centroids) no longer change.  
**16.** K = 4 = number of clusters (segments) to form. Different random initial centroids can give different final clusters (local optimum); use several runs/seeds or smarter initialisation (K-means++), and check K with the elbow method.  
**17.** Profile each cluster by its centroid/average values of order value, frequency and organic share, compare with the overall mean, and name it (e.g. high frequency + high organic = health shoppers; high order value + low frequency = bulk buyers; low value, frequent = convenience meal-kit users). Check size and stability, then target offers per segment.  
**18.** Agglomerative (bottom-up): each customer starts as its own cluster and the closest clusters are merged until one remains. Divisive (top-down): start with one cluster containing everyone and split repeatedly until each is separate. Both produce a dendrogram; no K needed in advance.  
**19.** Agglomerative: start with N singleton clusters, compute the distance matrix, merge the closest pair, update distances, repeat until one cluster; cut the dendrogram for the desired number of clusters. The **linkage criterion** defines the distance between two clusters: single = minimum pairwise distance, complete = maximum, average = mean of all pairs, Ward = merge that minimises the increase in within-cluster variance; different linkages can give different hierarchies.

## 13. Formula sheet

Entropy $E=-\sum p_i\log_2p_i$ | $E(T,X)=\sum P(c)E(c)$ | Gain $=E(T)-E(T,X)$ | Accuracy $=\frac{TP+TN}{N}$ | $p=\frac{TP}{TP+FP}$ | $r=\text{TPR}=\frac{TP}{TP+FN}$ | $F_1=\frac{2pr}{p+r}$ | FPR $=\frac{FP}{FP+TN}$ | Specificity $=\frac{TN}{TN+FP}$ | Euclidean $\sqrt{\sum(x_i-y_i)^2}$ | Manhattan $\sum|x_i-y_i|$ | Minkowski $(\sum|x_i-y_i|^p)^{1/p}$ | K-means $J=\sum\sum\|x-\mu_j\|^2$, $\mu=\frac1{|C|}\sum x$ | Single $\min$, Complete $\max$, Average $\frac1{|A||B|}\sum\sum d$ | Support $=\frac{f(X,Y)}{N}$ | Conf $=\frac{f(X,Y)}{f(X)}$ | Lift $=\frac{\text{Supp}(X\Rightarrow Y)}{\text{Supp}(X)\text{Supp}(Y)}$ | Bagging regression $\frac1M\sum f_m(x)$ | AdaBoost $\alpha=\frac12\ln\frac{1-\epsilon}{\epsilon}$, $H=\text{sign}(\sum\alpha_th_t)$.

### Additional diagrams and worked examples

### Loan-data tree – 15 rows, 9 Yes / 6 No

Tree 1: Age? young → Has_job (true → Yes 2/2, false → No 3/3); middle → Own_house (true → Yes 3/3, false → No 2/2); old → Credit_rating (fair → No 1/1, good → Yes 2/2, excellent → Yes 2/2). Simpler tree: Own_house=true → Yes (6/6); false → Has_job=true → Yes (5/5), false → No (4/4). Rules: Own_house=true → Yes [sup 6/15, conf 6/6]; Own_house=false, Has_job=true → Yes [5/15, 5/5]; Own_house=false, Has_job=false → No [4/15, 4/4]. Zero-R accuracy 9/15 = 60%, so the tree (100% on training) improves on no learning. A smaller accurate tree is preferred.

### ROC by ranking

|        |     |     |     |     |     |     |     |     |     |     |
|--------|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
| Rank   | 1   | 2   | 3   | 4   | 5   | 6   | 7   | 8   | 9   | 10  |
| Actual | \+  | \+  | −   | −   | \+  | −   | −   | \+  | −   | −   |
| TPR    | .25 | .5  | .5  | .5  | .75 | .75 | .75 | 1   | 1   | 1   |
| FPR    | 0   | 0   | .17 | .33 | .33 | .5  | .67 | .67 | .83 | 1   |

### Bagging example: 4 bootstrap samples of items 1–8

Set 1: 2,7,8,3,7,6,3,1 · Set 2: 7,8,5,6,4,2,7,1 · Set 3: 3,6,2,7,5,6,2,2 · Set 4: 4,5,1,4,6,4,3,8 – duplicates appear, some items are missing (out-of-bag). One classifier per set; test instance classified by equal-weight vote.

### Ward linkage example

1-D points 1, 2, 6, 8. Ward merge cost = increase in within-cluster SSE $=\frac{n_1n_2}{n_1+n_2}\|\mu_1-\mu_2\|^2$. {1,2}: $\frac12(1)^2=0.5$; {6,8}: $\frac12(2)^2=2$; {1,2}+{6,8}: $\frac{2\cdot2}{4}(1.5-7)^2=30.25$. Merge order: {1,2} (0.5), {6,8} (2), then all (30.25). Ward gives compact, similar-sized clusters.

### Diagrams

**K-means (K=3)** – centroids ▲ after iteration 1:

![dendrogram (single linkage, AB=2, CD=3, AB–CD=7).](figure-4.svg)

**Dendrogram (single linkage, AB=2, CD=3, AB–CD=7)**

![bagging vs boosting flow.](figure-5.svg)

**Bagging vs boosting flow**

![OLAP cube (Product × Date × City) with slice, dice, roll-up.](figure-6.svg)

**OLAP cube** (Product × Date × City; cube with slice, dice, roll-up)

![data warehouse / ETL flow.](figure-7.svg)

**Data warehouse / ETL flow:** Operational DBs (Sales, Marketing, Inventory, CRM, HR, Finance) + external data → **ETL** (extract, transform, load) → **Data warehouse** (subject-oriented, integrated, non-volatile, time-variant) → data marts → OLAP / data mining / reports → decisions.

## 14. Question-type catalogue

| Format | Typical questions (answer) |
|----|----|
| MCQ | 4 types of analytics; supervised vs unsupervised; root = highest gain; entropy of pure node = 0; ROC axes; K-means is partitive; slice/dice/pivot/roll-up; DW characteristics. |
| Fill-in-blank | KDD, ETL; Zero-R; LOOCV; FPR = 1 − specificity; bagging = bootstrap + aggregation; lift > 1; OLAP ops. |
| Short | Bounded rationality; DS vs AI; hold-out vs CV; precision vs recall; bagging vs boosting; single vs complete linkage; OLTP vs OLAP; why accuracy misleads. |
| Long | ID3 with example; evaluation methods; ROC/AUC; random forest; K-means steps; agglomerative clustering; Apriori; BI architecture. |
| Numerical | Entropy 0.940; gain Outlook 0.247; accuracy 0.90, p 0.857, r 0.72, F1 0.783; K-means iteration; linkage 7/9/8; support/confidence/lift 2/5, 2/3, 10/9; Apriori counts. |
| Case-based | Fraud detection (classification, ROC); grocery (clustering, market basket); churn; ICU triage; credit approval. |

### Practice questions by topic

| Topic | Question → Answer |
|----|----|
| 1 DS/KDD | \(a\) Which analytics type answers “what should we do?” → Prescriptive. (b) KDD step between pattern evaluation and the end → Knowledge. (c) Why are decision makers “satisficers”? → Limited info, cognitive ability and time, so they accept a satisfactory solution. (d) What does ETL stand for? → Extraction, Transformation, Loading. |
| 2 Classification | \(a\) Predicting house price: classification or regression? → Regression (continuous). (b) Zero-R accuracy for 12 Yes/8 No → 12/20 = 60%. (c) Give 2 differences supervised/unsupervised → labels vs none; prediction vs structure discovery. (d) Why must train and test come from the same distribution? → Otherwise the learned model does not generalise. |
| 3 ID3 | \(a\) Entropy of 7 Yes/7 No → 1. (b) Entropy of (3,1) → 0.811. (c) Gain if split gives entropy 0.692 from 0.940 → 0.248. (d) Which attribute is the root of Play-Golf and why → Outlook, highest gain 0.247. (e) What is a leaf? → Node giving the class, entropy 0. (f) Why does a deep tree overfit, and the fix → memorises noise; pre/post-pruning. |
| 4 Evaluation | \(a\) 5-fold on 500 rows: size of each test fold → 100. (b) Accuracies 80, 70, 75, 75 → mean 75. (c) When use leave-one-out? → Very small dataset. (d) Why is hold-out “not statistically robust”? → Result depends on one random split. |
| 5 Metrics/ROC | \(a\) TP=40, FN=10, FP=20, TN=130: accuracy = 170/200 = 0.85; precision = 40/60 = 0.667; recall = 0.8; F1 = 80/(80+30) = 0.727; specificity = 130/150 = 0.867. (b) AUC 0.5 means → random guessing. (c) Point (0,1) on ROC → perfect classifier. (d) Why high accuracy but poor fraud detection? → Imbalanced classes; recall/precision matter. |
| 6 Ensembles | \(a\) Votes Yes, No, Yes, Yes, No → Yes (3:2). (b) Five predictions 50,52,48,51,49 → average 50. (c) Fraction left out of a bootstrap ≈ 37%. (d) Why random feature subsets? → Make trees diverse/decorrelated. (e) AdaBoost with ε=0.2 → α=0.693; wrong point’s weight rises to 0.5. |
| 7 Distance | \(a\) A(1,2), B(4,6): Euclidean = 5; Manhattan = 7. (b) Minkowski with p=1 → Manhattan. (c) Why standardise? → Large-scale features dominate the distance. |
| 8 K-means | \(a\) Data 1,2,9,10, centroids 1 and 10: clusters {1,2}, {9,10}; new centroids 1.5, 9.5; next iteration unchanged → converged. (b) Effect of different initial centroids → different local optimum; run several times. (c) What is K? → number of clusters. |
| 9 Hierarchical | \(a\) Single/complete/average between {A,B} and {C,D} with AC=8, AD=9, BC=7, BD=8 → 7 / 9 / 8. (b) Divisive starts from → one cluster of all points. (c) How get 2 clusters from a dendrogram → cut at a height crossing 2 branches. |
| 10 Association | \(a\) 5 baskets ABC, ACD, BCD, ADE, BCE: support of {B,C} → 3/5; confidence B⇒C → 3/3 = 1; lift B⇒C = 1/(4/5) = 1.25. (b) Lift = 1 means → independence. (c) Apriori property → every subset of a frequent itemset is frequent. |
| 11 BI/OLAP | \(a\) Month → quarter is → roll-up. (b) Region → plant is → drill-down. (c) Fix Product = CellPhone → slice. (d) Rotate Region×Product to Region×Time → pivot. (e) Name 2 OLTP vs OLAP differences → simple fast transactions vs complex aggregations; normalised vs star schema. (f) Strategic/tactical/operational: “where do we open 5 new restaurants?” → strategic. |

## 15. Revision, common mistakes, glossary

- Use $\log_2$, not $\log_{10}$, for entropy. Weight each branch by its share of rows.
- Confusion matrix: Actual = rows, Predicted = columns (check the orientation before computing).
- F1 has a factor 2 in the numerator. Recall = TPR; FPR uses negatives only.
- Test data are never used in training. Accuracy is misleading for imbalanced data.
- K-means: recompute means exactly; stop when assignments do not change. Linkage defines cluster distance, not point distance.
- Lift > 1 means positive association; confidence is directional (A⇒C ≠ C⇒A).

**Glossary:** instance = row; attribute/feature = column; target = class to predict; entropy = impurity; gain = entropy reduction; leaf = class node; bootstrap = sample with replacement; OOB = rows left out of a bootstrap; centroid = cluster mean; dendrogram = cluster tree; itemset = set of items; frequent itemset = support ≥ minsup; ETL = extract, transform, load; OLAP = online analytical processing; cube = multidimensional data.
