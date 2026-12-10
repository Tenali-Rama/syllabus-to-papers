<!-- Study guide for applied-econometrics-advanced-models; contributed 2026-12-11. Math-free; tables render via pandoc. -->
# Econometrics End-Term Study Guide

> A conceptual and descriptive revision guide for the 30-mark, 90-minute exam (5 MCQ + 4 short + 3 long). No numericals: focus on what each method is, why it exists, its assumptions, when to use it, and how it differs from its neighbours.

## How to use this guide

- **MCQs (1 mark each):** know the null hypotheses, acronyms and one-line differences. See the Cheat Sheet at the end.
- **Short questions (2.5 marks):** about 5 to 6 crisp lines. Definition, why it matters, one key point or limitation.
- **Long questions (5 marks):** about 1 page. Structure: definition, intuition, steps or features, assumptions, advantages, limitations, comparison. Always finish with a comparison to a related method; this is where marks are won.
- **Similarity limit of 10%:** write in your own words. Learn the logic, not sentences.

A common thread running through the whole course: **each new method fixes a problem with the previous one.** If you can say "method A had problem X, so method B was invented to solve X", you can answer almost any descriptive question.

## 1. Basic Panel Data Modelling

### 1.1 What is panel data?

Panel data follows the **same N cross-sectional units** (countries, firms, individuals) over **T time periods**. It combines cross-section and time series.

**Advantages**

- Controls for unobserved heterogeneity (things that differ across units but are hard to measure).
- More observations, more variation, less multicollinearity, more degrees of freedom.
- Can study dynamics and adjustment over time.

**Types:** balanced vs unbalanced; short panel (large N, small T) vs long panel (large T, small N or moderate N).

### 1.2 Panel unit root tests

**Why test?** Regressing non-stationary variables on each other gives **spurious regression** (high R², significant t-values, but meaningless). A variable is stationary if its mean, variance and autocovariance do not change over time. A series that becomes stationary after differencing once is **I(1)**; a stationary one is **I(0)**. Testing the order of integration decides which model to use next (ordinary panel regression, cointegration, or Panel ARDL).

| Test | Assumption on the autoregressive root | Null hypothesis (H0) | Alternative (H1) |
|---|---|---|---|
| **LLC** (Levin, Lin, Chu) | **Common** (homogeneous) across units | Unit root | All units stationary |
| **IPS** (Im, Pesaran, Shin) | **Individual** (heterogeneous) | All units have unit root | Some units stationary |
| **Fisher-type ADF/PP** (Maddala-Wu, Choi) | Individual; combines p-values of unit-wise tests | Unit root | At least one stationary |
| **Breitung** | Common, bias-corrected approach | Unit root | Stationary |
| **Hadri** | Common | **Stationarity** (reverse of the others) | Some units have unit root |

**First vs second generation tests**

