"""Department, programs, graduate attributes and program objectives."""

DEPARTMENT = {
    'dept_id': 'computing',
    'name': 'Computing and Technology',
    'direct_weight': 80,
    'vision': (
        'To be a department where computing is learned by building, questioned with care and '
        'applied to problems that matter to Pakistan and beyond. We aim to be known for graduates '
        'who combine sound fundamentals with the judgement to use technology well.'
    ),
    'mission': (
        'We teach computing through rigorous fundamentals, project work and close mentoring, so that '
        'every student learns to analyse a problem, build a working solution and explain it honestly. '
        'We engage with industry and the community to keep our programs relevant, and we support '
        'faculty and students in research that improves practice.'
    ),
}

PROGRAMS = [
    {
        'code': 'BSCS',
        'name': 'BS Computer Science',
        'vision': (
            'To produce computer scientists who understand computing from its mathematical foundations '
            'to its large-scale systems, and who can extend the discipline through research and practice.'
        ),
        'mission': (
            'The BS Computer Science program builds strong grounding in algorithms, systems, theory and '
            'software development. Students learn to reason about correctness and efficiency, to design '
            'secure and reliable systems, and to carry their curiosity into research, graduate study and '
            'industry.'
        ),
    },
    {
        'code': 'BSAI',
        'name': 'BS Artificial Intelligence',
        'vision': (
            'To prepare AI professionals who build intelligent systems that are accurate, efficient and '
            'trustworthy, and who weigh the human consequences of the systems they deploy.'
        ),
        'mission': (
            'The BS Artificial Intelligence program combines computing fundamentals with mathematics, '
            'statistics and machine learning. Students work with real data, train and evaluate models, '
            'and learn to deploy them responsibly, with attention to fairness, privacy and transparency.'
        ),
    },
    {
        'code': 'BSSE',
        'name': 'BS Software Engineering',
        'vision': (
            'To develop software engineers who deliver dependable software at scale through disciplined '
            'process, sound architecture and effective teamwork.'
        ),
        'mission': (
            'The BS Software Engineering program teaches the full software life cycle, from requirements '
            'and design to construction, testing, deployment and maintenance. Students practise working '
            'in teams with real stakeholders, measure the quality of what they build and learn to manage '
            'software projects with professional integrity.'
        ),
    },
]

# The ten NCEAC (Seoul Accord) computing graduate attributes.
GRADUATE_ATTRIBUTES = [
    ('Academic Education',
     'Completion of an accredited program of study designed to prepare graduates as computing professionals.'),
    ('Knowledge for Solving Computing Problems',
     'Apply knowledge of computing fundamentals, a computing specialization, and mathematics, science and '
     'domain knowledge to the abstraction and conceptualization of computing models from defined problems '
     'and requirements.'),
    ('Problem Analysis',
     'Identify, formulate, research literature and solve complex computing problems, reaching substantiated '
     'conclusions using fundamental principles of mathematics, computing sciences and relevant domain '
     'disciplines.'),
    ('Design/Development of Solutions',
     'Design and evaluate solutions for complex computing problems, and design and evaluate systems, '
     'components or processes that meet specified needs with appropriate consideration for public health '
     'and safety, and for cultural, societal and environmental considerations.'),
    ('Modern Tool Usage',
     'Create, select, adapt and apply appropriate techniques, resources and modern computing tools to '
     'complex computing activities, with an understanding of the limitations.'),
    ('Individual and Team Work',
     'Function effectively as an individual and as a member or leader in diverse teams and in '
     'multi-disciplinary settings.'),
    ('Communication',
     'Communicate effectively with the computing community and with society at large about complex '
     'computing activities: write effective reports and design documentation, make effective '
     'presentations, and give and understand clear instructions.'),
    ('Computing Professionalism and Society',
     'Understand and assess societal, health, safety, legal and cultural issues within local and global '
     'contexts, and the consequent responsibilities relevant to professional computing practice.'),
    ('Ethics',
     'Understand and commit to professional ethics, responsibilities and norms of professional computing '
     'practice.'),
    ('Life-long Learning',
     'Recognize the need for, and have the ability to engage in, independent learning for continual '
     'development as a computing professional.'),
]

# Program objectives (PEO style) and the GAs each one maps to.
PROGRAM_OBJECTIVES = {
    'BSCS': [
        ('PO1', 'Graduates of the program will apply strong foundations in mathematics, algorithms and the '
                'theory of computation to model, analyse and solve complex computing problems.', [1, 2, 3]),
        ('PO2', 'Graduates of the program will design, implement and evaluate efficient, secure and reliable '
                'software and computing systems using contemporary tools and platforms.', [3, 4, 5]),
        ('PO3', 'Graduates of the program will contribute to computing research or advanced practice, and '
                'will pursue graduate study, certification and independent learning to stay current in a '
                'fast-moving discipline.', [10, 3, 1]),
        ('PO4', 'Graduates of the program will communicate clearly with technical and non-technical '
                'audiences and work effectively as members and leaders of multidisciplinary teams.', [6, 7]),
        ('PO5', 'Graduates of the program will practise computing ethically, weighing the legal, social and '
                'cultural consequences of their work in Pakistan and abroad.', [8, 9]),
    ],
    'BSAI': [
        ('PO1', 'Graduates of the program will build intelligent systems by applying mathematics, statistics '
                'and machine learning to real data and real-world problems.', [2, 3, 5]),
        ('PO2', 'Graduates of the program will design, train, evaluate and deploy AI models and data '
                'pipelines that meet stated accuracy, reliability and resource requirements.', [4, 5, 3]),
        ('PO3', 'Graduates of the program will practise responsible AI, assessing fairness, privacy, '
                'transparency and societal impact, and following the ethics of the profession.', [8, 9]),
        ('PO4', 'Graduates of the program will work in and lead multidisciplinary teams and explain AI '
                'solutions and their limitations to technical and non-technical stakeholders.', [6, 7]),
        ('PO5', 'Graduates of the program will keep pace with a rapidly evolving field through research, '
                'higher studies and continual self-directed learning.', [10, 1]),
    ],
    'BSSE': [
        ('PO1', 'Graduates of the program will engineer large software systems across the full life cycle, '
                'from requirements and architecture to construction, testing and maintenance.', [4, 3, 2]),
        ('PO2', 'Graduates of the program will apply disciplined processes, quality assurance, measurement '
                'and modern tools to deliver software on time, within budget and to agreed quality.', [5, 4]),
        ('PO3', 'Graduates of the program will manage software projects and collaborate in distributed, '
                'multidisciplinary teams, communicating effectively with clients and stakeholders.', [6, 7]),
        ('PO4', 'Graduates of the program will act with professional integrity and respect the legal, social '
                'and ethical responsibilities of software engineers.', [8, 9]),
        ('PO5', 'Graduates of the program will grow professionally through certification, graduate study and '
                'continued learning in software engineering.', [10, 1]),
    ],
}
