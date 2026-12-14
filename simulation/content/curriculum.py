"""
Catalog metadata, semester plans, prerequisites, assessment templates and the
teaching profiles used when hiring teachers.
"""

# code: (title, credit hours, type, template, difficulty)
#   difficulty: 'hard' | 'easy' | 'normal' | 'lab'
COURSE_META = {
    # ── Common first year ──
    'CMC111':  ('Programming Fundamentals', 3, 'core', 'T1', 'normal'),
    'CMC111L': ('Programming Fundamentals Lab', 1, 'core', 'L1', 'lab'),
    'GER111':  ('Application of Information & Communication Technologies', 2, 'core', 'T1', 'normal'),
    'GER111L': ('Application of ICT Lab', 1, 'core', 'L1', 'lab'),
    'GER121':  ('Functional English', 3, 'core', 'T3', 'easy'),
    'GER131':  ('Calculus and Analytic Geometry', 3, 'core', 'T2', 'hard'),
    'GER141':  ('Islamic Studies', 2, 'core', 'T3', 'easy'),
    'GER151':  ('Applied Physics', 2, 'core', 'T2', 'normal'),
    'GER151L': ('Applied Physics Lab', 1, 'core', 'L1', 'lab'),
    'CMC112':  ('Object Oriented Programming', 3, 'core', 'T1', 'normal'),
    'CMC112L': ('Object Oriented Programming Lab', 1, 'core', 'L1', 'lab'),
    'CMC121':  ('Digital Logic Design', 2, 'core', 'T2', 'hard'),
    'CMC121L': ('Digital Logic Design Lab', 1, 'core', 'L1', 'lab'),
    'GER122':  ('Expository Writing', 3, 'core', 'T3', 'normal'),
    'GER132':  ('Discrete Structures', 3, 'core', 'T2', 'hard'),
    'GER142':  ('Ideology and Constitution of Pakistan', 2, 'core', 'T3', 'easy'),
    'MTE111':  ('Multivariable Calculus', 3, 'core', 'T2', 'hard'),
    # ── BSCS ──
    'CMC251':  ('Data Structures', 3, 'core', 'T5', 'normal'),
    'CMC251L': ('Data Structures Lab', 1, 'core', 'L1', 'lab'),
    'CMC222':  ('Computer Organization & Assembly Language', 2, 'core', 'T1', 'normal'),
    'CMC222L': ('COAL Lab', 1, 'core', 'L1', 'lab'),
    'MTE212':  ('Probability & Statistics', 3, 'core', 'T2', 'hard'),
    'MTE213':  ('Linear Algebra', 3, 'core', 'T2', 'hard'),
    'CSC252':  ('Theory of Automata', 3, 'core', 'T2', 'hard'),
    'GER261':  ('Introduction to Management', 3, 'core', 'T3', 'normal'),
    'CMC241':  ('Operating Systems', 2, 'core', 'T1', 'normal'),
    'CMC241L': ('Operating Systems Lab', 1, 'core', 'L1', 'lab'),
    'CMC253':  ('Analysis of Algorithms', 3, 'core', 'T5', 'hard'),
    'CMC261':  ('Computer Networks', 2, 'core', 'T1', 'normal'),
    'CMC261L': ('Computer Networks Lab', 1, 'core', 'L1', 'lab'),
    'CMC331':  ('Database Systems', 3, 'core', 'T1', 'normal'),
    'CMC331L': ('Database Systems Lab', 1, 'core', 'L1', 'lab'),
    'MTE221':  ('Technical & Business Writing', 3, 'core', 'T3', 'normal'),
    'CMC371':  ('Software Engineering', 3, 'core', 'T4', 'normal'),
    'CMC362':  ('Information Security', 3, 'core', 'T1', 'normal'),
    'CSC223':  ('Computer Architecture', 3, 'core', 'T1', 'normal'),
    'CSC354':  ('Compiler Construction', 3, 'core', 'T1', 'hard'),
    'CSC332':  ('Advance Database Management Systems', 3, 'core', 'T1', 'normal'),
    'CMC381':  ('Artificial Intelligence', 2, 'core', 'T5', 'normal'),
    'CMC381L': ('Artificial Intelligence Lab', 1, 'core', 'L1', 'lab'),
    'CSC382':  ('HCI & Computer Graphics', 3, 'core', 'T4', 'normal'),
    'CSC311':  ('Introduction to Marketing', 3, 'core', 'T3', 'normal'),
    'CSC435':  ('Mobile Application Development', 3, 'elective', 'T1', 'normal'),
    'CSC321':  ('Embedded Systems', 3, 'elective', 'T1', 'normal'),
    'CSC479':  ('Machine Learning', 3, 'elective', 'T5', 'normal'),
    'CSC436':  ('Data Warehousing & Data Mining', 3, 'elective', 'T1', 'normal'),
    'CMC491':  ('Final Year Project - I', 3, 'core', 'F1', 'normal'),
    'CSC442':  ('Parallel & Distributed Computing', 3, 'core', 'T1', 'normal'),
    'GER462':  ('Technopreneurship', 3, 'core', 'T3', 'normal'),
    'GER443':  ('Civics and Community Engagement', 3, 'core', 'T3', 'easy'),
    'CSC467':  ('Internet of Things', 3, 'elective', 'T1', 'normal'),
    'CSC478':  ('Routing and Switching', 3, 'elective', 'T1', 'normal'),
    'CMC492':  ('Final Year Project - II', 3, 'core', 'F2', 'normal'),
    'GER463':  ('Professional Practices', 3, 'core', 'T3', 'easy'),
    'CSC434':  ('Cloud Computing', 3, 'core', 'T1', 'normal'),
    'CSC437':  ('Blockchain Technologies', 3, 'elective', 'T1', 'normal'),
    'CSC439':  ('Computer Vision', 3, 'elective', 'T1', 'normal'),
    # ── BSAI ──
    'AIC231':  ('Programming for Artificial Intelligence', 2, 'core', 'T1', 'normal'),
    'AIC231L': ('Programming for AI Lab', 1, 'core', 'L1', 'lab'),
    'AIC351':  ('Machine Learning', 2, 'core', 'T5', 'normal'),
    'AIC351L': ('Machine Learning Lab', 1, 'core', 'L1', 'lab'),
    'AIC352':  ('Knowledge Representation & Reasoning', 3, 'core', 'T1', 'normal'),
    'AIC355':  ('Data Visualization', 3, 'elective', 'T1', 'normal'),
    'AIC356':  ('Fuzzy Logic & Soft Computing', 3, 'elective', 'T1', 'normal'),
    'AIC361':  ('Artificial Neural Networks & Deep Learning', 2, 'core', 'T1', 'normal'),
    'AIC361L': ('ANN & Deep Learning Lab', 1, 'core', 'L1', 'lab'),
    'AIC362':  ('Computer Vision', 2, 'core', 'T1', 'normal'),
    'AIC362L': ('Computer Vision Lab', 1, 'core', 'L1', 'lab'),
    'AIC363':  ('Natural Language Processing', 3, 'core', 'T1', 'normal'),
    'AIC364':  ('Speech Processing', 3, 'elective', 'T1', 'normal'),
    'AIC365':  ('Introduction to Robotics', 3, 'elective', 'T1', 'normal'),
    'AIC471':  ('Reinforcement Learning', 3, 'core', 'T1', 'normal'),
    'AIC481':  ('Big Data Analytics', 3, 'core', 'T1', 'normal'),
    'AIC482':  ('Generative AI', 3, 'elective', 'T1', 'normal'),
    'AIC483':  ('Explainable AI', 3, 'elective', 'T1', 'normal'),
    # ── BSSE ──
    'SEN231':  ('Software Requirements Engineering', 3, 'core', 'T4', 'normal'),
    'SEN241':  ('Software Design & Architecture', 3, 'core', 'T4', 'normal'),
    'SEN242':  ('Software Construction & Development', 2, 'core', 'T1', 'normal'),
    'SEN242L': ('Software Construction Lab', 1, 'core', 'L1', 'lab'),
    'SEN351':  ('Software Quality Engineering', 3, 'core', 'T4', 'normal'),
    'SEN352':  ('Web Engineering', 2, 'core', 'T4', 'normal'),
    'SEN352L': ('Web Engineering Lab', 1, 'core', 'L1', 'lab'),
    'SEN355':  ('Mobile Application Development', 3, 'elective', 'T1', 'normal'),
    'SEN356':  ('Game Development', 3, 'elective', 'T1', 'normal'),
    'SEN361':  ('Software Project Management', 3, 'core', 'T4', 'normal'),
    'SEN362':  ('Human Computer Interaction', 3, 'core', 'T4', 'normal'),
    'SEN363':  ('Software Testing', 2, 'core', 'T4', 'normal'),
    'SEN363L': ('Software Testing Lab', 1, 'core', 'L1', 'lab'),
    'SEN471':  ('Software Re-engineering', 3, 'core', 'T4', 'normal'),
    'SEN472':  ('Cloud Native Application Development', 3, 'elective', 'T1', 'normal'),
    'SEN473':  ('Agile Software Development', 3, 'elective', 'T4', 'normal'),
    'SEN481':  ('Formal Methods in Software Engineering', 3, 'core', 'T4', 'hard'),
    'SEN482':  ('DevOps & Continuous Delivery', 3, 'elective', 'T1', 'normal'),
    'SEN483':  ('Software Metrics & Measurement', 3, 'elective', 'T4', 'normal'),
}

