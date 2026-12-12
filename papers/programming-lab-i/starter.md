# Programming Lab-I: Exam Study Guide
**B.S. Data Science & AI · IIM Sambalpur · ~50 MCQs, same style as the quizzes**

> **How to use this tonight (suggested order)**
> 1. Read **Part 0** (the 10 things the quiz keeps testing) – 10 min
> 2. Do the **Tracing Toolkit** (Part 1) – this is where most marks are (Q6–Q9 style questions)
> 3. Skim Parts 2–4 (concepts: Flask, SQLite, pandas/charts)
> 4. Do the **Quiz Bank** (Part 5) with the answers covered
> 5. Last 15 min: **Cheat Sheet** (Part 6)

---

## PART 0: What the quizzes actually test

Both quiz sets (A and B) have the same 9-question pattern. Expect the exam to be **variations of these**, ~5× over:

| Q | Type | Marks | What it tests | Session |
|---|------|-------|---------------|---------|
| 1 | Read a URL | 1 | Which part is route / port / query string | S1 |
| 2 | Guard clause response | 1 | Bad input → **400 + clear message** (not 200, 404, 500) | S2 |
| 3 | HTTP method | 1 | **GET** = read, **POST** = send/process | S3 |
| 4 | Status code for bad input | 1 | Letters/symbols instead of a number → **400** | S2 |
| 5 | SQL constraint meaning | 1 | PRIMARY KEY / UNIQUE / NOT NULL / CHECK | S3 |
| 6 | Which requests give 400? | 2 | Trace a route with `try/except` + `if` | S2 |
| 7 | Return values of `calculate()` | 2 | Trace `(result, error)` pairs | S2 |
| 8 | JSON output of a route | 3 | Text vs `float()` vs `int()`; string `+` and `*` | S2 |
| 9 | Status codes list for 6 requests | 3 | Defaults, validation, `int("1.5")` fails | S2 |

**The 10 golden rules**
1. URL values **always arrive as TEXT** (strings), even `5`.
2. User mistake → **400**. Wrong address → **404**. Our bug/crash → **500**. Success → **200**.
3. A **guard clause** = check for problems first, return an error early.
4. `GET` reads. `POST` changes/sends. Never change data with a link.
5. `float("abc")` → `ValueError`. `float(None)` → `TypeError`. Both are caught by `except (TypeError, ValueError)`.
6. `int("2.5")` **fails** (ValueError). `int("2")` works. `float("2.5")` works.
7. `"7" + "7"` = `"77"` and `3 * "7"` = `"777"` (strings!). `2.0 + 3` = `5.0`.
8. `PRIMARY KEY` = every row has its own id. `UNIQUE` = no duplicates in that column.
9. `UPDATE` / `DELETE` without `WHERE` hits **every row**.
10. `commit()` saves; without it the change is lost. Use `?` placeholders, never f-strings in SQL.

---

## PART 1: Tracing Toolkit (the high-mark questions)

### 1.1 Trace routine for "which requests get 400?"

For each request, run this checklist **in order** (code order matters!):

```
Step 1: Is each parameter present?          missing → request.args.get() returns None
Step 2: Does float()/int() succeed?         None → TypeError | "abc" → ValueError | "" → ValueError
        → if it fails: 400 (first except block)
Step 3: Does the later "if" rule fail?      (b == 0, qty < 1, pct > 100 ...)
        → if yes: 400
Step 4: Otherwise 200
```

**What each input does to `float()` / `int()`:**

| Input value | `float(x)` | `int(x)` |
|-------------|-----------|----------|
| `"9"` | 9.0 ✅ | 9 ✅ |
| `"2.5"` | 2.5 ✅ | **ValueError** ❌ |
| `"abc"`, `"x"`, `"@#"` | ValueError ❌ | ValueError ❌ |
| `""` (empty, as in `?a=&b=3`) | ValueError ❌ | ValueError ❌ |
| `None` (param missing) | **TypeError** ❌ | **TypeError** ❌ |
| `"0"` | 0.0 ✅ (passes conversion!) | 0 ✅ |

> ⚠️ **Key trap:** `request.args.get("qty", "1")` supplies a **default** when `qty` is missing, so a missing `qty` is **not** an error (→ 200). But `request.args.get("price")` has **no default**, so missing → `None` → `float(None)` → `TypeError` → 400.

### 1.2 Worked example: Quiz Set A, Q6 (`/api/divide`)

```python
try:
    a = float(request.args.get("a"))
    b = float(request.args.get("b"))
except (TypeError, ValueError):
    return jsonify({"error": "a and b must be numbers"}), 400
if b == 0:
    return jsonify({"error": "Cannot divide by zero"}), 400
return jsonify({"result": a / b})
```

| Request | Trace | Status |
|---|---|---|
| (1) `a=9&b=3` | both convert, b≠0 | 200 |
| (2) `a=9&b=0` | converts, **b == 0** | **400** |
| (3) `a=9` | `b` missing → `float(None)` TypeError | **400** |
| (4) `a=x&b=3` | `float("x")` ValueError | **400** |
| (5) `a=0&b=5` | a=0 is fine; only **b** is checked | 200 |

Answer: **(2), (3), (4)** → option **c**. (The trap in option d is thinking `a=0` is a problem.)

### 1.3 Worked example: Set A Q9 (`/api/price`)

```python
price = float(request.args.get("price"))
qty   = int(request.args.get("qty", "1"))     # default "1"
...except → 400
if qty < 1: → 400
return total   # 200
```

| Request | Trace | Status |
|---|---|---|
| (1) `price=12.5&qty=4` | ok | 200 |
| (2) `price=10` | qty defaults to "1" → ok | 200 |
| (3) `price=10&qty=2.5` | `int("2.5")` **ValueError** | 400 |
| (4) `price=abc` | float fails | 400 |
| (5) `price=10&qty=0` | qty < 1 | 400 |
| (6) `qty=3` | price missing → TypeError | 400 |

Answer: **200, 200, 400, 400, 400, 400** → **d**.

### 1.4 Worked example: Set B Q9 (`/api/rent`) – same pattern

Order: `rate=50&days=3` → 200 · `days=0` → 400 (<1) · `rate=50` only → 200 (days defaults to 1) · `days=1.5` → 400 (int fails) · `rate=x` → 400 · `days=2` only → 400 (rate missing). Answer: **200, 400, 200, 400, 400, 400** → **c**.

### 1.5 Worked example: Set B Q6 (`/api/off`)

