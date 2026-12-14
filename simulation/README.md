# Simulated department: Computing and Technology, Spring 2023 – Fall 2026

This folder builds a complete, realistic history of one department in the OBE
system: three programs, 478 students admitted over eight intakes, 43 teachers
hired as the department grew, 844 course sections, every assessment question
mapped to a CLO, half a million question marks, and transcripts finalized
through the app's own grading code. The simulation ends on **13 December 2026**,
just after the first (SP23) batch sat its 8th-semester finals.

## 1. Rebuilding

Everything is repeatable from scratch with a fixed random seed (`SEED` in
`build_simulation.py`); a rebuild gives the identical database.

```bash
cd University-OBE-Backend
cp db.sqlite3 db.sqlite3.backup-$(date +%Y%m%d-%H%M)   # 1. back up (check the sizes match)
rm db.sqlite3                                            # 2. delete
python manage.py migrate                                 # 3. fresh empty schema
python simulation/build_simulation.py                    # 4. build (about 3 minutes)
python simulation/verify_simulation.py                   # 5. verify, writes realism_report.txt
python manage.py runserver 8000                          # 6. in another terminal, then:
python simulation/make_surveys.py --upload               # 7. survey files, uploaded through the app as QA
```

`make_surveys.py` writes Microsoft Forms style Excel exports to `simulation/surveys/`
(Internship Feedback, summer 2026, SP23 and FA23 batches; Graduating Exit Survey,
December 2026, SP23) and uploads them through `/api/surveys/uploads/`, the same
request as Surveys > Upload Responses. The build itself adds no survey data. After
uploading, set the two uploads' `uploaded_at` to 2026-09-21 and 2026-12-12 and delete
login tokens created after 2026-12-13, or check 15 flags them.

* The generator **refuses to run** if the database already has any user.
* It uses the Django ORM only (no SQL), so pointing `DATABASES` at PostgreSQL is enough to fill PostgreSQL.
* Other options: `--terms N` (stop after N terms), `--db PATH` (another SQLite file), `--dry` (in-memory run for calibration).
* `python simulation/check_content.py` checks the course outlines and question banks without touching the database.
* **Do not commit `db.sqlite3`.** It is about 68 MB now and grows with any extension; GitHub rejects files over 100 MB.

### Files

| Path | Contents |
|---|---|
| `content/institution.py` | Department, programs (vision/mission), the 10 Seoul-Accord GAs, POs and the PO→GA mapping |
| `content/curriculum.py` | Catalog metadata, semester plans, prerequisites, assessment templates, teacher profiles and loads |
| `content/names.py` | 86 male and 86 female given names, 64 surnames, staff names |
| `content/outlines_*.py` | One outline per course code (94): CLOs with Bloom level and GA, 14–16 week plan, assessment blueprint, question bank, rubric pools |
| `content/_dsl.py` | Parser and validator for the outline files |
| `paper.py` | Builds one offering's papers from an outline (question choice, marks, CLO rules) |
| `sim_common.py` | Calendar, term helpers, Django setup |
| `build_simulation.py` | The generator |
| `verify_simulation.py` | Checks 1–19 and the realism report |
| `check_content.py` | Content checks (blueprint rules, bank sizes ≥ 1.6× use per CLO) |
| `realism_report.txt` | Output of the last verification run |

## 2. Logins

Every password is **`zeeshan123`**; nobody is forced to change it.

| Role | Email | Profile |
|---|---|---|
| Department admin | `computing@test.com` (Nadia Hameed) | `DeptAdminProfile` ADM-COMP-001 |
| QA | `qa@test.com` (Khurram Shehzad) | `QAProfile` QA-COMP-001 |
| Admission officer | `admission@test.com` (Saima Rauf) | `AdmissionProfile` ADMN-COMP-001 |
| Django superuser | `admin@test.com` | role `admin`, staff and superuser (`/admin/`) |
| Teachers | `teacher1@test.com` … `teacher43@test.com` (hiring order) | `InstructorProfile` INS-COMP-001 … 043 |
| Students | `student1@test.com` … `student478@test.com` (intake → BSCS, BSAI, BSSE → roll no.) | `Student` + `AdmissionStudent`, reg no. like `SP23-BSCS-001` |

## 3. Counts

| Table | Rows | Table | Rows |
|---|---|---|---|
| User | 525 | InstructorCourse | 844 |
| Department / Program | 1 / 3 | CourseAssignment | 844 |
| GraduateAttribute | 30 | CLO | 3,080 |
| ProgramObjective / POGAMapping | 15 / 36 | OBEQuestion | 27,280 |
| Course (catalog) | 174 | CourseStudent | 15,668 |
| MarksCategory / UnitItem | 1,605 / 1,762 | OBEStudentMark | 504,232 |
| SemesterPlan | 24 | StudentMark | 164,355 |
| AdmissionStudent / Student | 478 / 478 | FinalResult | 12,590 |
| InstructorProfile | 43 | GradeScale, survey tables | 0 |

Teachers: 14 Lecturers, 11 Assistant Professors, 7 Associate Professors, 4 Professors, 7 Lab Engineers.

## 4. Department, programs, GAs and POs

`dept_id='computing'`, name *Computing and Technology*, `direct_weight=80`, with
original vision and mission statements; BSCS, BSAI and BSSE each have their own.
The ten NCEAC/Seoul-Accord GAs exist separately for each program
(`GA-BSCS-1` … `GA-BSSE-10`). Each program has five program-specific POs.

## 5. Curriculum