- **First generation (LLC, IPS, Fisher, Breitung, Hadri):** assume units are **cross-sectionally independent**.
- **Second generation (e.g., Pesaran's CIPS/CADF):** allow **cross-sectional dependence** (common shocks such as global financial crises). In practice, test for cross-sectional dependence first (Pesaran CD test); if present, use second generation tests.

> **Exam tip:** LLC = homogeneous, IPS = heterogeneous. Hadri has the reversed null.

### 1.3 Pooled OLS model

- Stacks all observations and runs OLS, ignoring the panel structure.
- **Assumption:** one common intercept and slope for all units and all periods; no unit-specific effects.
- **Problem:** if units truly differ (unobserved heterogeneity), estimates are **biased and inconsistent**.
- Use only when there is no significant individual effect.

### 1.4 Fixed Effects (FE) model

- Model: y_it = α_i + βX_it + ε_it, where α_i is a unit-specific intercept.
- Captures **time-invariant unobserved characteristics** of each unit (geography, culture, institutions).
- **Key feature:** α_i is allowed to be **correlated with the regressors**.
- **Estimation:** within transformation (demeaning each variable by unit mean, which wipes out α_i) or LSDV (a dummy for each unit).
- **Advantage:** consistent even if unobserved effects are correlated with X; handles omitted time-invariant variables.
- **Limitations:** cannot estimate the effect of **time-invariant variables** (e.g., gender, landlocked status); uses up degrees of freedom; less efficient if the random effects assumption actually holds; relies only on within-unit variation.

### 1.5 Random Effects (RE) model

- Model: y_it = α + βX_it + (u_i + ε_it). The unit-specific term u_i is treated as a **random draw** that is part of the error.
- **Key assumption:** u_i is **uncorrelated with the regressors**.
- **Estimation:** Generalized Least Squares (GLS), which uses both within and between variation.
- **Advantage:** more **efficient** than FE if the assumption holds; can estimate **time-invariant variables**; saves degrees of freedom.
- **Limitation:** if u_i is correlated with X, RE is **biased and inconsistent**.

### 1.6 Choosing between the three models

| Decision | Test | H0 | If H0 rejected |
|---|---|---|---|
| Pooled vs FE | **F-test** (restricted F) | No individual effects (pooled fine) | Use FE |
| Pooled vs RE | **Breusch-Pagan LM test** | Variance of unit effects = 0 (pooled fine) | Use RE |
| FE vs RE | **Hausman test** | RE is appropriate (u_i uncorrelated with X) | Use FE |

**Typical diagnostic tests on panel models:** heteroskedasticity (modified Wald test), serial correlation (Wooldridge test), cross-sectional dependence (Pesaran CD test). Fixes: robust or clustered standard errors, Driscoll-Kraay standard errors.

### 1.7 FE vs RE one-liner comparison

| | Fixed Effects | Random Effects |
|---|---|---|
| Unit effect | Fixed parameter | Random variable |
| Correlated with X? | Allowed | Not allowed |
| Time-invariant regressors | Cannot be estimated | Can be estimated |
| Efficiency | Less efficient | More efficient (if valid) |
| Estimator | Within / LSDV | GLS |

## 2. Panel Cointegration Tests

### 2.1 Concept

- If variables are **I(1)** individually but a **linear combination is I(0)**, they are **cointegrated**: they share a **long-run equilibrium relationship**, and deviations from it are temporary.
- Cointegration protects against spurious regression and lets us separate **long-run** from **short-run** effects.
- **Workflow:** unit root test (confirm I(1)) → cointegration test → estimate long-run relation and error correction model.

### 2.2 The three tests

**Pedroni (1999, 2004)**

- **Residual-based** (Engle-Granger style): estimate the long-run regression, test whether residuals are stationary.
- Allows **heterogeneity**: different intercepts, slopes and trends across units.
- Gives **seven statistics** in two groups: **within-dimension** (panel statistics; pools the residuals; assumes a common autoregressive root) and **between-dimension** (group statistics; averages unit-wise results; allows individual roots).
- **H0: no cointegration.**
- Conclusion is strong when most of the seven statistics reject H0.

**Kao (1999)**

- **Residual-based** Dickey-Fuller and ADF type tests.
- Allows **unit-specific intercepts** but assumes a **homogeneous (identical) cointegrating slope** across units. This is more restrictive than Pedroni.
- **H0: no cointegration.**

**Westerlund (2007)**

- **Error-correction based**: tests whether the error correction term (speed of adjustment) is significantly different from zero.
- **H0: no error correction, i.e., no cointegration.**
- Four statistics: **Gt, Ga** (group-mean) and **Pt, Pa** (panel).
- Advantages: allows **heterogeneity** and, through **bootstrapped p-values**, handles **cross-sectional dependence**; more powerful as it avoids the common-factor restriction of residual-based tests.

### 2.3 Comparison

| | Pedroni | Kao | Westerlund |
|---|---|---|---|
| Basis | Residual-based | Residual-based | Error-correction based |
| Slope coefficients | Heterogeneous | Homogeneous | Heterogeneous |
| Number of statistics | 7 | 1 main (DF/ADF types) | 4 (Gt, Ga, Pt, Pa) |
| Cross-sectional dependence | Limited | Limited | Handled via bootstrap |
| H0 | No cointegration | No cointegration | No cointegration (no error correction) |

> **Exam tip:** all three share the same H0 (no cointegration). Use several tests together for robustness.

## 3. Panel ARDL (Autoregressive Distributed Lag)

### 3.1 Idea

- ARDL models the dependent variable as a function of its own lags and the current and lagged values of regressors. It is re-parameterised into an **error correction form**, separating the **long-run relationship** from **short-run dynamics** and the **speed of adjustment**.
- **Error Correction Term (ECT):** should be **negative and significant** (between -1 and 0). It shows how fast the system returns to long-run equilibrium after a shock.
- **Advantage:** works with a mix of I(0) and I(1) variables (but not I(2)).
- **Central issue in panel ARDL:** how much heterogeneity to allow across units, and whether to account for cross-sectional dependence.

### 3.2 Mean Group (MG)

- Pesaran and Smith (1995).
- Estimate a **separate ARDL for each unit**, then take the **simple average** of coefficients.
- Allows **full heterogeneity** in both short-run and long-run coefficients.
- **Pro:** consistent when slopes truly differ.
- **Con:** needs reasonably large T; sensitive to outliers; less efficient if some parameters are actually homogeneous.

### 3.3 Pooled Mean Group (PMG)

- Pesaran, Shin and Smith (1999).
- **Intermediate** between pooling and MG: **long-run coefficients are restricted to be equal** across units, while **short-run coefficients, intercepts and speed of adjustment can differ**.
- Estimated by maximum likelihood.
- **Pro:** more efficient than MG if the long-run homogeneity holds (e.g., common technology or economic theory).
- **Con:** inconsistent if long-run homogeneity is false.
- **Choosing MG vs PMG:** **Hausman test**. H0: long-run homogeneity holds (PMG efficient). Failing to reject → use PMG.

### 3.4 Augmented Mean Group (AMG)

- Eberhardt and Teal (2010).
- Designed for **cross-sectional dependence** and **non-stationary data**.
- Step 1: a pooled regression with **year dummies** (first-differenced) is run; the dummy coefficients form a **"common dynamic process"**, which proxies unobserved common factors.
- Step 2: this common process is **added as an extra regressor** in each unit's regression; coefficients are then averaged (as in MG).
- Allows **heterogeneous slopes**; common factors (e.g., global shocks) are accounted for.

### 3.5 Common Correlated Effects Mean Group (CCEMG)

- Pesaran (2006).
- Handles cross-sectional dependence from **unobserved common factors** (global shocks, spillovers) that may also be correlated with the regressors.
- Method: augment each unit's regression with the **cross-sectional averages** of the dependent and independent variables, which act as proxies for the unobserved factors; then take the mean group average.
- **Pro:** robust to unobserved common factors, heterogeneous slopes, non-stationarity.
- **Limitation (static form):** not designed for lagged dependent variables.

### 3.6 Dynamic CCEMG (DCCEMG)

- Chudik and Pesaran (2015).
- Extension of CCEMG to **dynamic models with lagged dependent variables**.
- Adds **lags of the cross-sectional averages** (a suitable number, roughly the cube root of T) so the common factors are properly filtered when the model contains lagged dependent variables.
- Useful when the model is dynamic and has cross-sectional dependence together.

### 3.7 Summary table

| Method | Slope heterogeneity | Long-run coefficients | Cross-sectional dependence | Key idea |
|---|---|---|---|---|
| MG | Yes | Heterogeneous | Not handled | Average of unit-wise ARDLs |
| PMG | Short-run only | **Homogeneous** | Not handled | Pool long-run, free short-run |
| AMG | Yes | Heterogeneous | **Handled** | Common dynamic process from year dummies |
| CCEMG | Yes | Heterogeneous | **Handled** | Add cross-sectional averages |
| DCCEMG | Yes | Heterogeneous | **Handled** (dynamic) | Cross-sectional averages **plus their lags** |

**Logic ladder:** MG (full freedom) → PMG (more efficient via long-run restriction) → AMG, CCEMG (add cross-sectional dependence) → DCCEMG (dynamic versions).

## 4. Dynamic Panel Data Modelling (GMM)

### 4.1 The problem

When the lagged dependent variable (y_{i,t-1}) is a regressor:

- It is **correlated with the unit effect** α_i (since y_{i,t-1} contains α_i), so pooled OLS and RE are biased upward.
- FE (within transformation) creates correlation between the demeaned lag and demeaned error, leading to **Nickell bias**, serious when **T is small**.
- Regressors can also be **endogenous** (reverse causality, measurement error).

**Solution:** use **instrumental variables** in a **Generalized Method of Moments (GMM)** framework. GMM uses moment conditions (assumed zero correlation between instruments and errors) and is suited to **large N, small T** panels.

### 4.2 Difference GMM (Arellano-Bond, 1991)

- **First-difference** the model to remove the unit effect α_i.
- Use **lagged levels** of the variables (y_{t-2} and earlier) as instruments for the differenced lagged dependent variable.
- **Weakness:** if the series is highly persistent (close to a random walk), lagged levels are **weak instruments** for differences. Also loses observations through differencing.

### 4.3 System GMM (Arellano-Bover 1995; Blundell-Bond 1998)

- Combines **two equations**: the **differenced equation** (instrumented by lagged levels) and the **levels equation** (instrumented by **lagged differences**).
- **Advantage:** more instruments, better efficiency and less weak-instrument bias with persistent series; can include time-invariant regressors.
- **Extra assumption:** the first differences of instruments are uncorrelated with the unit effects (a stationarity-type condition on initial observations).

### 4.4 Key diagnostics

| Test | Purpose | What you want |
|---|---|---|
| **Sargan / Hansen J test** | Over-identifying restrictions: are instruments valid? | **Fail to reject H0** (instruments valid). Hansen is robust to heteroskedasticity; Sargan is not. |
| **AR(1) test** | Serial correlation in differenced errors | **Reject** (expected by construction) |
| **AR(2) test** | Serial correlation in differenced errors at order 2 | **Fail to reject** (no second-order autocorrelation; otherwise lag instruments are invalid) |

**Practical issues:** too many instruments (instrument proliferation) weakens the Hansen test, so keep the instrument count below the number of groups, and collapse or limit lags. One-step vs two-step estimators (two-step is more efficient but its standard errors are biased in small samples; use the **Windmeijer correction**).

### 4.5 Difference vs System GMM

| | Difference GMM | System GMM |
|---|---|---|
| Equations | Differenced only | Differenced + levels |
| Instruments | Lagged levels | Lagged levels (for differences) + lagged differences (for levels) |
| Persistent series | Weak instruments problem | Better |
| Efficiency | Lower | Higher |
| Extra assumption | None | Differences uncorrelated with unit effects |

## 5. Method of Moments Quantile Regression (MM-QR)

*Professor's note: focus on the median.*

### 5.1 Why quantile regression?

- OLS estimates the **conditional mean** only: the average effect of X on Y.
- But the effect of X may be **different at different points of the distribution** of Y (e.g., the effect of income on emissions may differ for low-emitting versus high-emitting countries).
- **Quantile regression** (Koenker and Bassett, 1978) estimates the effect of X on the **τ-th conditional quantile** (e.g., 10th, 25th, 50th, 75th, 90th), giving a complete picture of the distribution.

### 5.2 The median (τ = 0.5)

- **Median regression** estimates the **conditional median** by minimizing the sum of **absolute residuals** (Least Absolute Deviations, LAD) instead of squared residuals.
- General quantile regression minimizes an **asymmetric weighted absolute loss** (the check function), putting different weights on positive and negative residuals depending on τ; at τ = 0.5 the weights are equal.
- **Why median over mean?**
  - **Robust to outliers** and heavy-tailed or skewed distributions.
  - Does not require normal errors.
  - Gives a better measure of the "typical" case when the distribution is skewed (like income).
- Median regression is a special case of quantile regression; at the median, MM-QR gives the central tendency effect, which can be compared with the mean (OLS) effect. If the median and mean estimates differ, the distribution is skewed.

### 5.3 MM-QR (Machado and Santos Silva, 2019)

- A quantile regression method for **panel data with fixed effects**, where standard quantile regression struggles (the incidental parameters problem, and fixed effects are not simply additive across quantiles).
- Uses a **location-scale** model: the quantile of Y depends on a **location** part (mean-type effect plus unit fixed effect) and a **scale** part (which governs how the spread of Y varies with X), combined with a quantile-specific term.
- Steps in words: (1) estimate the **location** function (including fixed effects); (2) estimate the **scale** function from the residuals; (3) compute the **τ-th quantile** by combining location and scale with a quantile-specific adjustment.
- **Advantages:**
  - Handles **fixed effects** (unobserved heterogeneity) in a quantile setting.
  - Allows effects to **vary across quantiles**, so it reveals heterogeneity along the distribution (not just average effects).
  - Avoids **crossing quantiles** (a problem in standard quantile regression).
  - Handles **endogenous** variables, and works well with **non-normal, skewed** data.
  - Computationally simpler.
- **Limitation:** relies on the location-scale structure (the assumption that quantile effects come through location and scale).

## 6. Binary Data Modelling: Probit and Logit

### 6.1 Setting

The dependent variable takes only **two values** (1 = event occurs, 0 = it does not): e.g., default or not, adopt technology or not, employed or not.

### 6.2 Why not OLS (Linear Probability Model)?

- Predicted probabilities can fall **outside 0 and 1**.
- Errors are **heteroskedastic** (variance depends on X) and non-normal.
- Assumes a **constant marginal effect**, which is unrealistic for probabilities.

### 6.3 Logit and Probit

- Both model the **probability P(Y = 1 | X)** with an **S-shaped (sigmoid) function** that keeps probabilities between 0 and 1.
- Both are often motivated by a **latent variable** idea: an unobserved continuous propensity y* depends on X; we observe Y = 1 when y* crosses a threshold.
- Both estimated by **Maximum Likelihood Estimation (MLE)**.

| | Logit | Probit |
|---|---|---|
| Link / CDF | **Logistic** distribution | **Standard normal** distribution |
| Error assumption | Logistic errors | Normal errors |
| Tails | Slightly **heavier** | Lighter |
| Interpretation | **Log-odds / odds ratios** are easy | Coefficients in z-score units; no odds ratio |
| Results | Very similar in practice | Very similar in practice |

### 6.4 Interpretation

- **Raw coefficients** show only the **direction** (sign) and significance, not the size of the effect on probability, because the model is nonlinear.
- **Marginal effects** (change in probability for a one-unit change in X) are the meaningful measure; they **depend on the value of X** (reported at the mean, or as average marginal effects).
- In logit, exp(coefficient) is the **odds ratio**.
- Rule of thumb: logit coefficients are roughly 1.6 times probit coefficients, but marginal effects are very similar.

### 6.5 Goodness of fit and testing

- Standard R² is not appropriate; use **pseudo R² (e.g., McFadden)**, **likelihood ratio test**, **classification table** (percent correctly predicted), **Hosmer-Lemeshow test**, ROC curve/AUC.

## 7. Limited Dependent Variables: Tobit (Censored Regression)

### 7.1 The problem

The dependent variable is **observed only over part of its range**. A common case is a **corner solution**: many observations pile up at a limit (often zero) and the rest are continuous (e.g., hours worked, household expenditure on a good, R&D spending, loan amounts).

- **Censored data:** values beyond a limit are recorded **as the limit** (we still observe the X's for those units).
- **Truncated data:** observations beyond the limit are **dropped entirely** (we don't observe them at all).

### 7.2 Why OLS fails

- Running OLS on all data (including the many zeros) or only on the positive values gives **biased and inconsistent** estimates, because the sample is no longer representative of the underlying relationship.

### 7.3 Tobit model (Tobin, 1958)

- Assumes a **latent variable** y* = Xβ + ε, with ε normally distributed.
- We observe y = y* if y* is above the limit (say 0), and y = 0 otherwise.
- Estimated by **Maximum Likelihood**, which combines a **probit-like part** (probability of being at the limit) and a **regression part** (for the uncensored observations).
- **Interpretation:** coefficients describe the effect on the **latent variable**. For policy, we use marginal effects on (a) the probability of being above the limit, (b) the expected value given it is above the limit, and (c) the unconditional expected value (this combines both).

### 7.4 Limitations

- Relies on **normality and homoskedasticity**; violations make the estimates **inconsistent**.
- Assumes the **same process** drives both whether y > 0 (participation) and how much (amount). If they are driven by different factors, use a **two-part model** or the **Heckman selection model**.
- Tobit is suited to censoring, and not to cases where zeros are true "non-participation" decisions made by a different process.

### 7.5 Probit vs Tobit

| | Probit | Tobit |
|---|---|---|
| Dependent variable | Binary (0/1) | Continuous but censored (many at a limit) |
| Information used | Only whether event occurred | Also the amount when above the limit |
| Estimation | MLE | MLE |

## Likely Questions and Answer Outlines

### Section A: MCQ traps

- IPS allows **heterogeneous** roots; LLC assumes **common**. Hadri's null is **stationarity**.
- Hausman H0: **random effects** is appropriate (individual effects uncorrelated with regressors).
- Pedroni, Kao and Westerlund **all** have H0 of **no cointegration**.
- Kao assumes a **homogeneous** cointegrating vector; Pedroni allows heterogeneity.
- PMG restricts **long-run** coefficients to be equal; **short-run** are free.
- ECT should be **negative and significant**.
- AR(2) in GMM should be **insignificant**; Hansen J should be **insignificant** (instruments valid).
- System GMM adds a **levels equation** with lagged **differences** as instruments.
- Median regression minimizes **absolute** deviations.
- Logit uses the **logistic** CDF; probit the **normal** CDF.
- Tobit is for **censored** dependent variables.

### Section B: Short questions (2.5 marks; about 5 to 6 lines)

1. **Differentiate fixed and random effects.** Unit effect fixed vs random; correlation with regressors; efficiency; time-invariant variables; Hausman test.
2. **Why do we test for unit roots in panels?** Spurious regression; decides model choice; first vs second generation; LLC vs IPS.
3. **What is panel cointegration?** Long-run equilibrium among I(1) variables; name the three tests and the common H0.
4. **Difference between MG and PMG.** Full heterogeneity vs long-run homogeneity; efficiency vs consistency; Hausman test.
5. **Why use CCEMG?** Cross-sectional dependence from unobserved common factors; cross-sectional averages; heterogeneous slopes.
6. **What is Nickell bias / why GMM?** Lagged dependent variable with fixed effects; small T; IV solution.
7. **Why median regression over OLS?** Robust to outliers and skewness; absolute deviations; conditional median.
8. **Why is LPM inadequate?** Out-of-range probabilities; heteroskedasticity; constant marginal effects.
9. **Censored vs truncated data.** Limit values recorded vs dropped; Tobit applies to censoring.

### Section C: Long questions (5 marks; about 1 page)

1. **Compare Pooled, Fixed and Random Effects models and explain how you choose among them.** Models and assumptions → pros and cons → F test, Breusch-Pagan LM test, Hausman test → diagnostic tests.
2. **Explain panel cointegration and the Pedroni, Kao and Westerlund tests.** Spurious regression and I(1) → definition → three tests with basis, heterogeneity, statistics, H0 → comparison table → how to use them together.
3. **Explain the Panel ARDL family (MG, PMG, AMG, CCEMG, DCCEMG).** Idea of ARDL and ECT → each estimator → cross-sectional dependence → logic ladder → when to use which.
4. **Explain dynamic panel models and GMM (difference and system).** Nickell bias and endogeneity → Arellano-Bond → Blundell-Bond → Sargan/Hansen and AR tests → pitfalls → comparison.
5. **Explain MM-QR and why quantile (median) regression is useful.** Limits of OLS → quantile and median regression → MM-QR location-scale idea → fixed effects and non-crossing → advantages and limitations.
6. **Explain binary and limited dependent variable models (Logit, Probit, Tobit).** Problems with OLS → how each model works → MLE → marginal effects → differences and limitations.

## One-Page Cheat Sheet

| Topic | One-line essence | Remember |
|---|---|---|
| Panel unit root | Check stationarity before modelling | LLC common, IPS individual, Hadri H0 = stationary; CIPS for dependence |
| Pooled | Ignore panel structure | Biased if heterogeneity exists |
| FE | Unit-specific intercepts | Allows correlation with X; no time-invariant variables |
| RE | Unit effect in the error | Efficient; needs no correlation with X |
| Model selection | F, BP-LM, Hausman | Hausman H0 = RE ok |
| Pedroni | Residual-based, heterogeneous | 7 statistics; H0 no cointegration |
| Kao | Residual-based, homogeneous | Common slope |
| Westerlund | Error-correction based | Gt, Ga, Pt, Pa; bootstrap handles dependence |
| MG | Average of unit ARDLs | Fully heterogeneous |
| PMG | Long-run pooled | Hausman MG vs PMG |
| AMG | Common dynamic process | Year dummies |
| CCEMG | Cross-sectional averages | Unobserved common factors |
| DCCEMG | CCEMG with lags | For dynamic models |
| Difference GMM | First-difference + lagged levels | Weak instruments if persistent |
| System GMM | Difference + levels equations | More efficient |
| GMM tests | Hansen/Sargan, AR(1), AR(2) | J ok, AR(1) sig, AR(2) insig |
| MM-QR | Panel quantile regression with fixed effects | Location-scale; no crossing |
| Median regression | Minimizes absolute deviations | Robust to outliers |
| Logit | Logistic CDF | Odds ratios |
| Probit | Normal CDF | Similar results |
| Tobit | Censored latent variable | MLE; normality; same process for both parts |

## Final tips for exam day

1. **Read the marks.** 2.5 marks = about 5 to 6 well-chosen lines; 5 marks = about one page with a comparison.
2. **Use a fixed template** for each method: *What → Why needed → How → Assumptions → Pros → Cons → Comparison.*
3. **Use small tables** in long answers for comparisons; examiners like them and they save time.
4. **Rephrase in your own words** to stay under the 10% similarity limit; do not copy textbook definitions.
5. **Mention the evolution logic** (each method solves the previous one's problem); it signals big-picture understanding, which is what this course tests.
6. **Give a one-line example** (e.g., economic growth, CO2 emissions, firm investment) wherever you can.
