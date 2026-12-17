# Industrial Engineering Python Project | مشروع بايثون للهندسة الصناعية

## Student & Project Info | بيانات الطالب والمشروع
| Field | Information |
| :--- | :--- |
| **Student Name** | أحمد سعود العتيبي |
| **Student ID** | 44601664 |
| **Project Title** | Assembly Line Balancing Calculator |
| **Python File Name** | line_balancing.py |
| **Source / Reference** | Original project (not copied from a GitHub file), built with the help of Claude AI as documented in Section 3 |

---

## 1. Problem Description | وصف المشكلة والفكرة
An assembly line is divided into workstations. If the work is not shared well, some workers wait while others are overloaded, and the line may miss its demand. This program solves the **assembly line balancing problem**: it groups the tasks into workstations so that the precedence order is respected and no station needs more time than the **takt time** (the time allowed per unit to meet the demand).

The **inputs** are the available time per shift, the demand per shift, and the task list (name, time, predecessors). The **expected outputs** are the takt time, the minimum number of stations, the tasks in each station, the idle time, the line efficiency, the bottleneck station, the maximum possible output, and a comparison of five demand levels.

The built-in example is the assembly of a desk lamp with 10 tasks. The task times are assumed values chosen for this project:

| Task | Description | Time (sec) | Predecessors |
| :-: | :--- | :-: | :-: |
| A | Prepare the base | 40 | - |
| B | Insert power cable | 30 | A |
| C | Mount the arm | 50 | A |
| D | Install the switch | 40 | B |
| E | Fix the lamp holder | 20 | C |
| F | Connect the wires | 45 | D, E |
| G | Attach the shade | 25 | E |
| H | Close the cover | 35 | F, G |
| I | Electrical test | 30 | H |
| J | Clean and pack | 20 | I |

**الملخص بالعربي:** يوزع البرنامج مهام خط التجميع على محطات العمل بحيث لا يتجاوز وقت أي محطة زمن التاكت (Takt Time) مع احترام ترتيب المهام، ثم يحسب كفاءة الخط والوقت الضائع ومحطة الاختناق.

---

## 2. How the Code Works | شرح منطق الكود
* **Inputs (المدخلات):** The user chooses `1` for the desk lamp example or `2` to type other tasks. Then the program asks for the available minutes and the demand per shift. Wrong entries (letters, zero, negative numbers, unknown predecessors) are rejected and asked again.
* **Processing (المعالجة):**
  1. `Takt time = available minutes × 60 ÷ demand`
  2. An `if` condition checks that no single task is longer than the takt time. If one is, the program explains that the line is not possible.
  3. `Minimum stations = total task time ÷ takt time`, rounded up with `math.ceil`.
  4. A `while` loop assigns the tasks with the **Longest Task Time rule**. At each step, a `for` loop finds the tasks whose predecessors are finished and that fit in the remaining station time, and the longest one is chosen. If nothing fits, the station is closed and a new one is opened.
  5. `Efficiency = total task time ÷ (number of stations × takt time) × 100`
  6. `Balance delay = 100 − efficiency`
  7. A `for` loop repeats the balancing for 80 %, 90 %, 100 %, 110 % and 120 % of the demand.
* **Outputs (المخرجات):** A report with the takt time, a table of stations (tasks, time, idle time and a text bar chart of the load), the efficiency, the balance delay, the bottleneck station, the maximum output per shift, a comparison of the actual and minimum number of stations, and a "what if the demand changes?" table.

**How to run:** open `line_balancing.py` in IDLE and press F5. No extra libraries are needed.

**Limitation:** the Longest Task Time rule is a heuristic. It gives a good solution quickly, but it does not always guarantee the smallest number of stations. The program therefore compares its result with the theoretical minimum.

---

## 3. Vibe Coding & AI Prompt Log | سجل استخدام الذكاء الاصطناعي
AI tool used: **Claude**