One catalog `Course` per (code, program); shared codes have identical title,
credits, CLOs and marking structure. `Course.mapped_gas` is the set of GAs its
CLOs map to (from that program's GA rows). Labs end in `L`, are `subtype='lab'`
and offered as `course_type='Lab'`. A prerequisite applies in every program that
teaches the course (one shared outline), e.g. CMC371 needs CMC112 everywhere.
`SemesterPlan` lists every course of a semester, including labs and every elective option.


#### BSCS

| Sem | Courses (credit hours; prerequisite) | Credits |
|---|---|---|
| 1 | CMC111 Programming Fundamentals (3)<br>CMC111L Programming Fundamentals Lab (1)<br>GER111 Application of Information & Communication Technologies (2)<br>GER111L Application of ICT Lab (1)<br>GER121 Functional English (3)<br>GER131 Calculus and Analytic Geometry (3)<br>GER141 Islamic Studies (2)<br>GER151 Applied Physics (2)<br>GER151L Applied Physics Lab (1) | 18 |
| 2 | CMC112 Object Oriented Programming (3; pre CMC111)<br>CMC112L Object Oriented Programming Lab (1; pre CMC111L)<br>CMC121 Digital Logic Design (2)<br>CMC121L Digital Logic Design Lab (1)<br>GER122 Expository Writing (3; pre GER121)<br>GER132 Discrete Structures (3)<br>GER142 Ideology and Constitution of Pakistan (2)<br>MTE111 Multivariable Calculus (3; pre GER131) | 18 |
| 3 | CMC251 Data Structures (3; pre CMC112)<br>CMC251L Data Structures Lab (1; pre CMC112L)<br>CMC222 Computer Organization & Assembly Language (2; pre CMC121)<br>CMC222L COAL Lab (1)<br>MTE212 Probability & Statistics (3)<br>MTE213 Linear Algebra (3)<br>CSC252 Theory of Automata (3; pre GER132)<br>GER261 Introduction to Management (3) | 19 |
| 4 | CMC241 Operating Systems (2; pre CMC251)<br>CMC241L Operating Systems Lab (1)<br>CMC253 Analysis of Algorithms (3; pre CMC251)<br>CMC261 Computer Networks (2)<br>CMC261L Computer Networks Lab (1)<br>CMC331 Database Systems (3; pre CMC251)<br>CMC331L Database Systems Lab (1)<br>MTE221 Technical & Business Writing (3; pre GER122) | 16 |
| 5 | CMC371 Software Engineering (3; pre CMC112)<br>CMC362 Information Security (3; pre CMC261)<br>CSC223 Computer Architecture (3; pre CMC222)<br>CSC354 Compiler Construction (3; pre CSC252)<br>CSC332 Advance Database Management Systems (3; pre CMC331) | 15 |
| 6 | CMC381 Artificial Intelligence (2; pre CMC251)<br>CMC381L Artificial Intelligence Lab (1)<br>CSC382 HCI & Computer Graphics (3)<br>CSC311 Introduction to Marketing (3)<br>Elective I: CSC435 Mobile Application Development **or** CSC321 Embedded Systems (3)<br>Elective II: CSC479 Machine Learning **or** CSC436 Data Warehousing & Data Mining (3) | 15 |
| 7 | CMC491 Final Year Project - I (3)<br>CSC442 Parallel & Distributed Computing (3; pre CMC241)<br>GER462 Technopreneurship (3)<br>GER443 Civics and Community Engagement (3)<br>Elective III: CSC467 Internet of Things **or** CSC478 Routing and Switching (3) | 15 |
| 8 | CMC492 Final Year Project - II (3; pre CMC491)<br>GER463 Professional Practices (3)<br>CSC434 Cloud Computing (3)<br>Elective IV: CSC437 Blockchain Technologies **or** CSC439 Computer Vision (3) | 12 |

#### BSAI

| Sem | Courses (credit hours; prerequisite) | Credits |
|---|---|---|
| 1 | CMC111 Programming Fundamentals (3)<br>CMC111L Programming Fundamentals Lab (1)<br>GER111 Application of Information & Communication Technologies (2)<br>GER111L Application of ICT Lab (1)<br>GER121 Functional English (3)<br>GER131 Calculus and Analytic Geometry (3)<br>GER141 Islamic Studies (2)<br>GER151 Applied Physics (2)<br>GER151L Applied Physics Lab (1) | 18 |
| 2 | CMC112 Object Oriented Programming (3; pre CMC111)<br>CMC112L Object Oriented Programming Lab (1; pre CMC111L)<br>CMC121 Digital Logic Design (2)<br>CMC121L Digital Logic Design Lab (1)<br>GER122 Expository Writing (3; pre GER121)<br>GER132 Discrete Structures (3)<br>GER142 Ideology and Constitution of Pakistan (2)<br>MTE111 Multivariable Calculus (3; pre GER131) | 18 |
| 3 | CMC251 Data Structures (3; pre CMC112)<br>CMC251L Data Structures Lab (1; pre CMC112L)<br>CMC222 Computer Organization & Assembly Language (2; pre CMC121)<br>CMC222L COAL Lab (1)<br>MTE212 Probability & Statistics (3)<br>MTE213 Linear Algebra (3)<br>AIC231 Programming for Artificial Intelligence (2; pre CMC112)<br>AIC231L Programming for AI Lab (1) | 16 |
| 4 | CMC241 Operating Systems (2; pre CMC251)<br>CMC241L Operating Systems Lab (1)<br>CMC331 Database Systems (3; pre CMC251)<br>CMC331L Database Systems Lab (1)<br>CMC381 Artificial Intelligence (2; pre CMC251)<br>CMC381L Artificial Intelligence Lab (1)<br>CMC253 Analysis of Algorithms (3; pre CMC251)<br>MTE221 Technical & Business Writing (3; pre GER122) | 16 |
| 5 | AIC351 Machine Learning (2; pre MTE212, CMC381)<br>AIC351L Machine Learning Lab (1)<br>CMC261 Computer Networks (2)<br>CMC261L Computer Networks Lab (1)<br>CMC371 Software Engineering (3; pre CMC112)<br>AIC352 Knowledge Representation & Reasoning (3; pre CMC381)<br>Elective I: AIC355 Data Visualization **or** AIC356 Fuzzy Logic & Soft Computing (3) | 15 |
| 6 | AIC361 Artificial Neural Networks & Deep Learning (2; pre AIC351)<br>AIC361L ANN & Deep Learning Lab (1)<br>AIC362 Computer Vision (2; pre AIC351)<br>AIC362L Computer Vision Lab (1)<br>AIC363 Natural Language Processing (3; pre AIC351)<br>CMC362 Information Security (3; pre CMC261)<br>Elective II: AIC364 Speech Processing **or** AIC365 Introduction to Robotics (3) | 15 |
| 7 | CMC491 Final Year Project - I (3)<br>AIC471 Reinforcement Learning (3; pre AIC351)<br>GER462 Technopreneurship (3)<br>GER443 Civics and Community Engagement (3)<br>GER261 Introduction to Management (3) | 15 |
| 8 | CMC492 Final Year Project - II (3; pre CMC491)<br>GER463 Professional Practices (3)<br>AIC481 Big Data Analytics (3)<br>Elective III: AIC482 Generative AI **or** AIC483 Explainable AI (3) | 12 |

#### BSSE

| Sem | Courses (credit hours; prerequisite) | Credits |
|---|---|---|
| 1 | CMC111 Programming Fundamentals (3)<br>CMC111L Programming Fundamentals Lab (1)<br>GER111 Application of Information & Communication Technologies (2)<br>GER111L Application of ICT Lab (1)<br>GER121 Functional English (3)<br>GER131 Calculus and Analytic Geometry (3)<br>GER141 Islamic Studies (2)<br>GER151 Applied Physics (2)<br>GER151L Applied Physics Lab (1) | 18 |
| 2 | CMC112 Object Oriented Programming (3; pre CMC111)<br>CMC112L Object Oriented Programming Lab (1; pre CMC111L)<br>CMC121 Digital Logic Design (2)<br>CMC121L Digital Logic Design Lab (1)<br>GER122 Expository Writing (3; pre GER121)<br>GER132 Discrete Structures (3)<br>GER142 Ideology and Constitution of Pakistan (2)<br>MTE111 Multivariable Calculus (3; pre GER131) | 18 |
| 3 | CMC251 Data Structures (3; pre CMC112)<br>CMC251L Data Structures Lab (1; pre CMC112L)<br>CMC371 Software Engineering (3; pre CMC112)<br>SEN231 Software Requirements Engineering (3)<br>MTE212 Probability & Statistics (3)<br>MTE213 Linear Algebra (3)<br>GER261 Introduction to Management (3) | 19 |
| 4 | CMC241 Operating Systems (2; pre CMC251)<br>CMC241L Operating Systems Lab (1)<br>CMC331 Database Systems (3; pre CMC251)<br>CMC331L Database Systems Lab (1)<br>SEN241 Software Design & Architecture (3; pre CMC371)<br>SEN242 Software Construction & Development (2; pre CMC251)<br>SEN242L Software Construction Lab (1)<br>MTE221 Technical & Business Writing (3; pre GER122) | 16 |
| 5 | CMC261 Computer Networks (2)<br>CMC261L Computer Networks Lab (1)<br>CMC253 Analysis of Algorithms (3; pre CMC251)<br>SEN351 Software Quality Engineering (3; pre CMC371)<br>SEN352 Web Engineering (2)<br>SEN352L Web Engineering Lab (1)<br>Elective I: SEN355 Mobile Application Development **or** SEN356 Game Development (3) | 15 |
| 6 | SEN361 Software Project Management (3)<br>SEN362 Human Computer Interaction (3)<br>SEN363 Software Testing (2; pre SEN351)<br>SEN363L Software Testing Lab (1)<br>CMC362 Information Security (3; pre CMC261)<br>CMC381 Artificial Intelligence (2; pre CMC251)<br>CMC381L Artificial Intelligence Lab (1) | 15 |
| 7 | CMC491 Final Year Project - I (3)<br>SEN471 Software Re-engineering (3)<br>GER462 Technopreneurship (3)<br>GER443 Civics and Community Engagement (3)<br>Elective II: SEN472 Cloud Native Application Development **or** SEN473 Agile Software Development (3) | 15 |
| 8 | CMC492 Final Year Project - II (3; pre CMC491)<br>GER463 Professional Practices (3)<br>SEN481 Formal Methods in Software Engineering (3)<br>Elective III: SEN482 DevOps & Continuous Delivery **or** SEN483 Software Metrics & Measurement (3) | 12 |

#### PO → GA matrix


**BSCS**

| PO | GA1 | GA2 | GA3 | GA4 | GA5 | GA6 | GA7 | GA8 | GA9 | GA10 |
|---|---|---|---|---|---|---|---|---|---|---|
| PO1 | ● | ● | ● |  |  |  |  |  |  |  |
| PO2 |  |  | ● | ● | ● |  |  |  |  |  |
| PO3 | ● |  | ● |  |  |  |  |  |  | ● |
| PO4 |  |  |  |  |  | ● | ● |  |  |  |
| PO5 |  |  |  |  |  |  |  | ● | ● |  |

**BSAI**

| PO | GA1 | GA2 | GA3 | GA4 | GA5 | GA6 | GA7 | GA8 | GA9 | GA10 |
|---|---|---|---|---|---|---|---|---|---|---|
| PO1 |  | ● | ● |  | ● |  |  |  |  |  |
| PO2 |  |  | ● | ● | ● |  |  |  |  |  |
| PO3 |  |  |  |  |  |  |  | ● | ● |  |
| PO4 |  |  |  |  |  | ● | ● |  |  |  |
| PO5 | ● |  |  |  |  |  |  |  |  | ● |

**BSSE**

| PO | GA1 | GA2 | GA3 | GA4 | GA5 | GA6 | GA7 | GA8 | GA9 | GA10 |
|---|---|---|---|---|---|---|---|---|---|---|
| PO1 |  | ● | ● | ● |  |  |  |  |  |  |
| PO2 |  |  |  | ● | ● |  |  |  |  |  |
| PO3 |  |  |  |  |  | ● | ● |  |  |  |
| PO4 |  |  |  |  |  |  |  | ● | ● |  |
| PO5 | ● |  |  |  |  |  |  |  |  | ● |

#### GA coverage per course (GAs mapped by the course CLOs; same in every program that teaches the course)

| Course | Title | Template | CLOs | GAs |
|---|---|---|---|---|
| AIC231 | Programming for Artificial Intelligence | T1 | 3 | GA2, GA4, GA5 |
| AIC231L | Programming for AI Lab | L1 | 3 | GA4, GA5, GA6 |
| AIC351 | Machine Learning | T5 | 4 | GA2, GA3, GA4 |
| AIC351L | Machine Learning Lab | L1 | 3 | GA4, GA5, GA6 |
| AIC352 | Knowledge Representation & Reasoning | T1 | 4 | GA2, GA3, GA4 |
| AIC355 | Data Visualization | T1 | 4 | GA2, GA4, GA5, GA7 |
| AIC356 | Fuzzy Logic & Soft Computing | T1 | 4 | GA2, GA3, GA4 |
| AIC361 | Artificial Neural Networks & Deep Learning | T1 | 4 | GA2, GA3, GA4 |
| AIC361L | ANN & Deep Learning Lab | L1 | 2 | GA4, GA5 |
| AIC362 | Computer Vision | T1 | 3 | GA2, GA3, GA4 |
| AIC362L | Computer Vision Lab | L1 | 2 | GA4, GA5 |
| AIC363 | Natural Language Processing | T1 | 4 | GA2, GA3, GA4, GA8 |
| AIC364 | Speech Processing | T1 | 4 | GA2, GA3, GA4, GA5 |
| AIC365 | Introduction to Robotics | T1 | 4 | GA2, GA3, GA4, GA5 |
| AIC471 | Reinforcement Learning | T1 | 4 | GA2, GA3, GA4, GA9 |
| AIC481 | Big Data Analytics | T1 | 4 | GA2, GA4, GA5, GA8 |
| AIC482 | Generative AI | T1 | 4 | GA2, GA3, GA4, GA9 |
| AIC483 | Explainable AI | T1 | 4 | GA2, GA3, GA4, GA9 |
| CMC111 | Programming Fundamentals | T1 | 4 | GA2, GA3, GA4 |
| CMC111L | Programming Fundamentals Lab | L1 | 3 | GA4, GA5, GA6 |
| CMC112 | Object Oriented Programming | T1 | 4 | GA2, GA3, GA4 |
| CMC112L | Object Oriented Programming Lab | L1 | 3 | GA4, GA5, GA6 |
| CMC121 | Digital Logic Design | T2 | 4 | GA1, GA2, GA3 |
| CMC121L | Digital Logic Design Lab | L1 | 3 | GA4, GA5, GA6 |
| CMC222 | Computer Organization & Assembly Language | T1 | 3 | GA2, GA4 |
| CMC222L | COAL Lab | L1 | 2 | GA4, GA5 |
| CMC241 | Operating Systems | T1 | 4 | GA2, GA3, GA4 |
| CMC241L | Operating Systems Lab | L1 | 2 | GA4, GA5 |
| CMC251 | Data Structures | T5 | 4 | GA2, GA3, GA4 |
| CMC251L | Data Structures Lab | L1 | 3 | GA4, GA5, GA6 |
| CMC253 | Analysis of Algorithms | T5 | 4 | GA2, GA3, GA4 |
| CMC261 | Computer Networks | T1 | 4 | GA2, GA3, GA4 |
| CMC261L | Computer Networks Lab | L1 | 3 | GA4, GA5, GA6 |
| CMC331 | Database Systems | T1 | 4 | GA2, GA3, GA4 |
| CMC331L | Database Systems Lab | L1 | 3 | GA4, GA5, GA6 |
| CMC362 | Information Security | T1 | 4 | GA3, GA8, GA9 |
| CMC371 | Software Engineering | T4 | 5 | GA3, GA4, GA6, GA7 |
| CMC381 | Artificial Intelligence | T5 | 4 | GA2, GA3, GA4 |
| CMC381L | Artificial Intelligence Lab | L1 | 3 | GA4, GA5, GA6 |
| CMC491 | Final Year Project - I | F1 | 5 | GA3, GA4, GA6, GA7, GA10 |
| CMC492 | Final Year Project - II | F2 | 5 | GA4, GA5, GA6, GA7, GA9 |
| CSC223 | Computer Architecture | T1 | 4 | GA2, GA3, GA4 |
| CSC252 | Theory of Automata | T2 | 4 | GA1, GA2, GA3 |
| CSC311 | Introduction to Marketing | T3 | 4 | GA7, GA8, GA10 |
| CSC321 | Embedded Systems | T1 | 4 | GA2, GA3, GA4 |
| CSC332 | Advance Database Management Systems | T1 | 4 | GA2, GA3, GA4, GA5 |
| CSC354 | Compiler Construction | T1 | 4 | GA2, GA3, GA4 |
| CSC382 | HCI & Computer Graphics | T4 | 4 | GA3, GA4, GA6 |
| CSC434 | Cloud Computing | T1 | 4 | GA2, GA4, GA5, GA8 |
| CSC435 | Mobile Application Development | T1 | 4 | GA2, GA3, GA4, GA5 |
| CSC436 | Data Warehousing & Data Mining | T1 | 4 | GA2, GA3, GA4, GA5 |
| CSC437 | Blockchain Technologies | T1 | 4 | GA2, GA3, GA4, GA8 |
| CSC439 | Computer Vision | T1 | 4 | GA2, GA3, GA4, GA8 |
| CSC442 | Parallel & Distributed Computing | T1 | 4 | GA2, GA3, GA4, GA5 |
| CSC467 | Internet of Things | T1 | 4 | GA2, GA4, GA5, GA8 |
| CSC478 | Routing and Switching | T1 | 4 | GA2, GA3, GA4, GA5 |
| CSC479 | Machine Learning | T5 | 4 | GA2, GA3, GA4 |
| GER111 | Application of Information & Communication Technologies | T1 | 3 | GA1, GA5, GA8 |
| GER111L | Application of ICT Lab | L1 | 3 | GA4, GA5, GA6 |
| GER121 | Functional English | T3 | 4 | GA7, GA10 |
| GER122 | Expository Writing | T3 | 4 | GA7, GA10 |
| GER131 | Calculus and Analytic Geometry | T2 | 4 | GA1, GA2, GA3 |
| GER132 | Discrete Structures | T2 | 4 | GA1, GA2, GA3 |
| GER141 | Islamic Studies | T3 | 4 | GA8, GA9 |
| GER142 | Ideology and Constitution of Pakistan | T3 | 4 | GA8, GA9 |
| GER151 | Applied Physics | T2 | 4 | GA1, GA2, GA3 |
| GER151L | Applied Physics Lab | L1 | 2 | GA4, GA5 |
| GER261 | Introduction to Management | T3 | 4 | GA6, GA7, GA8, GA10 |
| GER443 | Civics and Community Engagement | T3 | 4 | GA8, GA9 |
| GER462 | Technopreneurship | T3 | 4 | GA6, GA8, GA10 |
| GER463 | Professional Practices | T3 | 4 | GA7, GA8, GA9 |
| MTE111 | Multivariable Calculus | T2 | 4 | GA2, GA3 |
| MTE212 | Probability & Statistics | T2 | 4 | GA1, GA2, GA3 |
| MTE213 | Linear Algebra | T2 | 4 | GA1, GA2, GA3 |
| MTE221 | Technical & Business Writing | T3 | 4 | GA6, GA7, GA10 |
| SEN231 | Software Requirements Engineering | T4 | 5 | GA3, GA4, GA6, GA7 |
| SEN241 | Software Design & Architecture | T4 | 4 | GA3, GA4, GA7 |
| SEN242 | Software Construction & Development | T1 | 4 | GA2, GA3, GA4, GA5 |
| SEN242L | Software Construction Lab | L1 | 3 | GA4, GA5, GA6 |
| SEN351 | Software Quality Engineering | T4 | 4 | GA3, GA4, GA6 |
| SEN352 | Web Engineering | T4 | 4 | GA3, GA4, GA6 |
| SEN352L | Web Engineering Lab | L1 | 3 | GA4, GA5, GA6 |
| SEN355 | Mobile Application Development | T1 | 4 | GA2, GA3, GA4, GA5 |
| SEN356 | Game Development | T1 | 4 | GA2, GA3, GA4, GA5 |
| SEN361 | Software Project Management | T4 | 5 | GA3, GA4, GA6, GA7 |
| SEN362 | Human Computer Interaction | T4 | 4 | GA3, GA4, GA7 |
| SEN363 | Software Testing | T4 | 4 | GA3, GA4, GA6 |
| SEN363L | Software Testing Lab | L1 | 3 | GA4, GA5, GA6 |
| SEN471 | Software Re-engineering | T4 | 4 | GA3, GA4, GA7 |
| SEN472 | Cloud Native Application Development | T1 | 4 | GA2, GA3, GA4, GA5 |
| SEN473 | Agile Software Development | T4 | 4 | GA3, GA4, GA6 |
| SEN481 | Formal Methods in Software Engineering | T4 | 4 | GA2, GA3, GA4, GA6 |
| SEN482 | DevOps & Continuous Delivery | T1 | 4 | GA2, GA3, GA4, GA5 |
| SEN483 | Software Metrics & Measurement | T4 | 4 | GA3, GA4, GA7 |

#### FA26 section states


**Finalized (8th semester, SP23 batch): 15**

AIC481 BSAI (INS-COMP-020), AIC482 BSAI (INS-COMP-002), AIC483 BSAI (INS-COMP-028), CMC492 BSAI (INS-COMP-041), CMC492 BSCS (INS-COMP-041), CMC492 BSSE (INS-COMP-041), CSC434 BSCS (INS-COMP-036), CSC437 BSCS (INS-COMP-029), CSC439 BSCS (INS-COMP-001), GER463 BSAI (INS-COMP-043), GER463 BSCS (INS-COMP-043), GER463 BSSE (INS-COMP-043), SEN481 BSSE (INS-COMP-029), SEN482 BSSE (INS-COMP-032), SEN483 BSSE (INS-COMP-034)

**Returned to the teacher on 12 Dec: 2**

CMC111 BSSE (INS-COMP-029), GER462 BSCS (INS-COMP-039)

**Submitted 11–12 Dec, waiting for the admin: 94**

AIC231L BSAI (INS-COMP-012), AIC351L BSAI (INS-COMP-025), AIC352 BSAI (INS-COMP-021), AIC356 BSAI (INS-COMP-021), AIC361 BSAI (INS-COMP-033), AIC361L BSAI (INS-COMP-025), AIC362L BSAI (INS-COMP-025), CMC111 BSCS (INS-COMP-029), CMC111L BSAI (INS-COMP-006), CMC111L BSCS (INS-COMP-006), CMC111L BSSE (INS-COMP-005), CMC112 BSAI (INS-COMP-033), CMC112 BSCS (INS-COMP-001), CMC112 BSSE (INS-COMP-033), CMC112L BSAI (INS-COMP-012), CMC112L BSCS (INS-COMP-012), CMC112L BSSE (INS-COMP-012), CMC121 BSAI (INS-COMP-035), CMC121 BSCS (INS-COMP-035), CMC121 BSSE (INS-COMP-035), CMC121L BSAI (INS-COMP-006), CMC121L BSCS (INS-COMP-005), CMC121L BSSE (INS-COMP-005), CMC222 BSCS (INS-COMP-016), CMC222L BSAI (INS-COMP-030), CMC241L BSAI (INS-COMP-030), CMC241L BSCS (INS-COMP-030), CMC251 BSAI (INS-COMP-040), CMC251 BSCS (INS-COMP-040), CMC251 BSSE (INS-COMP-041), CMC251L BSAI (INS-COMP-012), CMC253 BSAI (INS-COMP-040), CMC253 BSCS (INS-COMP-042), CMC253 BSSE (INS-COMP-042), CMC261 BSAI (INS-COMP-022), CMC261 BSCS (INS-COMP-022), CMC261 BSSE (INS-COMP-022), CMC261L BSAI (INS-COMP-030), CMC261L BSSE (INS-COMP-030), CMC331L BSAI (INS-COMP-024), CMC331L BSCS (INS-COMP-024), CMC331L BSSE (INS-COMP-024), CMC362 BSAI (INS-COMP-027), CMC362 BSCS (INS-COMP-027), CMC362 BSSE (INS-COMP-027), CMC371 BSCS (INS-COMP-015), CMC371 BSSE (INS-COMP-027), CMC381L BSAI (INS-COMP-025), CMC381L BSCS (INS-COMP-025), CMC381L BSSE (INS-COMP-025), CMC491 BSAI (INS-COMP-016), CMC491 BSCS (INS-COMP-021), CMC491 BSSE (INS-COMP-042), CSC252 BSCS (INS-COMP-016), CSC321 BSCS (INS-COMP-035), CSC354 BSCS (INS-COMP-016), CSC436 BSCS (INS-COMP-035), CSC442 BSCS (INS-COMP-036), CSC467 BSCS (INS-COMP-022), CSC478 BSCS (INS-COMP-022), GER111 BSAI (INS-COMP-001), GER111L BSAI (INS-COMP-005), GER111L BSCS (INS-COMP-005), GER111L BSSE (INS-COMP-005), GER121 BSSE (INS-COMP-010), GER122 BSAI (INS-COMP-010), GER122 BSCS (INS-COMP-010), GER122 BSSE (INS-COMP-010), GER132 BSAI (INS-COMP-013), GER132 BSCS (INS-COMP-013), GER132 BSSE (INS-COMP-013), GER141 BSAI (INS-COMP-004), GER141 BSCS (INS-COMP-004), GER141 BSSE (INS-COMP-004), GER151L BSAI (INS-COMP-006), GER151L BSCS (INS-COMP-006), GER151L BSSE (INS-COMP-006), GER261 BSAI (INS-COMP-039), GER443 BSAI (INS-COMP-038), GER443 BSCS (INS-COMP-038), GER443 BSSE (INS-COMP-038), GER462 BSAI (INS-COMP-039), GER462 BSSE (INS-COMP-039), SEN231 BSSE (INS-COMP-015), SEN241 BSSE (INS-COMP-015), SEN242 BSSE (INS-COMP-021), SEN242L BSSE (INS-COMP-024), SEN351 BSSE (INS-COMP-027), SEN352L BSSE (INS-COMP-024), SEN361 BSSE (INS-COMP-015), SEN363 BSSE (INS-COMP-033), SEN363L BSSE (INS-COMP-024), SEN472 BSSE (INS-COMP-036), SEN473 BSSE (INS-COMP-001)

**Active (marks entered, not submitted): 63**

AIC231 BSAI (INS-COMP-034), AIC351 BSAI (INS-COMP-028), AIC355 BSAI (INS-COMP-028), AIC362 BSAI (INS-COMP-031), AIC363 BSAI (INS-COMP-031), AIC364 BSAI (INS-COMP-031), AIC365 BSAI (INS-COMP-031), AIC471 BSAI (INS-COMP-037), CMC111 BSAI (INS-COMP-037), CMC222 BSAI (INS-COMP-009), CMC222L BSCS (INS-COMP-017), CMC241 BSAI (INS-COMP-009), CMC241 BSCS (INS-COMP-009), CMC241 BSSE (INS-COMP-009), CMC241L BSSE (INS-COMP-017), CMC251L BSCS (INS-COMP-017), CMC251L BSSE (INS-COMP-017), CMC261L BSCS (INS-COMP-017), CMC331 BSAI (INS-COMP-020), CMC331 BSCS (INS-COMP-020), CMC331 BSSE (INS-COMP-020), CMC371 BSAI (INS-COMP-026), CMC381 BSAI (INS-COMP-032), CMC381 BSCS (INS-COMP-032), CMC381 BSSE (INS-COMP-032), CSC223 BSCS (INS-COMP-009), CSC311 BSCS (INS-COMP-019), CSC332 BSCS (INS-COMP-020), CSC382 BSCS (INS-COMP-026), CSC435 BSCS (INS-COMP-002), CSC479 BSCS (INS-COMP-028), GER111 BSCS (INS-COMP-002), GER111 BSSE (INS-COMP-034), GER121 BSAI (INS-COMP-003), GER121 BSCS (INS-COMP-003), GER131 BSAI (INS-COMP-008), GER131 BSCS (INS-COMP-007), GER131 BSSE (INS-COMP-007), GER142 BSAI (INS-COMP-011), GER142 BSCS (INS-COMP-011), GER142 BSSE (INS-COMP-011), GER151 BSAI (INS-COMP-007), GER151 BSCS (INS-COMP-008), GER151 BSSE (INS-COMP-007), GER261 BSCS (INS-COMP-019), GER261 BSSE (INS-COMP-043), MTE111 BSAI (INS-COMP-014), MTE111 BSCS (INS-COMP-014), MTE111 BSSE (INS-COMP-014), MTE212 BSAI (INS-COMP-018), MTE212 BSCS (INS-COMP-018), MTE212 BSSE (INS-COMP-008), MTE213 BSAI (INS-COMP-007), MTE213 BSCS (INS-COMP-018), MTE213 BSSE (INS-COMP-018), MTE221 BSAI (INS-COMP-023), MTE221 BSCS (INS-COMP-023), MTE221 BSSE (INS-COMP-023), SEN352 BSSE (INS-COMP-026), SEN355 BSSE (INS-COMP-002), SEN356 BSSE (INS-COMP-026), SEN362 BSSE (INS-COMP-034), SEN471 BSSE (INS-COMP-037)


## 6. Assessment

### Templates (category %, units × marks per unit)

| Template | Used for | Weighted categories |
|---|---|---|
| T1 | PF, OOP, COAL, OS, DB, CN, InfoSec, Architecture, ADBMS, Compiler, PDC, Cloud, ICT, AI/SE programming courses, most electives | Assignments 10 (3×10), Quizzes 10 (3×10), Class Project 10 (1×20), Mid 25 (1×30), Final 45 (1×50) |
| T2 | Calculus, Multivariable, Discrete, Prob & Stats, Linear Algebra, Automata, Physics, DLD | Assignments 10 (3×10), Quizzes 15 (4×10), Mid 25 (1×30), Final 50 (1×50) |
| T3 | English, Expository Writing, T&BW, Islamic, Ideology, Civics, Management, Marketing, Technopreneurship, Professional Practices | Assignments 10 (2×10), Quizzes 10 (3×10), Presentation 10 (1×10), Class Participation 5 (1×5), Mid 25, Final 40 |
| T4 | SE, Requirements, Design & Architecture, Quality, Web Eng, SPM, HCI, Testing, Re-engineering, Agile, Formal Methods, Metrics, HCI & CG | Assignments 10 (2×10), Quizzes 10 (3×10), Class Project 15 (1×25), Presentation 5 (1×10), Mid 20, Final 40 |
| T5 | Data Structures, Algorithms, AI, Machine Learning (AIC351, CSC479) | Assignments 10 (2×10), Quizzes 10 (3×10), PBL 10 (1×20), Mid 25, Final 45 |
| L1 | every lab | Lab Performance 20 (6×10), Lab Reports 10 (4×10), Open Ended Lab 10 (1×20), Project 15 (1×25), Viva 5 (1×10), Mid 15 (1×25), Final 25 (1×40) |
| F1 | CMC491 | Presentation 20 (proposal defence), Other Activities 20 (literature review & SRS), Mid 20 (1×30), Final 40 (1×50) |
| F2 | CMC492 | Class Project 30 (2×25), Presentation 10, Mid 20, Final 40 |

Every catalog course has all category rows of the frontend list for its type
(`THEORY_CATEGORY_NAMES` / `LAB_CATEGORY_NAMES`), in that order, unused ones at
0%/0 units. Unit weightages split evenly (33.3/33.3/33.4, 16.7×4 + 16.6×2, …);
`passing = total/2`. Grading system is `ready1` everywhere.

### Rules applied to every offering's papers (enforced in `paper.py`, re-checked by the verifier)

* Each question maps to exactly one CLO, taken from its unit's blueprint (`UnitItem.mapped_clos`), and a unit's questions cover all its CLOs.
* Questions per unit: quiz 2–3, assignment 2–3, mid 4–5, final 6–8, project/OEL/PBL 3–4 criteria, presentation 2–3, participation 1, lab task 2–3, lab report 1–2, viva 2, FYP evaluations 4–6.
* Marks are integers or halves and add up exactly to the unit total.
* Quizzes/assignments follow the weekly outline; the Mid covers only CLOs first taught before mid-term week (at least 2); the Final covers every CLO and **gives more marks per CLO, on average, to CLOs first taught after the mid**.
* Every CLO has at least 3 questions in at least 2 categories. Teamwork, communication and ethics CLOs are assessed by rubric criteria, presentations, projects and essay/case questions only.
* No question text repeats inside an offering; the Mid and Final of a course+program differ from the previous term's. Banks hold at least 1.6× what one offering uses, per CLO and pool.
* `OBEQuestion.frontend_id` = `q-<ms timestamp a few days before the assessment>-<4 base36 chars>`; `order` follows the order the papers were set (by assessment date).

## 7. Calendar

| | Spring | Fall |
|---|---|---|
| Admission accounts | 10–25 Jan | 10–25 Aug |
| Course assignments created | 26–31 Jan | 26–31 Aug |
| Classes | 1 Feb – 22 May | 1 Sep – 27 Nov |
| Mid terms | 23–27 Mar | 12–16 Oct |
| Finals | 25 May – 5 Jun | 30 Nov – 10 Dec |
| Teachers submit | 6–14 Jun | 11–20 Dec |
| Admin finalizes | 15–25 Jun | 21–31 Dec |

Teachers join 1–3 weeks before their first term. All timestamps are office hours,
Pakistan time; nothing is later than 13 Dec 2026, 10:00 PKT. Assessment dates are
spread over the teaching weeks (e.g. assignments at 28/58/86% of the term).

## 8. Assumptions and modelling choices

* **Prerequisites** are per course code (shared outline), the union of what the spec lists for any program.
* **Offering ids** use a lower-case term (`course-assigned-CMC111-INS-COMP-001-bscs-spring-2023`), exactly as the admin's "assign teacher" action creates them; the teacher dashboard finds them without making duplicates.
* **Academic probation**: a student whose CGPA (latest graded attempt of each course, W excluded) is below 2.00 at the start of a term is on probation for it: at most 15 credit hours, with up to 3 retakes taken first. 31 active students are on probation after FA26.
* **Enrolment each term**: up to 2 retakes (3 on probation; oldest curriculum semester first), then every unattempted course of the student's current and earlier semesters whose prerequisites are passed; if over 21 credit hours (15 on probation), the highest-semester courses are deferred. A deferred or blocked course is taken in a later term with a junior batch. A W counts like an F for retaking. Retakes get a performance boost (students prepare better); a third attempt is allowed if needed (rare).
* **Electives**: each batch splits roughly 38/62 to 62/38 when it reaches the slot; stronger students lean slightly to CSC479 Machine Learning, SEN472 Cloud Native, etc. (`ELECTIVE_ABILITY_BIAS`).
* **Dropouts**: 0–3 per program intake (0: 30%, 1: 38%, 2: 22%, 3: 10%; 30 in all, 6.3%), chosen among the weakest students (most F/W, then lowest average) after their 1st (55%), 2nd (35%) or 3rd semester. The FA26 intake has none yet (they are in their first term). A dropout's records stay.
* **Withdrawn**: students withdraw around the mid term without sitting it, so they have marks only for assessments dated before the mid-term exam (none for the Mid or later). **Absent**: no Final rows; their missing marks count as 0.
* **Marks**: per question, a mean by category (sessionals high, quizzes, mid, final lower) plus course difficulty, Bloom level, teacher leniency, an offering effect, a batch effect, the student's ability and trend, a per-course affinity, and **zero-sum CLO effects** that make some CLOs harder without moving course totals: a per-offering CLO difficulty, a GA difficulty (problem analysis, design and life-long learning harder; teamwork, ethics and communication easier), each student's lasting strength or weakness per GA (same in every course), and a per-student CLO unevenness that is small for strong students and large for weak ones. Question marks are lumpy (per-question spread 0.30), as on real papers. Rounded to 0.5. About 4% of assignment units are not submitted (stored 0); about 2.5% of students leave the last final question blank.
* **Results moderation**: if more than 30% of a section of 8+ students would fail, the teacher re-marks the final more generously (at most +4 marks per student) until no more than 25% fail. 1–7 sections a term.
* **Generous teachers** (top fifth by leniency) lift 1–2 students from 57–59.9% to just over 60% with 0.5–2 marks on one sessional item, which leaves a visible bump at the pass line.
* **The simulation's own total** is used only to pick near-pass students and for the moderation rule; the build asserts it equals the app's `_sheet_course_total` for every student. All stored grades come from `_finalize_offering`.
* **Teachers**: hired by area (CS, maths, English, Islamic/Pakistan studies, management, labs) whenever demand exceeds typical loads, toward a mix of ~38% Lecturers, 32% Assistant, 18% Associate and 12% Professors; designation is chosen so minimum loads stay feasible. Each teacher has a specialisation profile of related courses (at most 8) and keeps their courses across terms unless the load needs rebalancing (min-cost assignment with continuity costs). Lab Engineers teach only labs, and all labs are taught by Lab Engineers. The Islamic/Pakistan studies area needed a second and third teacher once GER142 and GER443 started, since one person could not carry nine sections.
* **FA26 8th semester**: submitted on 11 Dec and finalized on 12 Dec (expedited for the graduating batch), so `_graduated_batches` lists SP23 for all three programs.
* **CGPA in the realism report** uses the latest attempt of each course (replacement policy) and excludes W. The app's `StudentSummaryView` instead averages every attempt, including failed ones and the unfinished FA26 courses.
* `last_login` is set to a plausible recent time for every user (before 13 Dec 2026, 10:00).

**Missed and badly taught GAs.** A student sometimes never gets a course's GA (likely
for weak students, rare for strong ones): its questions drop by 0.45 and the other GAs
make it up, so totals and grades don't move. In 15% of sections one GA's topics go
badly for the whole class (drop 0.6). So some courses don't attain a GA (e.g. 36/37)
even for graduates counted at their best attempt.