No default values here, and the `if` only checks `pct > 100`.
(1) price=200&pct=10 → 200 · (2) pct=150 → **400** · (3) pct missing → **400** · (4) price=abc → **400** · (5) price=0&pct=50 → 200 (only `pct > 100` is checked; price 0 is fine).
Answer: **(2), (3), (4)** → **d**.

### 1.6 `calculate()` return-pair tracing (Q7)

```python
def calculate(operation, a_text, b_text):
    if operation not in OPERATIONS:                 # check 1
        return None, "Unknown operation"            # → U
    try:
        a, b = float(a_text), float(b_text)         # check 2
    except (TypeError, ValueError):
        return None, "Please enter two valid numbers"   # → V
    if operation == "divide" and b == 0:            # check 3
        return None, "Cannot divide by zero"        # → Z
    return OPERATIONS[operation](a, b), None        # → N
```

**Order of checks: operation → numbers → divide-by-zero → success.** We want the **second** value of the tuple.

| Call | Why | 2nd value |
|---|---|---|
| `("add","2","3")` | all ok | **N** |
| `("add","2",None)` | `float(None)` TypeError | **V** |
| `("divide","8","0")` | b == 0 | **Z** |
| `("divide","0","8")` | a = 0 is fine, b = 8 | **N** |
| `("modulo","8","3")` | not in OPERATIONS (checked first) | **U** |
| `("power","2","3")` | not in OPERATIONS | **U** |
| `("add","x","3")` | float("x") fails | **V** |
| `("divide","0","9")` | fine | **N** |

> ⚠️ Operation is checked **before** numbers. So `calculate("modulo","x","y")` → **U**, not V.
> Exactly one of the pair is `None`: `(result, None)` or `(None, "error")`.

### 1.7 Text-vs-number JSON tracing (Q8)

```python
a = request.args.get("a")          # STRING
b = float(request.args.get("b"))   # FLOAT
c = int(request.args.get("c"))     # INT
jsonify({"first": a + a, "second": b + c, "third": c * a})
```
For `a=2&b=3&c=4`:
- `a + a` = `"2" + "2"` = **`"22"`** (string concat)
- `b + c` = `3.0 + 4` = **`7.0`** (float + int = float)
- `c * a` = `4 * "2"` = **`"2222"`** (string repeated 4×)

→ `{"first": "22", "second": 7.0, "third": "2222"}`

Set B version (`x=7, y=2, n=3`): `"77"`, `2.0+3 = 5.0`, `3*"7" = "777"` → `{"first": "77", "second": 5.0, "third": "777"}`.

**Rules:** string+string → concatenation · int*string → repetition · float+int → float (shows `.0`) · quotes in JSON mean it's a string.

### 1.8 URL anatomy (Q1)

```
http://  127.0.0.1  :5000  /add  ?a=5&b=3
protocol    host     port  route  query string
(language) (which   (which (which (the details:
            computer) door) service) name=value pairs)
```

| Question | Answer |
|---|---|
| Which part tells Flask **which function** to run? | the **route** (`/add`) |
| Which part carries the **values**? | the **query string** (`?a=4&b=6`) |
| Which part is the port? | `5000` |
| Which part is the host (this computer)? | `127.0.0.1` |

`?a=5&b=3` is just `{'a': '5', 'b': '3'}`, and values are **text**.

---

## PART 2: Project 1 – Calculator Web Service (Sessions 1–2)

### 2.1 The 6-step method (used in every project)
```
1 Understand → 2 Decode → 3 Algorithm → 4 Design → 5 Code → 6 Test
 problem      I/O/rules   plain English  routes,     small     try to
                                        screens,    steps     BREAK it
                                        data
```
> **Rule:** Code is step 5 of 6. Most bugs are really steps 1–4 done carelessly.

**Decode = four questions:** **Inputs → Outputs → Process → Problems.** Every item in "Problems" becomes an `if` in your code.

### 2.2 Client–server (restaurant analogy)
- **Client** = browser/app (customer). **Server** = Flask program (kitchen). **Network** = waiter.
- The client **asks**; the server **answers**. The server never starts the conversation.
- The calculation happens on the **server**. One server serves many clients.

```
 CLIENT (browser) ── REQUEST: "add 5 and 3" ──▶ SERVER (Flask)
                  ◀── RESPONSE: "the answer is 8" ──
```

### 2.3 HTTP status codes

| Code | Meaning | Whose fault | Example |
|---|---|---|---|
| **200** | OK | nobody | `/add?a=5&b=3` |
| **400** | Bad request | the **client** | `/add?a=hello&b=3` (with guard clause) |
| **404** | Not found | the client | `/banana?a=5&b=3` (no such route) |
| **500** | Server crashed | **us (developer)** | unhandled bug, e.g. `float("hello")` with no try/except |

**Memory trick:** 2xx = success · 4xx = **YOU** made a mistake · 5xx = **WE** made a mistake.
**Design rule:** user mistakes → **400 with a clear message, never a crash.**

> Note: *with* a guard clause, bad input gives **400**. *Without* one, the same bad input crashes with **500**.

### 2.4 Vocabulary

| Word | Meaning | Restaurant analogy |
|---|---|---|
| **API** | a service programs can call | the whole menu |
| **Route / Endpoint** | one address inside the service (`/add`) | one dish |
| **Parameters** | details sent with the request | "no onions, extra spicy" |
| **JSON** | tidy text format for answers (looks like a Python dict) | dish plated the standard way |
| **Flask** | Python tool to build routes easily | |
| **Virtual environment (venv)** | private toolbox for ONE project | |

### 2.5 Flask basics
```python
from flask import Flask, request, jsonify
app = Flask(__name__)

@app.route("/")            # connects an address to a Python function
def home():
    return "Hello!"

if __name__ == "__main__":
    app.run(debug=True)    # starts server; Ctrl+C stops it
```
- `request.args.get("a")` → value after `?a=` (a **string**, or `None` if missing)
- `jsonify({...})` → returns JSON. `return jsonify({...}), 400` → JSON + status code
- Server runs at `http://127.0.0.1:5000`
- Setup commands: `python -m venv venv` → activate → `pip install flask requests`. Success = `(venv)` shows in the terminal.

### 2.6 Guard clause pattern
```python
def read_numbers():
    a = request.args.get("a"); b = request.args.get("b")
    if a is None or b is None:
        return None, None, "Please send both a and b"     # check 1: sent?
    try:
        return float(a), float(b), None                   # check 2: numbers?
    except ValueError:
        return None, None, "a and b must be numbers"
```
"Check for problems FIRST and leave early. The happy path stays short."
Divide rule (business rule): `if b == 0: return jsonify({"error": "Cannot divide by zero"}), 400`.

