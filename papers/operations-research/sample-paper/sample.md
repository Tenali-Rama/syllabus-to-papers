---
syllabus: operations-research
run: sample-paper
difficulty: sample
paper_number: 1
marks: not specified in the source
duration_hours: not specified in the source
modules_covered: 5
question_types: [numerical, long-answer, code]
source: '"Sample Questions (Post Mid).pdf" — sample set shared by the professor; transcribed verbatim'
---
# Operations Research — Professor's Sample Questions
**Sample set (post-mid) · 14 questions · answers included**

| Instructions | |
|---|---|
| Source | Sample questions shared by the professor after the midterm; transcribed here exactly as given. |
| Marks and duration | Not allocated in the original; attempt every question under timed, exam-like conditions. |
| Answers | Final answers are given for every question in the Answer Key at the end. Work each question fully before checking. |

---

## Section A — Project Networks: CPM & PERT (3 questions)

**Q1.** A retail company is establishing a new distribution centre. The project manager identified the following activities.

| Activity | Description | Immediate predecessor | Duration (days) |
|---|---|---|---|
| A | Site survey | — | 3 |
| B | Vendor identification | — | 4 |
| C | Layout design | A | 5 |
| D | Utility planning | A | 6 |
| E | Procurement planning | B, C | 4 |
| F | Utility installation | D | 3 |
| G | Final commissioning | E, F | 2 |

Required:
1. Draw the project network.
2. Determine the project completion time.
3. Identify the critical path(s).

---

**Q2.** A logistics company plans to automate a warehouse.

| Activity | Description | Immediate predecessor | Duration (days) |
|---|---|---|---|
| A | Requirement analysis | — | 2 |
| B | Vendor finalization | — | 5 |
| C | System design | A | 4 |
| D | Infrastructure planning | A | 3 |
| E | Equipment procurement | B | 6 |
| F | Software development | C, D | 5 |
| G | Network setup | D | 4 |
| H | System integration | E, F | 3 |
| I | Network testing | G | 2 |
| J | Go-live | H, I | 4 |

Required:
1. Draw the network diagram.
2. Determine the project duration.
3. Identify the critical path(s).

---

**Q3.** A manufacturing firm is implementing a smart factory initiative involving automation, digital integration and technology deployment. Due to uncertainties associated with technology implementation, the project manager has estimated three possible completion times for each activity: optimistic, most likely and pessimistic. The activity details are provided below, with all time estimates expressed in days.

| Activity | Predecessor | Optimistic (o) | Most likely (m) | Pessimistic (p) |
|---|---|---|---|---|
| A | — | 2 | 4 | 6 |
| B | — | 1 | 2 | 3 |
| C | A | 3 | 6 | 9 |
| D | A | 2 | 5 | 8 |
| E | B, C | 1 | 4 | 7 |
| F | D | 3 | 3 | 3 |
| G | E, F | 2 | 5 | 8 |

Required:
1. Calculate the expected completion time and variance of each activity using the PERT method.
2. Draw the project network diagram and identify the critical path.
3. Determine the expected project completion time and standard deviation.
4. Calculate the probability that the project will be completed within 24 days.
5. If management wants to ensure a 95% probability of completing the project before the scheduled deadline, how many days prior to the deadline should the project work commence?

---

## Section B — Maximal Flow (3 questions)

**Q4.** Capacities are shown on the arcs: $S \to A = 10$, $S \to B = 8$, $A \to B = 5$, $A \to T = 7$, $B \to T = 10$. Determine the maximum flow from source $S$ to sink $T$.

---

**Q5.** Arcs: $S \to A = 12$, $S \to B = 10$, $A \to C = 7$, $A \to D = 5$, $B \to C = 6$, $B \to D = 8$, $C \to T = 10$, $D \to T = 9$. Determine the maximum flow.

---

**Q6.** Arcs: $S \to A = 15$, $S \to B = 10$, $A \to C = 9$, $A \to D = 6$, $B \to D = 8$, $C \to D = 3$, $C \to T = 8$, $D \to T = 10$. Determine the maximum flow.

---

## Section C — Game Theory (5 questions)

**Q7.** Payoff matrix for player A:

| | B1 | B2 | B3 |
|---|---|---|---|
| A1 | 4 | 1 | 5 |
| A2 | 2 | 3 | 4 |
| A3 | 3 | 0 | 4 |

Required:
1. Apply the dominance property.
2. Reduce the game.
3. Solve using the algebraic method.

---

**Q8.** Payoff matrix for player A:

| | B1 | B2 | B3 | B4 |
|---|---|---|---|---|
| A1 | 8 | 6 | 7 | 5 |
| A2 | 6 | 4 | 5 | 3 |
| A3 | 9 | 7 | 8 | 6 |
| A4 | 7 | 5 | 6 | 4 |

Required: apply the dominance property and determine the optimal strategies.

---

**Q9.** Payoff matrix for player A:

| | B1 | B2 | B3 | B4 |
|---|---|---|---|---|
| A1 | 5 | 1 | 6 | 7 |
| A2 | 2 | 4 | 3 | 5 |
| A3 | 4 | 0 | 5 | 6 |
| A4 | 1 | 3 | 2 | 4 |

Required:
1. Apply the dominance property.
2. Reduce the matrix.
3. Solve using the algebraic method.

---

**Q10.** Determine the optimal strategies for players A and B and the value of the game using the dominance principle and the algebraic method.