## 9. FA26 state

Finalized: all 15 8th-semester sections. Submitted and waiting: 94 of the other 159
(59%). Returned on 12 Dec: 2. Active (marks entered, not submitted): 65. The full
list is in section 5 (*FA26 section states*). Returned sections:

| Section | Teacher | Note |
|---|---|---|
| `course-assigned-CMC111-INS-COMP-029-bsse-fall-2026` | teacher29@test.com (Lecturer) | "Assignment 3 marks of FA26-BSSE-012 do not match the marked copy uploaded on the LMS. Please recheck and resubmit." |
| `course-assigned-GER462-INS-COMP-039-bscs-fall-2026` | teacher39@test.com (Lecturer) | "Mid term Q4 marks of FA23-BSCS-010 look wrong. The total on the answer script does not match the mark sheet. Please recheck against the answer script and resubmit." |

## 10. Test guide

| What to look at | Account | Notes |
|---|---|---|
| Top student | `student29@test.com` — SP23-BSAI-012 Aqib Hashmi | CGPA 3.92 |
| Average student | `student27@test.com` — SP23-BSAI-010 Nauman Tareen | CGPA 2.88 (batch median) |
| Struggling student | `student54@test.com` — SP23-BSSE-017 Zohaib Mehmood | CGPA 1.84 (lowest of the SP23 batch; on probation) |
| Failed and retook with juniors | `student186@test.com` — FA24-BSCS-014 Tehreem Butt | CMC222: F (38.33) in Fall-2025, A (88.30) in Spring-2026 with the FA25 batch |
| Long backlog | FA25-BSAI-005 | 9 courses still failed after FA26: the worst case |
| Blocked by a prerequisite, and a withdrawal | `student76@test.com` — FA23-BSAI-001 | Withdrew from CMC112L in Spring-2024 (W), retook it in Fall-2024 (B+); CMC251L, planned for Fall-2024, slipped to Spring-2025 |
| Absent from a final | `student77@test.com` — FA23-BSAI-002 | Absent in CMC112 Spring-2024 → F; retaken in Fall-2024 (C+) |
| Dropout | `student67@test.com` — FA23-BSCS-012 Muneeb Saeed | Left after Fall-2023 (an F and a W); no enrolment after that term |
| SP23 graduate | `student1@test.com` — SP23-BSCS-001 | Whole history plus finalized 8th semester |
| FA26 first-semester student | `student438@test.com` — FA26-BSAI-001 | First term only, nothing finalized yet |
| Lecturer | `teacher7@test.com` — Shayan Saeed | Five active FA26 maths sections, nothing submitted yet |
| Lab engineer | `teacher5@test.com` — Danish Mirza | Six FA26 lab sections, all submitted; past courses back to SP23 |
| Teacher with a returned section | `teacher29@test.com`, `teacher39@test.com` | The returned section is back on their dashboard with the note |
| Department admin | `computing@test.com` | Finalize/return FA26 submissions; course assignments list with rosters |
| QA | `qa@test.com` | GA, PO, CLO CQI, cohort and gap reports for each program |