# Prerequisites. A course shares one outline across programs, so its
# prerequisites are the same in every program that teaches it.
PREREQS = {
    'CMC112': ['CMC111'], 'CMC112L': ['CMC111L'], 'GER122': ['GER121'], 'MTE111': ['GER131'],
    'CMC251': ['CMC112'], 'CMC251L': ['CMC112L'], 'CMC222': ['CMC121'], 'CSC252': ['GER132'],
    'CMC241': ['CMC251'], 'CMC253': ['CMC251'], 'CMC331': ['CMC251'], 'MTE221': ['GER122'],
    'CMC362': ['CMC261'], 'CSC223': ['CMC222'], 'CSC354': ['CSC252'], 'CSC332': ['CMC331'],
    'CMC381': ['CMC251'], 'CSC442': ['CMC241'], 'CMC492': ['CMC491'],
    'AIC231': ['CMC112'], 'AIC351': ['MTE212', 'CMC381'], 'AIC352': ['CMC381'],
    'AIC361': ['AIC351'], 'AIC362': ['AIC351'], 'AIC363': ['AIC351'], 'AIC471': ['AIC351'],
    'CMC371': ['CMC112'], 'SEN241': ['CMC371'], 'SEN242': ['CMC251'], 'SEN351': ['CMC371'],
    'SEN363': ['SEN351'],
}