| Player A / Player B | B1 | B2 | B3 |
|---|---|---|---|
| A1 | 8 | 2 | 7 |
| A2 | 3 | 6 | 8 |
| A3 | 2 | 1 | 4 |

---

**Q11.** Determine the optimal strategies for players A and B and the value of the game using the dominance principle and the algebraic method.

| Player A / Player B | B1 | B2 | B3 | B4 |
|---|---|---|---|---|
| A1 | 6 | 4 | 11 | 10 |
| A2 | 5 | 3 | 4 | 1 |
| A3 | 10 | 9 | 5 | 2 |

---

## Section D — LINGO Formulations (2 questions)

**Q12.** An organization transports products from a central warehouse ($S$) to a distribution centre ($T$) through intermediate locations A, B, C and D. The network's arcs carry maximum transportation capacities in units per hour.

![Q12 network: warehouse to distribution centre](q12-network.png)

Formulate the maximal flow problem and write a LINGO program to determine the maximum possible flow from source $S$ to destination $T$.

---

**Q13.** A city traffic management authority wants to maximize the movement of vehicles from an entry point ($S$) to an exit point ($T$) through five intermediate junctions A, B, C, D and E. The directed network indicates the maximum vehicle-handling capacity of each road in hundreds of vehicles per hour.

![Q13 network: traffic flow from entry to exit](q13-network.png)

Formulate the maximal flow problem by considering the flow conservation and road capacity constraints. Develop and execute a LINGO program to determine the maximum number of vehicles that can travel from $S$ to $T$ per hour.

---

## Section E — Game as a Linear Programme (1 question)

**Q14.** Two competing e-commerce companies, Alpha (A) and Beta (B), are planning their pricing strategies for an upcoming festive season. Both companies have three possible strategies: aggressive discounting, moderate discounting and regular pricing.
- If Alpha adopts aggressive discounting, its estimated gains against Beta's aggressive discounting, moderate discounting and regular pricing strategies are ₹2 lakh, ₹3 lakh and ₹7 lakh, respectively.
- If Alpha adopts moderate discounting, its corresponding gains are ₹6 lakh, ₹5 lakh and ₹3 lakh, respectively.
- If Alpha adopts regular pricing, its corresponding gains are ₹2 lakh, ₹4 lakh and ₹6 lakh, respectively.

Construct the payoff matrix, formulate the game as a linear programming problem and solve it using the simplex method. Determine the optimal strategies for both companies and the value of the game.

---

## Answer Key

- **Q1.** Project duration = 14 days. Critical paths: A→C→E→G and A→D→F→G. Critical path length = 14 days.

- **Q2.** Project duration = 18 days. Critical paths: A→C→F→H→J and B→E→H→J. Critical path length = 18 days.

- **Q3.** Critical path: A→C→E→G. Expected project duration: 19 days. Probability of completion within 24 days: 99.65%. Recommended commencement: 23 days before the deadline.

- **Q4.** Maximum flow = 17 units.

- **Q5.** Maximum flow = 19 units.

- **Q6.** Maximum flow = 18 units.

- **Q7.** Optimal strategies: P(A1) = 0.25, P(A2) = 0.75; P(B1) = 0.50, P(B2) = 0.50. Value of the game V = 2.5.

- **Q8.** Optimal strategy for A = pure strategy A3; for B = pure strategy B4. Value of the game = 6. A saddle point exists at (A3, B4).

- **Q9.** Optimal strategies: P(A1) = 1/3, P(A2) = 2/3; P(B1) = 0.50, P(B2) = 0.50. Value of the game V = 3. (Check: A's mix gives 3 against both B1 and B2; 0.5/0.5 would give only 2.5 against B2.)

- **Q10.** Player A: 1/3, 2/3, 0. Player B: 4/9, 5/9, 0. Value of the game: 14/3 = 4.667.

- **Q11.** Player A: 7/13, 0, 6/13. Player B: 0, 8/13, 0, 5/13. Value of the game: 6.308.

- **Q12.** LINGO model (capacities in units/hour):

```lingo
MODEL:
! Objective Function;
MAX = SA + SB;
! Flow Conservation Constraints;
SA = AB + AC + AD;
SB + AB = BC + BD;
AC + BC = CD + CT;
AD + BD + CD = DT;
! Capacity Constraints;
SA <= 12;  SB <= 10;  AB <= 3;   AC <= 8;
AD <= 5;   BC <= 4;   BD <= 7;   CD <= 3;
CT <= 9;   DT <= 11;
END
```

Maximum flow = 20.

- **Q13.** LINGO model (capacities in hundreds of vehicles/hour):

```lingo
MODEL:
! Objective Function;
MAX = SA + SB + SC;
! Flow Conservation Constraints;
SA = AB + AD + AE;
SB + AB + CB = BD + BE;
SC = CB + CE;
AD + BD = DE + DT;
AE + BE + CE + DE = ET;
! Capacity Constraints;
SA <= 12;  SB <= 10;  SC <= 9;   AB <= 3;
AD <= 7;   AE <= 3;   BD <= 4;   BE <= 5;
CB <= 2;   CE <= 6;   DE <= 2;   DT <= 15;
ET <= 15;
END
```

Maximum flow = 25.

- **Q14.** Player A: P = (0.20, 0.60, 0.20). Player B: Q = (0.20, 0.40, 0.40). Value of the game = 4.40.
