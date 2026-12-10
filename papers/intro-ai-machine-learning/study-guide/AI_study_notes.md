<!-- Converted from ai_study_notes.html (qgen handwritten-class-notes digest). Math uses $...$ (KaTeX, pre-rendered at build time). -->

# AI — End-Sem Study Notes

> Built from your handwritten class notes only (the exam content). Slide-only material is left out. Arithmetic was re-checked.

## 1. Neural network basics

- **Learning (definition):** given dataset $D$ and task $T$, a machine learns if, after training, its performance on $T$ improves by $P$ compared with no learning.
- Input to a neural network is always a **vector**. Classification = supervised ML.
- No. of **input neurons** = no. of attributes. No. of **output neurons** = no. of classes.
- ML categories: classification, clustering, association, numeric prediction.
- **Tensor:** an image 16×16 with R, G, B channels = 16×16×3. Scalar = 1 · Vector = $[1,2,3]$ · Matrix = 2-D grid · Tensor = 3-D or more.
- First neural network developed: **Feed Forward Neural Network**. Output $\sigma(z)$ of a layer becomes input to the next.

![A feed-forward network: one input neuron per attribute, one output neuron per class; each layer's output σ(z) feeds the next.](figure-1.svg)

### Single neuron

$$\begin{aligned} z &= (w_1x_1 + w_2x_2) + b_0 \\ \sigma(z) &= \frac{1}{1+e^{-z}} \end{aligned}$$

Example: $x_1=0.2$, $x_2=0.6$, $w_1=0.5$, $w_2=0.3$ → $z = 0.1 + 0.18 = 0.28$, $\sigma(z) \approx 0.569$.

## 2. Worked example: forward pass + backprop

> ⭐ **Margin note in your notes: "15 marks in endterm".** Learn this fully.

**Setup:** inputs $I_1=0.05$, $I_2=0.10$ · targets $O_1=0.01$, $O_2=0.99$ · biases $b_1=0.35$ (hidden), $b_2=0.60$ (output), both with input 1 · sigmoid everywhere.

| Hidden layer weights | Output layer weights |
|----|----|
| $w_1=.15$ ($I_1{\to}h_1$), $w_2=.20$ ($I_2{\to}h_1$)<br>$w_3=.25$ ($I_1{\to}h_2$), $w_4=.30$ ($I_2{\to}h_2$) | $w_5=.40$ ($h_1{\to}O_1$), $w_6=.45$ ($h_2{\to}O_1$)<br>$w_7=.50$ ($h_1{\to}O_2$), $w_8=.55$ ($h_2{\to}O_2$) |

![The worked-example network (2 inputs → 2 hidden → 2 outputs, sigmoid everywhere) with all initial weights, biases and values.](figure-2.svg)

### Step 1 · Forward pass

$$\begin{aligned}
h_1:\; z_1 &= 0.05{\times}0.15 + 0.10{\times}0.20 + 1{\times}0.35 = 0.3775, & h_1 &= \sigma(0.3775) = 0.5932 \\
h_2:\; z_2 &= 0.05{\times}0.25 + 0.10{\times}0.30 + 1{\times}0.35 = 0.3925, & h_2 &= \sigma(0.3925) = 0.596 \\
O_1:\; z_3 &= 0.5932{\times}0.40 + 0.596{\times}0.45 + 1{\times}0.60 = 1.10548, & \text{out}_1 &= \sigma(1.10548) = 0.751 \\
O_2:\; z_4 &= 0.5932{\times}0.50 + 0.596{\times}0.55 + 1{\times}0.60 = 1.2244, & \text{out}_2 &= \sigma(1.2244) = 0.772
\end{aligned}$$

### Step 2 · Error

$$\begin{aligned} E_{\text{total}} &= \tfrac{1}{2}(\text{target}_1-\text{out}_1)^2 + \tfrac{1}{2}(\text{target}_2-\text{out}_2)^2 \\ E_{O_1} &= \tfrac{1}{2}(0.01-0.751)^2 = 0.27481 \\ E_{O_2} &= \tfrac{1}{2}(0.99-0.772)^2 = 0.02356 \\ E_{\text{total}} &= 0.29837 \end{aligned}$$

### Step 3 · Backprop: update $w_5$ (chain rule)

We can't differentiate $E_{\text{total}}$ w.r.t. $w_5$ directly, because $E = f(\text{out}_1)$, $\text{out}_1 = f(\text{net}_1)$, $\text{net}_1 = f(w_5)$. So:

$$\frac{\partial E}{\partial w_5} = \frac{\partial E}{\partial \text{out}_1} \times \frac{\partial \text{out}_1}{\partial \text{net}_1} \times \frac{\partial \text{net}_1}{\partial w_5}$$

$$\begin{aligned}
\frac{\partial E}{\partial \text{out}_1} &= \text{out}_1 - \text{target}_1 = 0.751 - 0.01 = 0.741 \\
\frac{\partial \text{out}_1}{\partial \text{net}_1} &= \text{out}(1-\text{out}) = \frac{e^{-\text{net}}}{(1+e^{-\text{net}})^2} = 0.1868 \quad (\text{net} = 1.1054) \\
\frac{\partial \text{net}_1}{\partial w_5} &= h_1 = 0.5932 \quad (\text{net}_1 = h_1w_5 + h_2w_6 + \text{bias}) \\
\frac{\partial E}{\partial w_5} &= 0.741 \times 0.1868 \times 0.5932 = 0.0821 \\
w_5(\text{new}) &= w_5(\text{old}) - \alpha\cdot\frac{\partial E}{\partial w_5} = 0.40 - 0.1\times 0.0821 = 0.3918 \quad (\alpha = 0.1)
\end{aligned}$$

> Same method for every other weight. For hidden-layer weights the chain is longer (goes back through the output weights). One full forward+backward update = one step; one pass over the whole training set = one **epoch**.

## 3. Training: gradient descent & optimisers

$$\begin{aligned} \theta_{\text{new}} &= \theta_{\text{old}} - \alpha \cdot \frac{\partial L(\theta)}{\partial \theta} \quad \alpha = \text{learning rate (constant)} \\ \theta &= \{W, B\} \;\text{(weights and biases)} \quad L(\theta) = \text{loss function} \end{aligned}$$

- **Epoch:** number of times the algorithm goes through the entire training set. A hyperparameter, usually large.
- **Training loop:** forward pass → compute error → backpropagate → update parameters → repeat.
- **Mini-batch GD:** e.g. ImageNet has 14M images, so train on batches of 32–256. A mini-batch gradient is a good approximation of the full-dataset gradient.
- **Problems with GD:** local minima; very slow on plateaus; gets stuck at saddle points.

### Adaptive learning rate (circled "ADAM" in notes)

$$a_{-1} = 0, \qquad \text{at each step } t:$$

$$\begin{aligned} a_t &= a_{t-1} + g_t^2 && \text{(add square of gradient: keeps history)} \\ \theta_{t+1} &= \theta_t - \frac{\eta}{\sqrt{a_t} + \varepsilon}\cdot g_t && \varepsilon = 10^{-8} \text{ (avoids divide by zero)} \end{aligned}$$

- Idea: **divide the learning rate by the root of past squared gradients**, so the learning rate changes with the situation instead of staying constant, and converges faster.
- ⚠ Strictly, the formula you wrote is AdaGrad. Adam also adds momentum. Write what your notes say; mention "adaptive learning rate" in the answer.

## 4. Loss functions, softmax, activations

### Regression

$$\text{MSE} = \frac{1}{n}\sum (y-\hat{y})^2 \qquad \text{MAE} = \frac{1}{n}\sum \lvert y-\hat{y}\rvert$$

### Classification: cross-entropy

$$L = -\frac{1}{n}\sum_i \sum_k \left[\, y_k \log \hat{y}_k + (1-y_k)\log(1-\hat{y}_k) \,\right]$$

$n$ = no. of samples · $K$ = no. of classes · $y$ = actual label (1 if class $k$ correct, else 0) · $\hat{y}$ = predicted probability.

**Example:** sample 1 ($y=1$, $\hat{y}=0.9$) → $-\log 0.9 = $ **0.105**. Sample 2 ($y=0$, $\hat{y}=0.2$) → $-\log 0.8 = $ **0.223**. Average loss = ½(0.105+0.223) = **0.164**.

### Softmax

- Output layer for **multi-class** classification.
- Turns raw scores $z$ into probabilities in $[0,1]$ that **sum to 1** ($y_1+y_2+y_3 = 1$). Each $y_i = e^{z_i} / \sum e^{z}$.

### Activations

| Function | Formula | Note |
|----|----|----|
| ReLU | $f(x) = \max(0, x)$ | 0 for $x<0$, $x$ for $x>0$ |
| Leaky ReLU | $\alpha x$ for $x<0$, $x$ for $x\ge 0$ | Fixes the "dying ReLU": gradients become 0 and the neuron never activates again |
| Sigmoid | $1/(1+e^{-z})$ | Used in the worked example |

## 5. Overfitting & regularisation

Regularisation makes models more robust and better on unseen data. Four methods: **L1, L2, Dropout, Early stopping**.

$$\begin{aligned} \text{Cost} &= \text{Loss (e.g. binary cross-entropy)} + \text{Regularisation term} \\ \text{L1:}\;\; \text{Cost} &= \text{Loss} + \frac{\lambda}{2m}\sum \lVert w \rVert \\ \text{L2:}\;\; \text{Cost} &= \text{Loss} + \frac{\lambda}{2m}\sum \lVert w \rVert^2 \\ \lambda &= \text{regularisation parameter} \quad m = \text{batch size} \end{aligned}$$

- **Dropout:** a regularisation technique (randomly switches off neurons while training).
- **Early stopping:** a cross-validation strategy. Keep part of the training set as a validation set. When validation performance starts getting worse, stop training immediately.

![Early stopping: stop training where the validation loss bottoms out — after that, training loss keeps falling but the model is overfitting.](figure-5.svg)

## 6. Computer vision & CNN

- Computer vision = building machines that can see. Vision = automating the human visual process; an information-processing task; inverting image formation. (David Marr wrote the first CV textbook.) Tasks include object detection and tracking.
- Image tasks use CNN (Convolutional Neural Network); text tasks use NLP models.

### Why not a plain ANN for images?

- Too much computation.
- Treats nearby pixels the same as pixels far apart.
- Sensitive to the location of an object in the image.

### CNN architecture

Input → Convolution + ReLU → Pooling → Convolution + ReLU → Pooling → Flatten → Fully connected → Softmax

![CNN pipeline: convolutional/ReLU blocks extract features, pooling shrinks them, the flatten + fully-connected layers classify, softmax outputs class probabilities.](figure-3.svg)

### Convolution example

A 5×4 input convolved with a 3×3 kernel gives a 3×2 output (size = $(5-3+1) \times (4-3+1)$). Slide the kernel; multiply and add at each position.

$$\begin{bmatrix} 1 & -1 & 2 & 3 \\ 2 & -2 & 3 & 2 \\ 1 & 2 & 2 & 1 \\ 1 & 1 & 1 & 1 \\ 0 & 2 & 2 & 2 \end{bmatrix} * \begin{bmatrix} 1 & 1 & 1 \\ 1 & 0 & 1 \\ 1 & 1 & 1 \end{bmatrix} = \begin{bmatrix} 12 & 9 \\ 9 & 9 \\ 11 & 13 \end{bmatrix}$$

First cell: $1-1+2+2-0+3+1+2+2 = 12$.

![The 3×3 kernel slides over the 5×4 input; at each position, multiply overlapping values and add them up to get one output cell.](figure-4.svg)

## 7. Natural language processing

**NL** = Syntax + Semantics + Pragmatics + Morphology + Phonology + Lexicon + Context + Discourse + Idioms & figurative expressions.

**NLP** = interaction between computers and humans through natural language: algorithms and models that let machines understand, interpret, generate and respond to human language meaningfully. It sits on 3 subjects: **Computational Linguistics, Cognitive Science, Speech Processing**.

| Level | Meaning | Example | NLP use |
|----|----|----|----|
| Phonetics / Phonology | Sounds | "cat" vs "bat" | Speech recognition |
| Orthography* | Text conventions, punctuation | "Let's eat, Grandma!" vs "Let's eat Grandma!" | Tokenisation, preprocessing |
| Morphology | Word structure | unhappiness = un + happy + ness (prefix, root, suffix); redoing = re + do + ing | Stemming / lemmatisation |
| Syntax | Sentence structure | "The boy kicked the ball" ✓ / "Ball the kicked boy the" ✗ | Parsing |
| Lexical semantics | Word meaning | "bank": river or financial | Word sense disambiguation |
| Compositional semantics | Sentence meaning | "Dog chased cat" vs "Cat chased dog" | Translation |
| Pragmatics | Meaning in context | "Can you open the window?" = a request, not a question about ability | Chatbots infer intent |
| Discourse | Conversation structure | "Where is the meeting?" → "Room 101" | Dialogue systems track context |

> *Your notes write "Ecology"; the standard term is Orthography. Use whichever your professor used.

### Identify the level (in-class questions)

- "Colorless green ideas sleep furiously" → Compositional semantics
- "She go to school everyday" → Syntax
- "I saw her duck" → Lexical semantics
- "Can you pass the salt?" (said in a lecture, no dining context) → Pragmatics-type context mismatch (your notes label it with the text-convention term)

### NLU vs NLG

- **NLU** = Natural Language Understanding (understanding the prompt). **NLG** = Natural Language Generation.
- **NLU is harder than NLG.** The first problem is **ambiguity**.

### Three types of ambiguity

| Type | Meaning | Example |
|----|----|----|
| Lexical | One word, 2+ meanings | "She is looking for a match." "The fisherman went to the bank." |
| Syntactic | One sentence, 2+ structures | "The chicken is ready to eat." "Visiting relatives can be boring." |
| Referential | Pronoun refers to unclear thing | "The boy told his father the theft. He was very upset." (father or boy?) |

### NLTK & corpora

- **NLTK** (Natural Language Toolkit): comprehensive Python library for text processing; popular for NLP.
- **Corpus** = a collection of text, often annotated. Newswire: 500M+ words · Brown Corpus: 1M words of tagged "balanced" text · Penn Treebank: 1M words of parsed WSJ.

### History of NLP

| Year | Milestone |
|----|----|
| 1980 | Statistical revolution: statistical methods + ML (more compute, large corpora). Speech recognition, part-of-speech tagging. |
| 1990 | Corpus-based approaches: probabilistic models (HMMs, Maximum Entropy). WordNet, a large lexical database of English. |
| 2000 | Rise of ML: more advanced techniques such as SVMs. |
| 2020 | Era of LLMs: GPT-3 (OpenAI, 175 billion parameters), T5 (Google). |
| 2023–24 | Multimodal systems (ChatGPT, Claude, Gemini); RLHF (reinforcement learning with human feedback). |
| 2024–25 | DeepSeek; rise of locally trained LLMs. |

## 8. Text classification & preprocessing

Supervised ML: $y = f(x_1 \dots x_n)$, where $y$ is the class (positive/negative) and $x_1 \dots x_n$ are attributes. Example: reviews labelled positive/negative.

### Textual preprocessing steps

Convert to lower case · remove numbers · remove stop words (the, was, at, but…) · remove punctuation / emojis · handle slang · stemming *or* lemmatisation · translate to English · remove extra spaces.

### Tokenisation (N-grams)

Splitting text into tokens. **Unigram**: each word (movie), (was). **Bigram**: (movie, was), (was, amazing). **Trigram**: (movie, was, amazing). N-gram: N is given.

### Stemming vs lemmatisation

|  | Stemming | Lemmatisation |
|----|----|----|
| What | Heuristically chops prefixes/suffixes to get the stem | Morphological analysis to get the dictionary form (lemma) |
| Example | remarkable → remark | temples → temple |
| Tools | Porter (most used), Lancaster, Snowball | WordNet lemmatiser |

### Bag of Words (BoW)

Count how often each term appears. Example: R1 "The movie was amazing", R2 "The movie was kinda boring".

| the | movie | was | amazing | kinda | boring |
|----|----|----|----|----|----|
| 2 | 2 | 2 | 1 | 1 | 1 |

Vector = $[2,2,2,1,1,1]$ (term-frequency matrix). Single review "The movie was amazing. The movie ended well." → the 2, movie 2, was 1, amazing 1, ended 1, well 1 → $[2,2,1,1,1,1]$.

**Limitation:** BoW ignores word order, so "The cat sat on the mat" and "Cat the sat on the mat" look the same, and synonyms ("feline rested on the rug") look different. BoW and TF-IDF capture neither syntax nor semantics.

### TF-IDF

$$\begin{aligned} \text{TF}(t) &= \text{times } t \text{ appears in doc} \; / \; \text{total terms in doc} \\ \text{DF}(t) &= \text{docs containing } t \; / \; \text{total docs} \\ \text{IDF}(t) &= \ln\!\left(\frac{\text{total docs}}{\text{docs containing } t}\right) \\ \text{TF-IDF} &= \text{TF} \times \text{IDF} \end{aligned}$$

**Example:** R1 (20 terms): "A temple like no other one. Incredible contrast between entrance via temple and exit via a long series of shops." R2 (5 terms): "This is very beautiful temple."

| Term | TF R1 | TF R2 | IDF | TF-IDF R1 | TF-IDF R2 |
|----|----|----|----|----|----|
| temple | 2/20 | 1/5 | $\ln(2/2) = 0$ | 0 | 0 |
| via | 2/20 | 0 | $\ln(2/1) = 0.693$ | 0.0693 | 0 |
| like, no, other, one, incredible… (once in R1) | 1/20 | 0 | 0.693 | 0.03465 | 0 |
| this, very, beautiful | 0 | 1/5 | 0.693 | 0 | 0.1386 |

> A word in every document (temple) gets IDF 0, so it carries no weight. Rare words score higher.

## 9. Word embeddings & sequence models

- **Word embedding:** maps words/phrases to vectors of real numbers in a continuous, lower-dimensional space; captures semantic and syntactic info. Similar meaning → close in vector space.
- **Distributional hypothesis:** words that occur in similar contexts tend to have similar meaning.
- **Pre-trained embeddings:** vectors trained earlier on a large text corpus. Key features: semantic similarity, contextual information, **transfer learning** (better generalisation on smaller datasets).
- Vectors are computed over the **entire corpus**, not one context window.

### Three ways to fix BoW / TF-IDF limits

- **Word embeddings:** Word2Vec, GloVe, FastText (dense vectors).
- **Contextual embeddings:** BERT, GPT, ELMo (context-aware).
- **Sequence models:** RNNs and Transformers (consider word sequence).

### Popular models

| Model | Developer | Note |
|----|----|----|
| Word2Vec | Google | CBOW: predicts target word from context. Skip-gram: predicts context from target word. |
| GloVe | Stanford | Global Vectors for Word Representation |
| FastText | Facebook | Improvement on Word2Vec |
| BERT | Google | Bidirectional Encoder Representations from Transformers |
| GPT | OpenAI | Generative Pre-Trained Transformer |

Modern models use **next-token prediction**. Predicting a next word from earlier ones ("Bhomit is eating samosa. His favourite cuisine is ___") uses **Recurrent Neural Networks**: the state from the previous step (day 1) feeds into the next (day 2), as in stock price 500 → 510 → 540.

![An RNN unrolled over three tokens: the hidden state is carried from step to step, so each prediction sees everything before it.](figure-6.svg)

### Dot product & cosine similarity

$$\begin{aligned} a \cdot b &= \sum a_i b_i = \lVert a \rVert \lVert b \rVert \cos\theta \\ \lVert x \rVert &= \sqrt{x_0^2 + x_1^2 + \dots + x_{n-1}^2} \end{aligned}$$

Example: $\text{king} = [2,10,5]$, $\text{queen} = [3,9,6]$:

$$a \cdot b = 2{\times}3 + 10{\times}9 + 5{\times}6 = 126 \qquad \lVert\text{king}\rVert = \sqrt{129}, \;\; \lVert\text{queen}\rVert = \sqrt{126}$$

$$\cos\theta = \frac{126}{\sqrt{129}\cdot\sqrt{126}} \approx 0.988 \;\; \Rightarrow \text{ very similar}$$

![Word embeddings place related words close together in vector space, so meaning relationships become directions (king − man + woman ≈ queen).](figure-7.svg)

## 10. Ethical & responsible AI

> ⭐ **Exam question: ethical AI case.**

- **Explainable AI tools (2):** IBM AI Fairness 360 · Fairness Indicators by Google.
- **EU AI Act:** a comprehensive regulatory framework for AI in the EU. Four risk levels: **unacceptable, high, limited, minimal**, each with obligations/restrictions.

### OECD AI principles (5)

OECD = Organisation for Economic Co-operation and Development; 38 member countries (2024); promotes policies for economic and social well-being.

- Inclusive growth & human-centred values: AI should benefit society and respect human rights
- Transparency & explainability: users must understand how AI operates
- Robustness & security: resilience against misuse or malfunction
- Accountability

> Your handwritten list says 5 principles but names four; the fifth is not in your notes. The OECD's own list also includes "Human rights and democratic values / fairness" and "Safety", so check your slides if your professor stressed a specific fifth.

### UNESCO AI recommendation: key principles

- Human-centred values: AI upholds human dignity and rights
- Accountability: clear responsibility for AI systems' impact
- Inclusiveness: preventing discrimination and bias
- Environmental & social impact: considering environmental costs and societal impacts of AI

> Margin notes in your pages also mention AI policy: EU, OECD, and Niti Aayog (India).

*Unreadable or cut-off parts of the handwritten pages were left out rather than guessed.*