| # | Goal (الهدف) | Prompt Used (الأمر المستخدم) | What Changed (النتيجة) |
| :-: | :--- | :--- | :--- |
| 1 | Build the first version from the project guidelines | "اقرا ملف الوورد هذا جيدا ، ونفذ ماهو مطلوب بالمشروع وتاكد من كل المطاليب يتم تنفيذها على اكمل وجه" (the guidelines file was attached) | Claude read the guidelines and the template, proposed the line balancing problem, and wrote the first version of `line_balancing.py` and a draft of this report |
| 2 | Complete the remaining requirements and improve the program | "لا تطلب مني شي افعل كل المطاليب بنفسك" (the student name and ID were also given) | Claude chose and added one new feature, the function `print_demand_comparison()`, which shows how the takt time, stations and efficiency change when demand changes by ±20 %. It also tested the program again and completed this report |

---

## 4. Verification & Testing | التحقق اليدوي واختبار النتائج
* **Manual Check (التحقق اليدوي):**

**Test 1: 450 minutes, 300 units**

| Quantity | Step-by-step calculation | Program |
| :--- | :--- | :-: |
| Takt time | 450 × 60 ÷ 300 = 90 sec | 90.00 |
| Total work content | 40+30+50+40+20+45+25+35+30+20 = 335 sec | 335.00 |
| Minimum stations | 335 ÷ 90 = 3.72, rounded up to 4 | 4 |
| Efficiency | 335 ÷ (4 × 90) × 100 = 93.06 % | 93.06 % |
| Balance delay | 100 − 93.06 = 6.94 % | 6.94 % |
| Total idle time | 4 × 90 − 335 = 25 sec | 25.00 |

Task assignment, step by step:

| Station | Steps | Time | Idle |
| :-: | :--- | :-: | :-: |
| 1 | A (40) is the only ready task. Then B (30) and C (50) are ready, and C is longer | 40+50 = 90 | 0 |
| 2 | B (30) is longer than E (20). Then D (40), then E (20) | 30+40+20 = 90 | 0 |
| 3 | F (45) is longer than G (25). Then G. H (35) does not fit in the 20 sec left | 45+25 = 70 | 20 |
| 4 | H (35), I (30), J (20) | 35+30+20 = 85 | 5 |

**Test 2: demand 360 units (120 % row of the comparison table)**

Takt time = 27000 ÷ 360 = 75 sec. Minimum stations = 335 ÷ 75 = 4.47, rounded up to 5.

| Station | 1 | 2 | 3 | 4 | 5 | 6 |
| :--- | :-: | :-: | :-: | :-: | :-: | :-: |
| Tasks | A, B | C, E | D, G | F | H, I | J |
| Time (sec) | 70 | 70 | 65 | 45 | 65 | 20 |

Efficiency = 335 ÷ (6 × 75) × 100 = 74.44 %. The program also gives 6 stations and 74.44 %.

**Test 3: comparing different inputs (450 minutes)**

| Demand | Takt time | Stations | Efficiency | Result |
| :-: | :-: | :-: | :-: | :--- |
| 225 | 120 sec | 3 | 93.06 % | Lower demand, so one station fewer |
| 300 | 90 sec | 4 | 93.06 % | Base case |
| 360 | 75 sec | 6 | 74.44 % | Two more stations and more idle time |
| 600 | 45 sec | - | - | Not possible: task C (50 sec) is longer than the takt time |

**Engineering meaning:** when demand rises, the takt time falls and more stations are needed. Efficiency does not simply rise with demand: it depends on how well the task times fit inside the takt time. At 300 units they fit well (93.06 %). At 360 units many gaps are too small for the next task, so efficiency drops to 74.44 %. At 300 units, stations 1 and 2 are 100 % loaded, so any small delay there reduces the output. At 600 units, task C must be split or done in parallel stations.

* **Execution Screenshot (لقطة شاشة للنتائج):** output of `line_balancing.py` run in IDLE on my computer (choice 1, 450 minutes, 300 units).

  ![Program Output](output.png)