### 2.7 Calculator algorithm (flowchart)
```
Request arrives (/add?a=5&b=3)
        │
 Both a, b sent? ──no──▶ Reply 400 + error
        │yes
 Both numbers?  ──no──▶ Reply 400 + error
        │yes
 Divide by zero? ─yes─▶ Reply 400 + error
        │no
 Calculate result → Reply 200 + JSON
```

### 2.8 API design table

| Route | Inputs | Success (200) | Error (400) |
|---|---|---|---|
| `/add` | a, b | `{"operation":"add","result":8.0}` | `{"error":"..."}` |
| `/subtract` | a, b | `{"operation":"subtract","result":6.0}` | same |
| `/multiply` | a, b | `{"operation":"multiply","result":42.0}` | same |
| `/divide` | a, b (b ≠ 0) | `{"operation":"divide","result":3.0}` | "Cannot divide by zero" |

Errors always have the same shape: `{"error": "message"}`.

### 2.9 Refactor: "One engine, two front doors"
```
 Program (test_client.py) ──▶ /api/<operation> → JSON ──┐
                                                        ├──▶ calculate()  ← ONE place where the rules live
 Person (browser page)    ──▶ /  (home page)  → HTML ───┘
```
Fix a rule once → both doors fixed. Fixes the "copy the same 4 lines in every route" problem.

```python
OPERATIONS = {"add": lambda a,b: a+b, "subtract": lambda a,b: a-b,
              "multiply": lambda a,b: a*b, "divide": lambda a,b: a/b}
```
`OPERATIONS['add'](5, 3)` → `8`. Add `power` in ONE line: `"power": lambda a,b: a**b`.

### 2.10 GET vs POST & web page
- `GET` = "show me the page" (read only). `POST` = "here is my filled form, process it".
- A route that handles both: `@app.route("/", methods=["GET","POST"])`. Without `methods=[...,"POST"]` → **405 Method Not Allowed**.
- Form values: `request.form["a"]` (POST) vs `request.args.get("a")` (URL query).
- HTML files **must** live in a folder named **`templates`** next to `app.py`; `render_template("index.html", result=..., error=...)`.
- Jinja: `{{ value }}` prints · `{% if %}` decides · `{% for %}` repeats.
- Testing with a program: `requests.get(url, params={...})` → `r.status_code`, `r.json()`. Needs **two terminals** (server + client). **Good tests include failures.**

### 2.11 Debug station

| Error | Meaning | Fix |
|---|---|---|
| `ModuleNotFoundError: flask` | Flask not installed in this venv | activate venv, `pip install flask` |
| Address already in use | old server still running | Ctrl+C in the old terminal |
| 404 in browser | typo in address/route | compare URL with `@app.route` |
| Change doesn't appear | file not saved / old server | save & refresh |
| `IndentationError` | inconsistent spaces | 4 spaces under every `def` |

Habit: **read the LAST line of the error first.**

---

## PART 3: Project 2 – Vending Machine App (Sessions 3–6)

*(The class used the **multi-item** version as the final design: 4 tables. The earlier single-item version has 3 tables. Both are covered; know the difference.)*

### 3.1 Why a database?
Variables live in memory; memory is erased when the program stops. A **database** stores data on disk, keeps it safe, and lets many programs read/change it. We use **SQLite**: built into Python (`import sqlite3`), nothing to install, the whole shop is **one file** (`vending.db`). Delete the file → the shop forgets everything.

### 3.2 Database vocabulary
| Term | Meaning |
|---|---|
| Table | a sheet (spreadsheet with rules) |
| Row = Record | one item |
| Column = Field | one fact |
| Schema | the plan of all tables |
| **Primary key (PK)** | id that's **different for every row** so you can point at exactly one |
| **Foreign key (FK)** | a column that points to a row in **another** table |
| UQ | unique |

### 3.3 Data types & constraints

| Word | Meaning | Example |
|---|---|---|
| `INTEGER` | whole number | stock = 50 |
| `REAL` | decimals | price = 22.5 |
| `TEXT` | words **and dates** | name = 'Cola' (dates stored as text: `2026-10-04 15:30:05`) |
| `PRIMARY KEY` | unique id per row | item_id |
| `AUTOINCREMENT` | SQLite hands out next id itself (1, 2, 3…) | |
| `NOT NULL` | value required | name can't be empty |
| `UNIQUE` | no two rows the same in that column | no two items named 'Cola' |
| `CHECK (...)` | rule the value must pass | `CHECK (price > 0)` |
| `DEFAULT` | value used if none given | `DEFAULT 'Snack'` |
| `REFERENCES t(col)` | foreign key | `REFERENCES items(item_id)` |

**Defence in depth:** Python checks first, the database checks last.

> **Quiz-style answers:**
> - `item_id INTEGER PRIMARY KEY` guarantees → *every row has its own id, so one row can be named.*
> - `name TEXT NOT NULL UNIQUE` → *UNIQUE: no two items can share a name* (NOT NULL: name required).
> - `CHECK (price > 0)` → prices can never be zero/negative.
> - A primary key does **not** keep rows alphabetical, and does **not** stop duplicate names.

### 3.4 Finding tables: "underline the nouns"
Business story → nouns → tables: **items** (what we sell), **customer_orders** (what was bought), **reviews** (what they thought), and (multi-item) **order_lines** (items in each order).
The customer is just a **name column** inside the order. If we stored phone/address/history we'd create a `customers` table.

### 3.5 Schema diagrams

**Single-item version (3 tables)**
```
items                customer_orders          reviews
─────                ───────────────          ───────
item_id  PK     ┌──▶ order_id     PK          review_id   PK
name            │    order_no     UQ  ◀────── order_no     FK
category        │    customer_name            rating
price           └─── item_id      FK          comment
stock                quantity                 review_time
                     total_amount
                     order_time
```

**Multi-item version (4 tables), the final design**
```
items (item_id PK, name, category, price, stock)
   ▲  many lines point to 1 item
order_lines (line_id PK, order_no FK, item_id FK, quantity, line_total)
   │  many lines point to 1 order
   ▼
customer_orders (order_id PK, order_no UQ, customer_name, total_amount, order_time)
   ▲  1 review per order
reviews (review_id PK, order_no FK + UNIQUE, rating 1–5, comment, review_time)
```

**Why 4 tables?** An order can hold many items, so `item_id` and `quantity` moved **out of** `customer_orders` into **order_lines**: *one row per item in the order*. `customer_orders` = **one row per order** (who bought, how much). Example: order VM-01 is ONE row in `customer_orders` but TWO rows in `order_lines` (Cola ×2, Chips ×1).