FIRST_YEAR = [
    ['CMC111', 'CMC111L', 'GER111', 'GER111L', 'GER121', 'GER131', 'GER141', 'GER151', 'GER151L'],
    ['CMC112', 'CMC112L', 'CMC121', 'CMC121L', 'GER122', 'GER132', 'GER142', 'MTE111'],
]

# Semester plans. A tuple is an elective slot: (slot name, option, option).
PLANS = {
    'BSCS': FIRST_YEAR + [
        ['CMC251', 'CMC251L', 'CMC222', 'CMC222L', 'MTE212', 'MTE213', 'CSC252', 'GER261'],
        ['CMC241', 'CMC241L', 'CMC253', 'CMC261', 'CMC261L', 'CMC331', 'CMC331L', 'MTE221'],
        ['CMC371', 'CMC362', 'CSC223', 'CSC354', 'CSC332'],
        ['CMC381', 'CMC381L', 'CSC382', 'CSC311', ('Elective I', 'CSC435', 'CSC321'),
         ('Elective II', 'CSC479', 'CSC436')],
        ['CMC491', 'CSC442', 'GER462', 'GER443', ('Elective III', 'CSC467', 'CSC478')],
        ['CMC492', 'GER463', 'CSC434', ('Elective IV', 'CSC437', 'CSC439')],
    ],
    'BSAI': FIRST_YEAR + [
        ['CMC251', 'CMC251L', 'CMC222', 'CMC222L', 'MTE212', 'MTE213', 'AIC231', 'AIC231L'],
        ['CMC241', 'CMC241L', 'CMC331', 'CMC331L', 'CMC381', 'CMC381L', 'CMC253', 'MTE221'],
        ['AIC351', 'AIC351L', 'CMC261', 'CMC261L', 'CMC371', 'AIC352', ('Elective I', 'AIC355', 'AIC356')],
        ['AIC361', 'AIC361L', 'AIC362', 'AIC362L', 'AIC363', 'CMC362', ('Elective II', 'AIC364', 'AIC365')],
        ['CMC491', 'AIC471', 'GER462', 'GER443', 'GER261'],
        ['CMC492', 'GER463', 'AIC481', ('Elective III', 'AIC482', 'AIC483')],
    ],
    'BSSE': FIRST_YEAR + [
        ['CMC251', 'CMC251L', 'CMC371', 'SEN231', 'MTE212', 'MTE213', 'GER261'],
        ['CMC241', 'CMC241L', 'CMC331', 'CMC331L', 'SEN241', 'SEN242', 'SEN242L', 'MTE221'],
        ['CMC261', 'CMC261L', 'CMC253', 'SEN351', 'SEN352', 'SEN352L', ('Elective I', 'SEN355', 'SEN356')],
        ['SEN361', 'SEN362', 'SEN363', 'SEN363L', 'CMC362', 'CMC381', 'CMC381L'],
        ['CMC491', 'SEN471', 'GER462', 'GER443', ('Elective II', 'SEN472', 'SEN473')],
        ['CMC492', 'GER463', 'SEN481', ('Elective III', 'SEN482', 'SEN483')],
    ],
}