## 11. Verification and app bugs

`verify_simulation.py` passes all 19 checks. The app bugs this data exposed were
fixed in `core/views.py` (the app's 64 tests still pass):

1. **Student views crashed for students with more than ~1,000 question marks** (anyone past about the 4th semester): SQLite's *"Expression tree is too large"* from the `'obe_marks__question'` prefetch in `StudentCoursesView`, `StudentGAAttainmentView` and `StudentSummaryView`. They now use `_own_marks_with_question()` / `_own_marks_with_unit()`, the same workaround as `_marks_with_question()`.
2. **The admin's course-assignment list showed every course as active with no students**: it matched offering ids case-sensitively while the teacher dashboard and the admin's own `post()` build the term in different case. The list, `post()` and `delete()` now match without case.
3. **Course attainment showed another program's GAs**: `CourseAttainmentView` took the first catalog course with the code; it now uses the catalog course its offerings teach.
4. Policy note, not changed: `StudentSummaryView` computes CGPA over every attempt (failed attempts and in-progress FA26 courses included).

## 12. Realism summary (from `realism_report.txt`)

| Measure | Target | Result |
|---|---|---|
| Theory grades A / B+ / B / C+ / C / F | 8–14 / 12–18 / 18–24 / 18–24 / 14–20 / 6–12 | 10.4 / 15.6 / 20.4 / 21.9 / 19.0 / 11.9 |
| Hard courses F | 12–20 | 16.2 |
| Easy courses F | 0–4 | 2.2 |
| Labs F | 1–5 | 2.7 |
| Withdrawn / absent | 0.5–1% / 0.2–0.4% | 0.77% / 0.33% |
| Dropouts | 4–8% per intake | 0–3 per program intake, 30 total (6.3%) |
| Section averages | 63–75% | median 73.5–76.1%, p10 68–72, p90 ≈ 80–86 |
| CLO-offering pairs below 60% / below 50% | 8–12% / a handful | 6.9% / 3.3% |
| CLO pairs in 65–90% | mostly | 39.8% (50.1% above 90%) |
| GA attainment | varied, not perfect | program 72–98%: life-long learning 72–74, problem analysis and design 85–91, teamwork, communication, society and ethics 95–98 |
| Teachers | ~8 in SP23, 35–45 by FA26 | 8 → 43 |
| SP23 CGPA | top 3.6–3.95, median 2.7–3.1 | top 3.92, median 2.86 |
| Outstanding failed courses | — | 219 active students none, 71 one, 41 two; at most 9 (1 student) |
| Repeaters per section | 0–4, more in early hard courses | 2–21 sections per term from SP24 on have more than 4 |

Outside a band, listed as measured rather than forced: section-average p90 about
80–86%, and half of CLO-offerings with more than 90% of students attaining. GA
attainment uses the app's rule (best attempt; a student attains a GA in a course by
passing at least half its questions), so retakes erase failed attempts and GAs assessed
mostly by rubrics (teamwork, communication, ethics) sit in the high 90s; technical GAs
are lower. The at-risk report (2+ CLOs below 50% in a term) flags most students below
about 75%, and about 18% of students averaging 80%+.