### 3.6 Why store `item_id`, not item name?
- Repeating name/price in every order → price change means editing many rows; a typo 'Colla' creates a second item.
- Pointing to one row in `items` → edit ONE row.
- **But** we still store `total_amount` / `line_total` in the order: **history must not change when prices change.**

### 3.7 Key schema code
```sql
CREATE TABLE IF NOT EXISTS items (
  item_id  INTEGER PRIMARY KEY AUTOINCREMENT,
  name     TEXT    NOT NULL UNIQUE,
  category TEXT    NOT NULL DEFAULT 'Snack',
  price    REAL    NOT NULL CHECK (price > 0),
  stock    INTEGER NOT NULL DEFAULT 0 CHECK (stock >= 0)
);
CREATE TABLE IF NOT EXISTS order_lines (
  line_id    INTEGER PRIMARY KEY AUTOINCREMENT,
  order_no   TEXT NOT NULL REFERENCES customer_orders(order_no),
  item_id    INTEGER NOT NULL REFERENCES items(item_id),
  quantity   INTEGER NOT NULL CHECK (quantity > 0),
  line_total REAL NOT NULL
);
reviews: order_no TEXT NOT NULL UNIQUE REFERENCES ..., rating INTEGER NOT NULL CHECK (rating BETWEEN 1 AND 5)
```
- `UNIQUE (order_no)` in `reviews` enforces **one review per order**.
- `REFERENCES items(item_id)` = foreign key; SQLite refuses a row for an item that doesn't exist.

### 3.8 CRUD

| CRUD | SQL | Manager screen | Example |
|---|---|---|---|
| **C**reate | `INSERT` | Add new item | `INSERT INTO items ...` |
| **R**ead | `SELECT` | List items/feedback | `SELECT * FROM items` |
| **U**pdate | `UPDATE` | Edit price/stock | `UPDATE items SET price = 22 WHERE ...` |
| **D**elete | `DELETE` | Delete item | `DELETE FROM items WHERE ...` |

Hidden rule: checkout = Create an order; review = Create a review.
**`UPDATE` and `DELETE` need a `WHERE`, or they change EVERY row!** (Forgetting WHERE on `UPDATE items SET price=...` wipes every price.)

Other SQL: `WHERE stock > 0` · `ORDER BY price` (add `DESC` for high→low) · `LIMIT 3` (top 3) · `COUNT(*)` · `SUM(stock)` · `GROUP BY`.

### 3.9 Python ↔ SQLite: the five-step pattern
```python
import sqlite3
conn = sqlite3.connect("playground.db")   # 1 open (or create) the file
conn.row_factory = sqlite3.Row            #   read columns by name
cur = conn.cursor()                       # 2 the "pen" that writes SQL
cur.execute("INSERT INTO items (name, price, stock) VALUES (?, ?, ?)", ("Cola", 20, 50))  # 3
conn.commit()                             # 4 SAVE to the file
conn.close()                              # 5 close the door
```
**connect → cursor → execute → commit → close**
- Without `commit()` the change is only in memory and is **lost**.
- **Always use `?` placeholders.** Never build SQL with f-strings + user input (SQL injection: `'; DROP TABLE items; --`). The `?` makes SQLite treat input as **data only**.
- `fetchone()` → one row or `None`. `fetchall()` → list of rows.
- `sqlite3.IntegrityError` = a constraint (UNIQUE / FK / CHECK) was violated → catch it and show a message.
- `database is locked` → connection left open → always `conn.close()`.

### 3.10 App architecture
```
 Customer browser ─▶ Customer module (/shop /order /review) ─┐
                                                             ├─▶ SQLite vending.db
 Manager browser  ─▶ Manager module  (/manager ...)  ────────┘     (items, customer_orders,
                                                                     order_lines, reviews)
```
**One shared database = one shared truth.**

**Roles & what they do**
- **Store Manager:** see items, add, change price/stock, delete, read feedback.
- **Customer:** see available items, order, check out and get an **Order Number**, review using that number.
- Out of scope: login, real payments, photos.

**Decode tables (rules → ifs)**

| Role | Rules | Problems |
|---|---|---|
| Manager | price > 0, stock ≥ 0, name unique | empty name, text as price, duplicate item |
| Customer | name required, qty whole number, qty ≤ stock, total = price × qty | qty 0 / 500, sold out, no name |
| Review | order must exist, one review per order, rating 1–5 | wrong order number, review twice, rating 9 |

### 3.11 Manager routes

| URL | Method | What it does | SQL |
|---|---|---|---|
| `/manager` | GET | list all items | `SELECT * FROM items` |
| `/manager/add` | GET, POST | show form, then save | `INSERT INTO items ...` |
| `/manager/edit/<id>` | GET, POST | show filled form, save | `UPDATE items SET ... WHERE item_id=?` |
| `/manager/delete/<id>` | **POST** | remove one item | `DELETE FROM items WHERE ...` |
| `/manager/feedback` | GET | reviews with item names | `SELECT ... JOIN ...` |

**Rule: GET only reads. POST changes data. Never change data with a link.**

### 3.12 How one page is made (pipeline)
```
Browser asks GET /manager → Flask route function runs → SQLite SELECT rows
        → Template + rows → HTML page back to browser
```
```python
@app.route("/manager")
def manager_items():
    conn = get_connection()
    items = conn.execute("SELECT * FROM items").fetchall()
    conn.close()
    return render_template("manager/items.html", items=items)
```

### 3.13 Jinja templates
| Tool | Purpose |
|---|---|
| `{{ item.name }}` | print a value |
| `{% for item in items %} ... {% endfor %}` | repeat |
| `{% if item.stock < 10 %}low{% endif %}` | decide |
| `{% extends "base.html" %}` + `{% block content %}` | **inheritance**: menu/styling live once in `base.html`; every page extends it |

### 3.14 Forms: GET shows, POST sends
```
Browser GET /manager/add → Flask sends empty form → user types & presses Save
     → Browser POST /manager/add → Flask reads request.form → validate → INSERT → redirect
```
- `<form method="POST">`, `<input name="price">` → read in Python with `request.form.get("price", "")`. **The key is the input's `name="..."`**.
- `.strip()` removes spaces so `'   '` is not a valid name.
- Add and Edit share one validation function (`read_item_form()` returning `(values, None)` or `(None, "message")`) and one template (`item_form.html`).

### 3.15 Add-item algorithm
```
Form submitted → Price a number, stock whole? ──no──┐
              → Name not empty? Price > 0?   ──no──┤→ show form again with error
              → Name already exists?         ─yes──┘
              → INSERT row → Redirect to list
```