# For elective slots: how strongly the stronger students lean to the FIRST option.
# Positive: strong students slightly prefer option one (e.g. Machine Learning).
ELECTIVE_ABILITY_BIAS = {
    ('BSCS', 'Elective I'): 0.0, ('BSCS', 'Elective II'): 0.6, ('BSCS', 'Elective III'): -0.2,
    ('BSCS', 'Elective IV'): -0.3,
    ('BSAI', 'Elective I'): -0.2, ('BSAI', 'Elective II'): 0.2, ('BSAI', 'Elective III'): 0.1,
    ('BSSE', 'Elective I'): 0.1, ('BSSE', 'Elective II'): 0.3, ('BSSE', 'Elective III'): 0.2,
}

# Assessment templates: (unit key, category percentage, units, total marks per unit).
TEMPLATES = {
    'T1': [('A', 10, 3, 10), ('Q', 10, 3, 10), ('CP', 10, 1, 20), ('M', 25, 1, 30), ('F', 45, 1, 50)],
    'T2': [('A', 10, 3, 10), ('Q', 15, 4, 10), ('M', 25, 1, 30), ('F', 50, 1, 50)],
    'T3': [('A', 10, 2, 10), ('Q', 10, 3, 10), ('PR', 10, 1, 10), ('CPt', 5, 1, 5), ('M', 25, 1, 30), ('F', 40, 1, 50)],
    'T4': [('A', 10, 2, 10), ('Q', 10, 3, 10), ('CP', 15, 1, 25), ('PR', 5, 1, 10), ('M', 20, 1, 30), ('F', 40, 1, 50)],
    'T5': [('A', 10, 2, 10), ('Q', 10, 3, 10), ('PBL', 10, 1, 20), ('M', 25, 1, 30), ('F', 45, 1, 50)],
    'L1': [('LP', 20, 6, 10), ('LR', 10, 4, 10), ('OEL', 10, 1, 20), ('P', 15, 1, 25), ('V', 5, 1, 10),
           ('M', 15, 1, 25), ('F', 25, 1, 40)],
    'F1': [('PR', 20, 1, 20), ('OA', 20, 1, 20), ('M', 20, 1, 30), ('F', 40, 1, 50)],
    'F2': [('CP', 30, 2, 25), ('PR', 10, 1, 10), ('M', 20, 1, 30), ('F', 40, 1, 50)],
}

# Frontend category lists (InstructorDashboard.tsx THEORY_CATEGORY_NAMES / LAB_CATEGORY_NAMES).
THEORY_CATEGORY_NAMES = [
    'Assignments', 'Quizzes', 'Class Participation', 'Class Project', 'Presentation',
    'Problem Based Learning', 'Other Activities', 'Mid Term', 'Final',
]
LAB_CATEGORY_NAMES = [
    'Mid Term', 'Final', 'Lab Reports', 'Lab Performance', 'Viva', 'Assignments', 'Quizzes',
    'Open Ended Lab', 'Other Activities', 'Project',
]