### 3.16 POST → Redirect (important habit)
- **Without** redirect: POST saves, page shown is still a POST → press **F5** → browser re-sends the POST → **item saved twice**.
- **With** redirect: after saving, `return redirect("/manager")` → browser does a harmless GET → F5 only repeats the GET.
- `flash("Added Cola")` = one-time message for the **next** page (needs `app.secret_key`); `base.html` prints it.

### 3.17 Route details
- `/manager/edit/<int:item_id>`: part of the URL becomes a Python argument (`/manager/edit/6` calls `manager_edit(6)`).
- `fetchone()` returns `None` if nothing matches → **`abort(404)`**. (e.g. `/manager/edit/9999` → 404.)
- **Delete** can fail with `IntegrityError` if an order still points at the item → friendly message ("set stock to 0 instead"). **The foreign key protects your history.** Delete button is a tiny `<form method="POST">` with `onsubmit="return confirm(...)"`.

### 3.18 JOIN (feedback page)
```sql
SELECT r.rating, r.comment, o.customer_name, i.name AS item_name
FROM reviews r
JOIN customer_orders o ON r.order_no = o.order_no
JOIN items i           ON o.item_id  = i.item_id
ORDER BY r.review_time DESC
```
"Connect two tables **ON the matching key**." (Multi-item version uses `GROUP_CONCAT(i.name, ', ')` to join the items of one order into one text.)

### 3.19 Customer module

**Order Number** `VM-20261004-0007` = shop code + today's date (`%Y%m%d`) + 7th order today (`{count+1:04d}`). Good: unique per day, readable aloud, sorts by date. Weak: two orders at the same instant might clash → `UNIQUE` in DB stops the second.

**Customer journey:** Browse (read items) → Check out (create order) → Receipt (read order).
Routes: `/shop`, `/order` (POST in multi-item; `/order/<int:item_id>` in single-item), `/confirmation/<order_no>`, `/review`.

**Quantity validation trick**
- Single-item: `int("abc")` → ValueError → set `quantity = 0` → one rule `quantity < 1` catches text, zero, negatives.
- Multi-item: blank = not chosen; text/negative → `-1` → rule `quantity < 0`; `0` or blank = not chosen; if nothing chosen → "Please choose at least one item". Input boxes are named `qty_<item_id>`, so **the item id travels in the box name**.

**The guarded UPDATE (very testable!)**
```sql
UPDATE items SET stock = stock - ?
WHERE item_id = ? AND stock >= ?      -- check + subtract in ONE statement
```
- `cur.rowcount` = how many rows changed. **`rowcount == 0`** → the `stock >= ?` test failed → "only N left".
- **Why:** two customers, one last bottle. If you check in Python then update later, both pass the check and stock becomes **−1**. Let the **database decide in one step**.

**All-or-nothing**
- Stock reduction + order row + all order lines saved with **ONE `commit()`**. If anything fails before commit, nothing is saved.
- In multi-item: if one item is short, **`conn.rollback()`** puts back the items already taken.
- `total_amount` / `line_total` stored so later price changes can't alter old orders.

**Receipt route:** fetch order by `order_no`; if `None` → `abort(404)`. (`/confirmation/XYZ` → 404.)

### 3.20 Review module
- A review belongs to **exactly one order**; `UNIQUE(order_no)` in `reviews` enforces one review per order.
- Inputs: order number, rating 1–5, optional comment (empty comment **allowed**).
- Algorithm: **Order exists?** → **Not reviewed yet?** → **Rating 1–5?** → INSERT → thank you. (Look up first, then decide.)
- `order_no = request.form.get("order_no","").strip().upper()` → users type `vm-...` in lowercase, `.upper()` makes it match.
- Two lookups: "does the order exist?", "already reviewed?". `None` = not found.
- Receipt button links to `/review?order_no=...` so the box is pre-filled.

### 3.21 Integration with Blueprints
```
BEFORE: manager app (port 5000) + customer app (port 5001)  → two terminals, two addresses
AFTER : app.py (port 5000) + register_blueprint(manager_bp) + register_blueprint(customer_bp)
```
- **Blueprint** = a plug-in piece of an app.
- Changes: `app = Flask(...)` → `manager_bp = Blueprint("manager", __name__)`; `@app.route` → `@manager_bp.route`. URLs, templates, SQL, logic stay the same.
- Remove the `Flask(...)` line and the `__main__` block from both modules.
- Run with `python app.py`. **404 on a link?** → check both `register_blueprint` lines.

**Folder map**
```
project2/
  app.py         ← starts everything
  manager.py     ← Blueprint: manager
  customer.py    ← Blueprint: customer + review
  database.py    ← connection, init_db, order numbers
  schema.sql     ← the tables
  vending.db     ← data (auto-created)
  templates/  base.html, home.html, manager/ (items, item_form, feedback),
              customer/ (shop, order, confirmation, review)
  test_app.py    ← automatic checks (29 passed, 0 failed)
```

### 3.22 Testing stories
- "Break it on purpose": add duplicate name → error; price −3 / abc → error; stock 2.5 → error; empty name → error; `/manager/edit/9999` → **404**; delete item with orders → refused; qty 500 → "only N left", stock unchanged; wrong order number → clear message / 404; review twice → "already has a review".
- **End-to-end story:** Manager adds Test Bar (stock 5) → customer buys 2 → manager sees stock 3 → review 5★ → feedback shows it → delete refused (has orders) → second review refused.

### 3.23 Debug station (Project 2)

| Message | Usual cause | Fix |
|---|---|---|
| `sqlite3.OperationalError: no such table` | wrong folder / DB not created | run from the project folder; run create_db/`app.py` |
| `sqlite3.IntegrityError: UNIQUE ...` | duplicate name or order number | catch it, show message |
| `jinja2.TemplateNotFound` | wrong template path/folder | folder must be `templates/`; check `manager/items.html` |
| **405 Method Not Allowed** | route lacks `methods=["GET","POST"]` | add the methods list |
| Change disappears after restart | forgot `conn.commit()` | commit after INSERT/UPDATE/DELETE |
| database is locked | connection left open | always `conn.close()` |
| BuildError / 404 on link | module not registered | `app.register_blueprint(...)` |

---

## PART 4: Project 3 – Finding Patterns in Data (Sessions 7–9)

**Tools:** pandas (tables), matplotlib + seaborn (charts). Data: 13 weeks (3 Aug – 1 Nov 2026), **2,982 orders, 6,055 order lines, 1,193 reviews**; 4 tables (items, order_lines, customer_orders, reviews). Dashboard runs on port **5050**.

### 4.1 The 5-step analysis method
```
1 QUESTION → 2 TABLE → 3 CHART → 4 SENTENCE → 5 ACTION
what do I   groupby/   which chart  finding with   what should
want to     pivot/     makes it     a NUMBER from  the shop do?
know?       merge      obvious?     the table
```
Example: Q "when is the shop busiest?" → orders grouped by hour → bars by hour → "Weekday orders peak at 9 am with 3.0 orders a day" → refill before 9 am.

### 4.2 The six chart rules
1. **Title = the finding** ("Energy Drink earns the most"), not "Revenue by item".
2. **Grey + ONE accent colour** (grey = normal, accent = the story).
3. **Sort** bars by size.
4. **Label axes** with units (Rs, orders).
5. **Numbers on bars** if few bars.
6. **Less ink**: remove top/right borders, heavy grids, 3D.

### 4.3 SQL ↔ pandas dictionary (very testable)

| SQL | pandas |
|---|---|
| `SELECT *` | `df` |
| `WHERE price > 20` | `df[df["price"] > 20]` |
| `ORDER BY x DESC` | `df.sort_values("x", ascending=False)` |
| `LIMIT 5` | `df.head(5)` |
| `COUNT(*)` | `len(df)` |
| `SUM(x)` | `df["x"].sum()` |
| `GROUP BY x` | `df.groupby("x")` |
| `JOIN ... ON k` | `a.merge(b, on="k")` |

- **DataFrame** = table in memory (`read_sql`, `read_csv` give you one). **Series** = one column (`df["total_amount"]`).
- One name in brackets → **Series**; list of names (**double brackets**) → **DataFrame**.

### 4.4 First look at any table (5 questions)

| Call | Answers |
|---|---|
| `head()` | what do rows look like? |
| `shape` | (rows, columns) |
| `dtypes` | column types |
| `isna().sum()` | where are the gaps? |
| `describe()` | min, mean, max |

`parse_dates=["order_time"]` makes it a real date so you can use `.dt`.

### 4.5 Key functions
- `.dt.hour`, `.dt.day_name()`, `.dt.date` → parts of a date.
- `groupby` = **split → apply → combine**: `df.groupby("item")["line_total"].sum()` (pick group column, column to add, action). `.size()` counts rows, `.sum()` adds, `.mean()` averages.
- `.agg(["sum","mean","count"])` → several answers per group. `groupby(["category","name"])` → two group columns.
- `merge` = SQL JOIN: `lines.merge(items, on="item_id")`.
- `.value_counts().idxmax()` → most frequent value (e.g. top customer). `.nunique()` → count distinct (e.g. distinct order numbers). `.nlargest(5)` → five biggest.
- `pd.cut(hour, bins=[...], labels=[...])` → time bands. `pivot_table(index, columns, values, aggfunc)`.

### 4.6 Data cleaning: six kinds of dirt

| Dirt | Looks like | Fix | Decision |
|---|---|---|---|
| Spaces & capitals | `'  ASHA '` | `.str.strip().str.title()` | safe |
| Money as text | `'Rs. 60'` | `str.replace` + `pd.to_numeric` | safe |
| Two date formats | `2026-08-10` and `10/08/2026 02:30 PM` | `to_datetime`, one format at a time | **never guess day/month** |
| Missing name | `None` | `.fillna("Unknown")` | **keep the sale** |
| Impossible amount | `-50`, `99999` | keep `0 < amount < 1000` | remove (typing mistake) |
| Duplicate rows | same row twice | `.drop_duplicates()` | remove |

- `errors="coerce"` → a value that can't be converted becomes **NaN** (or NaT for dates) instead of crashing.
- Two formats: `iso.fillna(slash)` → try format 1; where it failed (NaT), fill with format 2.
- **Rule:** fix one kind of dirt per step and **print how many rows changed**.
- Result: **153 rows in → 148 out** (3 duplicates + 2 impossible amounts removed).
- Remove vs label: *is the row wrong, or only a cell?* A missing name is just a cell → label it, don't delete a real sale.

### 4.7 Choosing a chart

| The question | Chart | Code |
|---|---|---|
| Which is biggest? | **Bar chart, sorted** | `ax.barh` / `sns.barplot` |
| How does it change over time? | **Line chart** | `ax.plot` / `sns.lineplot` |
| How are values spread / what's typical? | **Histogram** | `ax.hist` / `sns.histplot` |
| Which values are unusual? | **Box plot** | `sns.boxplot` |
| How do two things combine (hour × weekday)? | **Heatmap** | `sns.heatmap` |
| How many of each kind? | **Count plot** | `sns.countplot` |

Avoid: pie charts with many slices, 3D bars, charts where the reader must guess the number.

### 4.8 matplotlib & seaborn
```python
fig, ax = plt.subplots(figsize=(8, 4.5))   # fig = the page, ax = the drawing area
ax.barh(revenue.index, revenue.values, color=colors)
ax.set_title("finding", loc="left", fontweight="bold")
ax.set_xlabel("Revenue (Rs)")
ax.spines[["top","right"]].set_visible(False)
save(fig, "name.png")
```
- Accent colour: pass a list: `colors = [GREY]*n; colors[-1] = TEAL`.
- `ax.annotate(...)` = words with an arrow on the point you want noticed.
- `ax.axvline(median)` = vertical line. `plt.subplots(1, 2)` = one row, **two charts side by side**.
- **Mean vs median:** median Rs 45, mean Rs 57 → a few big orders pull the mean up → use the **median** for a "typical" order.
- **seaborn**: pass the DataFrame + column names; it groups/averages/colours for you. **`hue=`** splits one chart by a second column. Use both: draw with seaborn, finish with matplotlib (title, labels, save).

| matplotlib | seaborn |
|---|---|
| you group first | can group & average for you |
| full control | good defaults & statistics |
| `ax.bar/plot/hist` | `barplot/lineplot/histplot` |
| colour by hand | `hue=` colours by a column |

- **Box plot reading:** line = median · box = middle half of the sales · whiskers = normal range · dots = unusual sales.
- **Heatmap:** `pivot_table(index="weekday", columns="hour", values="order_no", aggfunc="nunique", fill_value=0)`; darker = more orders.
- Beverages bring **50.1%** of revenue.

### 4.9 The seven hunts & findings