# How many questions a unit gets in one offering: (min, max).
QUESTION_COUNTS = {
    'A': (2, 3), 'Q': (2, 3), 'M': (4, 5), 'F': (6, 8), 'CP': (3, 4), 'P': (3, 4), 'OEL': (3, 4),
    'PBL': (3, 4), 'PR': (2, 3), 'CPt': (1, 1), 'LP': (2, 3), 'LR': (1, 2), 'V': (2, 2),
    'OA': (4, 6),
}
FYP_COUNTS = {'PR': (4, 6), 'OA': (4, 6), 'M': (4, 6), 'F': (4, 6), 'CP': (3, 4)}
FYP2_COUNTS = {'PR': (2, 3)}

# ── Teaching areas and the specialisation profiles new hires are given ──
AREA_OF = {}
for _c in ['GER131', 'GER132', 'GER151', 'MTE111', 'MTE212', 'MTE213']:
    AREA_OF[_c] = 'MATH'
for _c in ['GER121', 'GER122', 'MTE221']:
    AREA_OF[_c] = 'ENG'
for _c in ['GER141', 'GER142', 'GER443']:
    AREA_OF[_c] = 'ISL'
for _c in ['GER261', 'CSC311', 'GER462', 'GER463']:
    AREA_OF[_c] = 'MGT'
for _c in COURSE_META:
    if _c.endswith('L'):
        AREA_OF[_c] = 'LAB'
    AREA_OF.setdefault(_c, 'CS')

PROFILES = {
    'MATH': [
        ['GER131', 'MTE111', 'MTE213', 'GER151'],
        ['GER132', 'MTE212', 'MTE213', 'GER131'],
        ['GER151', 'GER131', 'MTE111', 'MTE212'],
    ],
    'ENG': [['GER121', 'GER122', 'MTE221']],
    'ISL': [['GER141', 'GER142', 'GER443']],
    'MGT': [['GER261', 'CSC311', 'GER462', 'GER463']],
    'LAB': [
        ['CMC111L', 'CMC112L', 'CMC251L', 'GER111L', 'AIC231L'],
        ['GER151L', 'CMC121L', 'CMC222L', 'CMC241L', 'CMC261L'],
        ['CMC331L', 'SEN242L', 'SEN352L', 'SEN363L', 'CMC112L'],
        ['CMC381L', 'AIC351L', 'AIC361L', 'AIC362L', 'AIC231L'],
        ['GER111L', 'CMC111L', 'GER151L', 'CMC121L'],
    ],
    'CS': [
        ['CMC111', 'CMC112', 'GER111', 'CMC251', 'AIC231'],
        ['CMC111', 'GER111', 'CMC112', 'CSC435', 'SEN355'],
        ['CMC251', 'CMC253', 'CSC252', 'CSC354', 'CMC491', 'CMC492'],
        ['CMC121', 'CMC222', 'CSC223', 'CSC321', 'CMC241'],
        ['CMC241', 'CSC442', 'CSC434', 'SEN472', 'SEN482'],
        ['CMC261', 'CMC362', 'CSC467', 'CSC478', 'CSC437'],
        ['CMC331', 'CSC332', 'CSC436', 'AIC355', 'AIC481'],
        ['CMC381', 'AIC352', 'AIC356', 'AIC471', 'AIC231', 'CMC491', 'CMC492'],
        ['AIC351', 'CSC479', 'AIC361', 'AIC482', 'AIC483'],
        ['AIC362', 'CSC439', 'AIC363', 'AIC364', 'AIC365'],
        ['CMC371', 'SEN231', 'SEN241', 'SEN361', 'SEN481', 'CMC491', 'CMC492'],
        ['SEN242', 'SEN352', 'SEN355', 'SEN356', 'SEN472', 'SEN482'],
        ['SEN351', 'SEN363', 'SEN471', 'SEN473', 'SEN483', 'CMC371'],
        ['CSC382', 'SEN362', 'SEN356', 'SEN352', 'CMC371'],
    ],
}

# Designations and their section load per term.
LOADS = {
    'Professor': (2, 3),
    'Associate Professor': (3, 4),
    'Assistant Professor': (3, 4),
    'Lecturer': (4, 5),
    'Lab Engineer': (4, 6),
}