| # | Question | Table | Chart | Finding |
|---|---|---|---|---|
| 1 | What sells at which time of day? | pivot item × time band | heatmap | Coffee = 24% of morning units, Biscuits 21% → restock before 10 am |
| 2 | Do weekends change what people buy? | revenue **per day** by category & is_weekend | bar of % change | **Sweets +82%/day** (Rs 563 weekends vs Rs 309 weekdays); others < 5% |
| 3 | Growing vs fading items? | pivot week × item | line, grey + 2 accents | Orange Juice ↑ (~Rs 600 → 1,700/wk); Peanut Chikki ↓ (~1,300 → 500) |
| 4 | Is there a spike? | one item, revenue per week | bar, accent on spike | normal week ≈ Rs 2,000; weeks 9 & 10 = Rs 4,680 & 5,535 (exam week); week 11 falls back |
| 5 | What is bought together? | pivot order × item (True/False), `.corr()` | heatmap, 0 in the middle | 60% of orders with chips also have cola; only 25% of all orders have cola |
| 6 | Any unusual order? | `describe` quantity, largest values | box plot | 11 Sep, 4 pm "Hostel Party": 12 Cola, 15 Water, 10 Chips → keep (real sales), report totals with & without |
| 7 | Which item do customers like? | merge reviews, one-item orders, mean rating | sorted bar | Energy Drink 2.83★, Noodles 3.42★; rest 3.7–4.2 |

### 4.10 Three analyst traps
1. **Unfair comparison:** 65 weekdays vs 26 weekend days → compare **per day** or as a percent, never raw totals.
2. **Correlation is not cause:** low ratings go with the high price (Energy Drink, Rs 45) → they go together, not proven cause.
3. **One spike is not a trend:** two high weeks then back to normal; a trend stays changed.

### 4.11 Dashboard parts

| Part | Built in |
|---|---|
| Number cards | S7: `sum()`, `nunique()`, `mean()` |
| Category/week filter | S7: `df[df["category"]=="Sweet"]` |
| Seven charts | S8: matplotlib/seaborn |
| "What the data says" | S9: groupby/pivot → sentence with a number |
| The page that shows it | Projects 1 & 2: one Flask route + one template |

*Analysis is not drawing charts. It is asking a good question, getting a fair table, and saying what it means.*

---

## PART 5: Quiz Bank (cover the answers, then check)

### 5A. Original quiz questions with answers

**Set A**
1. In `http://127.0.0.1:5000/add?a=5&b=3`, which part tells Flask WHICH function to run? → **/add**
2. `/divide?a=9&b=0` with guard clause → **400 and a clear error message**
3. HTTP method to only READ data → **GET**
4. Letters instead of a number (guard clause present) → **400**
5. `item_id INTEGER PRIMARY KEY` guarantees → **every row has its own id, so one row can be named**
6. `/api/divide` requests getting 400 → **(2), (3) and (4)**
7. `calculate()` second values for (add 2 3), (add 2 None), (divide 8 0), (divide 0 8), (modulo 8 3) → **N, V, Z, N, U**
8. `/mix?a=2&b=3&c=4` → **`{"first": "22", "second": 7.0, "third": "2222"}`**
9. `/api/price` six requests → **200, 200, 400, 400, 400, 400**

**Set B**
1. Which part carries the VALUES in `/multiply?a=4&b=6` → **?a=4&b=6** (query string)
2. `/add?a=&b=3` with guard clause → **400 and a clear error message**
3. HTTP method to SEND form input to be processed → **POST**
4. Symbols `@#` instead of a number → **400**
5. `name TEXT NOT NULL UNIQUE`: what does UNIQUE guarantee → **no two items can share a name**
6. `/api/off` requests with 400 → **(2), (3) and (4)**
7. `calculate()`: (subtract 9 4), (divide 9 0), (add x 3), (power 2 3), (divide 0 9) → **N, Z, V, U, N**
8. `/join?x=7&y=2&n=3` → **`{"first": "77", "second": 5.0, "third": "777"}`**
9. `/api/rent` six requests → **200, 400, 200, 400, 400, 400**

### 5B. Extra practice MCQs (same style; answers at the end of this part)

**Q1.** In `http://127.0.0.1:5000/subtract?a=10&b=4`, what is `5000`?
a) route b) port c) host d) query string

**Q2.** Which status code means *"the developer's code crashed"*?
a) 200 b) 400 c) 404 d) 500

**Q3.** A user visits `/banana?a=5&b=3` and no such route exists. Status?
a) 200 b) 400 c) 404 d) 500

**Q4.** Which SQL constraint guarantees "price must be positive"?
a) UNIQUE b) CHECK (price > 0) c) PRIMARY KEY d) NOT NULL

**Q5.** `UPDATE items SET price = 0` with no WHERE does what?
a) Changes nothing b) Changes the first row c) Changes every row d) Raises an error

**Q6.** What happens if you forget `conn.commit()` after an INSERT?
a) Row saved anyway b) Change is lost c) Duplicate row d) 404 error

**Q7.** Which statement is the SAFE way to run SQL with user input?
a) `execute(f"SELECT * FROM items WHERE name='{x}'")` b) `execute("SELECT * FROM items WHERE name=?", (x,))` c) string concatenation d) none

**Q8.** A foreign key in `order_lines.item_id` points to…
a) `reviews.rating` b) `items.item_id` c) `order_lines.line_id` d) nothing

**Q9.** Which HTTP method should the delete button use?
a) GET b) POST c) both d) neither

**Q10.** After a successful POST, why do we `redirect`?
a) To make it faster b) So pressing F5 doesn't re-send the POST and save twice c) To delete the form d) Flask requires it

**Q11.** `request.args.get("a")` for `?a=5` returns…
a) int 5 b) float 5.0 c) string `"5"` d) None

**Q12.** `int("2.5")` results in…
a) 2 b) 3 c) 2.5 d) ValueError

**Q13.** `float(None)` raises…
a) ValueError b) TypeError c) KeyError d) nothing

**Q14.** Where must HTML templates be stored in Flask?
a) static b) templates c) html d) any folder

**Q15.** A route without `methods=["GET","POST"]` receives a POST form. Result?
a) 200 b) 404 c) 405 d) 500

**Q16.** `rowcount == 0` after `UPDATE items SET stock = stock - ? WHERE item_id = ? AND stock >= ?` means…
a) order succeeded b) not enough stock c) table missing d) item deleted

**Q17.** Why is a review table `UNIQUE (order_no)`?
a) one review per order b) many reviews per order c) to sort reviews d) to speed up

**Q18.** In the multi-item design, one order with 2 different items has…
a) 2 rows in customer_orders b) 1 row in customer_orders and 2 rows in order_lines c) 2 rows in items d) 1 row in order_lines

**Q19.** `{{ item.name }}` in a Jinja template…
a) repeats a block b) prints a value c) decides d) extends base

**Q20.** `{% extends "base.html" %}` is used for…
a) loops b) template inheritance (shared menu/style) c) database connect d) redirect

**Q21.** In pandas, which is the equivalent of SQL `JOIN ... ON k`?
a) `a.groupby(k)` b) `a.merge(b, on="k")` c) `a.sort_values(k)` d) `a.head(k)`

**Q22.** Best chart to show how revenue changes over time?
a) Pie b) Line c) Box d) Count plot

**Q23.** Best chart to spot **unusual** values?
a) Line b) Box plot c) Bar d) Pie

**Q24.** `pd.to_numeric(x, errors="coerce")` turns an unreadable value into…
a) 0 b) crash c) NaN d) empty string

**Q25.** There are 65 weekdays and 26 weekend days. To compare fairly you should use…
a) raw totals b) per-day values or percent c) only weekday data d) the mean of totals

**Q26.** Which is the best *chart title*?
a) "Revenue by item" b) "Energy Drink earns the most" c) "Chart 1" d) "Bars"

**Q27.** Low ratings for the most expensive item. Correct conclusion?
a) Price causes low ratings b) They go together, but this alone doesn't prove cause c) Delete the item d) Ratings are fake

**Q28.** `df.groupby("item")["line_total"].sum()` does…
a) sorts rows b) total line_total for each item c) counts rows d) removes duplicates

**Q29.** A missing customer name in the messy file should be…
a) row deleted b) labelled "Unknown", sale kept c) filled with 0 d) ignored forever

**Q30.** Which port does the Project 3 dashboard use?
a) 5000 b) 5001 c) 5050 d) 8080

**Answers 5B**
1-b · 2-d · 3-c · 4-b · 5-c · 6-b · 7-b · 8-b · 9-b · 10-b · 11-c · 12-d · 13-b · 14-b · 15-c · 16-b · 17-a · 18-b · 19-b · 20-b · 21-b · 22-b · 23-b · 24-c · 25-b · 26-b · 27-b · 28-b · 29-b · 30-c

### 5C. Mini tracing drills (do these on paper)

**Drill 1.** Route: `a = float(args.get("a")); b = float(args.get("b")); if b == 0 → 400; else 200`.
Which get 400? `(a=1&b=0)` ✔ 400 · `(a=1)` ✔ 400 (None) · `(a=0&b=1)` ✘ 200 · `(a=&b=2)` ✔ 400 (empty string) · `(a=3.5&b=2)` ✘ 200.

**Drill 2.** `x = "3"; y = float("2"); z = int("4")` → `x*z` = `"3333"`; `y+z` = `6.0`; `x+x` = `"33"`.

**Drill 3.** `calculate("divide", "5", "0")` → `(None, "Cannot divide by zero")`; `calculate("sqrt", "x", "0")` → `(None, "Unknown operation")` (operation checked first).

**Drill 4.** Route with `qty = int(request.args.get("qty","1"))`, `if qty < 1: 400`. Requests: `qty=-1` → 400; `qty=1.0` → **400** (`int("1.0")` fails!); `qty=` → 400; none → 200.

---

## PART 6: One-page Cheat Sheet (read this last)

**Status codes:** 200 ok · 400 client's bad input (guard clause) · 404 no such route/row · 405 wrong method (missing `POST` in `methods`) · 500 our crash

**URL:** `protocol :// host : port /route ?name=value&name=value` → values are **text**

**Conversions:** `float("abc")`→ValueError · `float(None)`→TypeError · `int("2.5")`→ValueError · missing param with default → no error · empty string → ValueError · `"2"+"2"="22"` · `4*"2"="2222"` · `float+int` → float

**Methods:** GET = read/show · POST = send/change

**SQL constraints:** PRIMARY KEY (unique id/row) · UNIQUE (no duplicate in column) · NOT NULL (required) · CHECK (rule) · DEFAULT · REFERENCES (foreign key)

**sqlite3 pattern:** `connect → cursor → execute(?...) → commit → close`

**CRUD:** INSERT / SELECT / UPDATE / DELETE (always `WHERE` on UPDATE/DELETE)

**Safety ideas:** `?` placeholders · guard clauses · validate in Python + DB constraints · guarded `UPDATE ... AND stock >= ?` + `rowcount` · one `commit()` for all-or-nothing · `rollback()` when partially failed · redirect after POST

**Flask:** `@app.route` · `request.args` (URL) · `request.form` (POST) · `jsonify` · `render_template` · `redirect` · `flash` · `abort(404)` · `Blueprint` + `register_blueprint` · templates in `templates/` folder

**Jinja:** `{{ }}` print · `{% for %}` repeat · `{% if %}` decide · `{% extends %}` + `{% block %}` inherit

**Project 2 tables:** items · customer_orders · (order_lines) · reviews → single-item = 3 tables; multi-item = 4 tables

**pandas:** `read_sql/read_csv` · `head shape dtypes isna describe` · `df[df.x>3]` · `sort_values` · `groupby().sum/mean/size` · `merge` · `.dt.hour` · `pd.cut` · `pivot_table` · `fillna` · `drop_duplicates` · `to_numeric(errors="coerce")` · `str.strip().str.title()`

**Charts:** sorted **bar** = compare · **line** = over time · **histogram** = spread · **box** = unusual values · **heatmap** = two dimensions · title = finding · grey + one accent

**Traps:** compare per-day not raw totals · correlation ≠ cause · one spike ≠ trend · keep real sales (e.g. Hostel Party) but report with/without

---

## APPENDIX: Project evaluation (in case you get a non-technical question)

- Pair project built over **two weeks**, **20 marks**: **10 for the PPT**, **10 for the completed project**. Presented as a 3-minute demo with a short PPT + questions.
- **Hand-in:** (1) working Flask app started with `python app.py`; (2) SQLite database with required tables/details; (3) two or more user classes (like the vending machine); (4) program must not break, with friendly messages for bad input; (5) one summary page worked out with SQL (`COUNT`, `SUM` or `AVG`); (6) a PPT (no slide limit); (7) a small demo (PPT recording or screenshot-based).
- **Milestones** (two-minute checks at the teacher's desk; no marks lost for being late on a milestone): **Plan** (mission in one sentence, decode table, numbered steps for the risky action, tables & page list on paper) → **Basic algorithm thought** (Input, Output, Process, Problems) → **Hand-in & demo**. Discussion may happen on 22 November.
- **10 project options** (each has a manager side, user side, 2–3 tables, one rule that must never break, one summary, one optional extra), e.g. Library Lending Desk, Lab Slot Booking, Event Registration, Clinic Token Queue, Attendance Tracker, etc. Common risks: **two users asking for the last item/seat**, **double-return/double-cancel must not change the count twice**, **save the cancel and the count in one commit**.

---
*Good luck! If you only have 1 hour: do Part 0 → Part 1 → Part 5A/5B → Part 6.*
