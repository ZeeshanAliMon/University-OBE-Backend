"""Computing courses of semesters five to eight."""
from ._dsl import course

T1 = "A1:1 A2:2 A3:3,4 Q1:1 Q2:2 Q3:3 CP1:3,4 M1:1,2 F1:1,2,3,4"
T4_5 = "A1:1 A2:2,3 Q1:1 Q2:2 Q3:3 CP1:3,4 PR1:4,5 M1:1,2 F1:1,2,3,4,5"
T4_4 = "A1:1 A2:2,3 Q1:1 Q2:2 Q3:3 CP1:3,4 PR1:4 M1:1,2 F1:1,2,3,4"
T5 = "A1:1,2 A2:3,4 Q1:1 Q2:2 Q3:3 PBL1:3,4 M1:1,2 F1:1,2,3,4"

course('CMC371',
clos="""
3 | Analyze software process models and select an appropriate model for a given project context. [C4 – Analyze]
4 | Develop requirements specifications and UML analysis models such as use case, class and sequence diagrams. [C3 – Apply]
4 | Design a software architecture and test plan for a given system, applying quality and testing principles. [C6 – Create]
6 | Work effectively as a member of a software project team following an agile process. [A3 – Value]
7 | Communicate project artefacts through clear documentation and presentations. [A2 – Respond]
""",
weeks="""
1 | Software engineering: nature of software and professional practice
1 | Process models: waterfall, incremental and spiral
1 | Agile development: Scrum and Kanban
1 | Choosing a process for a project
2 | Requirements engineering: elicitation and analysis
2 | Functional and non-functional requirements and the SRS
2 | Use case modelling
2 | Class and sequence diagrams
3 | Architectural design and patterns
3 | Detailed design principles: cohesion, coupling and SOLID
3 | Software testing: levels and techniques
3 | Software quality and reviews
4 | Project planning, estimation and risk management
4 | Team working, roles and configuration management
5 | Technical documentation and user manuals
5 | Project presentations
""",
bp=T4_5,
bank="""
1S List the phases of the waterfall model and one deliverable of each.
1M Compare the waterfall and incremental models for a banking system with stable requirements.
1M Explain the spiral model and why it suits high-risk projects.
1M Explain the Scrum roles, events and artefacts.
1S State four values of the Agile Manifesto.
1M Recommend a process model for a startup building a mobile app with unclear requirements and justify it.
1M Compare Scrum and Kanban.
1S What is a sprint retrospective?
1M Explain why software engineering is needed for large systems, using a real failure as an example.
1L Analyse the given project scenario and recommend a process model, explaining how its risks will be handled.
1M Explain the difference between plan-driven and agile approaches with respect to change.
1S What is a product backlog?
1M Explain the role of the product owner and how it differs from a project manager.
1M Explain the essential attributes of good software.
1M Analyse why the given project failed using the concepts of process and change management.
2M Write five functional and three non-functional requirements for an online exam system.
2M Draw a use case diagram for a library management system.
2M Write a fully dressed use case for "Borrow Book".
2M Draw a class diagram for the given hotel booking scenario.
2M Draw a sequence diagram for the "Place Order" use case of an online store.
2S Explain the difference between include and extend relationships in use cases.
2M Write five user stories with acceptance criteria for a food delivery app.
2M Identify ambiguities in the given requirements and rewrite them precisely.
2L Prepare the requirements model (use cases, class diagram and one sequence diagram) for a clinic appointment system.
2S List four requirements elicitation techniques.
2M Explain how requirements are validated.
2M Draw an activity diagram for the student registration process.
3M Compare layered, client-server and MVC architectures.
3M Apply the SOLID principles to improve the given class design.
3M Explain cohesion and coupling with examples of good and bad design.
3M Derive black-box test cases for the given function using equivalence partitioning and boundary values.
3M Write a test plan outline for the given web application.
3S Explain the difference between verification and validation.
3M Explain the differences between unit, integration, system and acceptance testing.
3L Design the architecture of a ride-hailing system and justify your choice of style.
3M Explain how code reviews improve software quality.
3M Draw a component diagram for the given e-commerce system.
4M Explain how a Scrum team should handle a member who repeatedly misses sprint commitments.
4M Describe how your project team divided roles and how you coordinated your work.
4L Discuss how a distributed team can work effectively using agile practices and tools.
5M Explain what makes a user manual effective, with examples from your project.
5M Describe how you would present a project's design to a non-technical client.
5L Write the outline of the technical documentation for your semester project.
5M Write the release notes for version 1.1 of your team's application.
5M Explain how diagrams and examples make a design document easier to follow, with examples.
""",
proj="""
3 | Architecture and design models consistent with the requirements
3 | Test plan and test cases executed with recorded results
3 | Working increment demonstrated against the user stories
3 | Code quality and adherence to design principles
4 | Teamwork: sprint artefacts show every member's contribution
4 | Use of version control and task board throughout the project
4 | Retrospective notes showing how the team improved its process
4 | Peer evaluation of contribution within the team
""",
pres="""
4 | Team coordination: balanced participation and smooth handovers between members
4 | Handling questions as a team with clear, consistent answers
4 | Each member presents and explains the part of the system they built
5 | Clarity of the presentation of requirements, design and results
5 | Visual aids: readable diagrams and demonstration of the product
5 | Structure and time management of the presentation
""",
)

course('CMC362',
clos="""
3 | Analyze threats, vulnerabilities and attacks against computer systems in terms of confidentiality, integrity and availability. [C4 – Analyze]
3 | Apply cryptography, authentication and access control mechanisms to protect data and systems. [C3 – Apply]
8 | Explain security risk management, policies, cyber laws and privacy obligations of organisations in Pakistan. [C2 – Understand]
9 | Evaluate the ethical issues of security practice such as penetration testing, surveillance and vulnerability disclosure. [C5 – Evaluate]
""",
weeks="""
1 | Security concepts: CIA triad, threats and vulnerabilities
1 | Malware: viruses, worms, ransomware and trojans
1 | Network attacks: sniffing, spoofing and denial of service
1 | Web application attacks: injection and cross-site scripting
2 | Symmetric cryptography: DES and AES
2 | Public-key cryptography: RSA and Diffie-Hellman
2 | Hash functions, MACs and digital signatures
2 | Certificates, PKI and TLS
2 | Authentication and access control models
3 | Firewalls, intrusion detection and VPNs
3 | Risk assessment and security policies
3 | Cyber laws in Pakistan and international standards
3 | Privacy and data protection
4 | Ethics of hacking and penetration testing
4 | Responsible disclosure and security research ethics
4 | Case studies of major security incidents
""",
bp=T1,
bank="""
1S Define confidentiality, integrity and availability with an example of a breach of each.
1M Explain how a ransomware attack spreads and how organisations can defend against it.
1M Explain the SQL injection attack on the given login form and how to prevent it.
1M Distinguish between a virus, a worm and a trojan horse.
1M Explain how a distributed denial-of-service attack works and two mitigations.
1S What is a zero-day vulnerability?
1M Explain stored and reflected cross-site scripting with examples.
1M Explain ARP spoofing and how it enables a man-in-the-middle attack.
1S Define threat, vulnerability and risk.
1M Analyse the attack surface of a university student portal.
1L Analyse the given incident report and identify the attack vector, vulnerability exploited and impact on the CIA triad.
1M Explain phishing and spear phishing with examples.
1M Explain buffer overflow attacks and how they are mitigated.
1S What is social engineering?
1M Explain the difference between active and passive attacks.
1M Explain how password cracking works and why salting defeats rainbow tables.
2M Encrypt the message HELLO with a Caesar cipher (shift 3) and explain why it is insecure.
2M Explain how AES encrypts data and the role of the key size.
2M Compute RSA keys for p = 5, q = 11, e = 3 and encrypt the message m = 9.
2M Explain the Diffie-Hellman key exchange and its weakness to man-in-the-middle attacks.
2M Explain how a digital signature provides authentication and non-repudiation.
2S What is the difference between a hash and a MAC?
2M Explain how TLS establishes a secure session.
2M Compare discretionary, mandatory and role-based access control.
2M Explain multi-factor authentication and its benefits.
2M Explain how a certificate authority makes public-key cryptography trustworthy.
2L Design an access control scheme for a hospital information system using RBAC.
2S Why should passwords be stored as salted hashes?
2M Explain ECB and CBC modes of operation and why ECB is insecure.
2M Explain how Kerberos authenticates users.
2M Explain how a block cipher differs from a stream cipher.
3M Explain the steps of a security risk assessment for a small business.
3M Write the main sections of an acceptable-use policy for university IT resources.
3M Explain the main offences under PECA 2016.
3M Explain the principles of data protection and how they apply to a mobile app.
3S What is ISO/IEC 27001?
3M Compare a firewall and an intrusion detection system.
3L Prepare a risk register with five risks, their likelihood, impact and controls for an online store.
3M Explain the legal obligations of an organisation after a data breach.
3M Explain the difference between a security policy, a standard and a procedure with examples.
3M Explain how the State Bank of Pakistan's cyber security framework affects banks' IT departments.
3S Define residual risk and risk appetite.
3M Explain the purpose of security awareness training and what it should cover for university staff.
4M Discuss the ethical difference between penetration testing and unauthorised hacking.
4M Evaluate the ethics of a company monitoring its employees' emails.
4M Discuss responsible disclosure and evaluate whether a researcher should publish an unpatched vulnerability.
4L Evaluate the ethical issues in the given case of a government surveillance programme.
4M Evaluate whether it is ethical to pay a ransomware demand.
4M Evaluate the ethics of a security researcher accessing data while testing a bug-bounty target.
4M Discuss whether governments should require backdoors in encrypted messaging apps.
""",
proj="""
3 | Threat and risk analysis of the chosen system with likelihood and impact
3 | Security controls proposed and justified for each major risk
3 | Correct use of cryptography and authentication in the prototype
3 | Testing: evidence that the controls stop the targeted attacks
4 | Legal and policy compliance discussed for the system's context
4 | Ethical considerations of the assessment and data handling
4 | Privacy impact assessment of the personal data processed
4 | Responsible reporting of findings to the system owner
""",
)

course('CSC223',
clos="""
2 | Explain instruction set architectures, performance metrics and Amdahl's law. [C2 – Understand]
3 | Analyze the design of datapaths, control units and instruction pipelines, including hazards. [C4 – Analyze]
3 | Analyze memory hierarchy designs, including cache organisation and virtual memory, for performance. [C4 – Analyze]
4 | Evaluate parallel architectures such as multicore processors, SIMD units and GPUs for given workloads. [C5 – Evaluate]
""",
weeks="""
1 | Computer abstractions and technology trends
1 | Performance: CPI, clock rate and benchmarks
1 | Instruction set architecture: RISC-V and MIPS
1 | Instruction formats and addressing modes
2 | Arithmetic for computers: adders, multipliers and floating point
2 | Single-cycle datapath and control
2 | Multi-cycle design and microprogramming
2 | Pipelining and pipeline hazards
3 | Forwarding, stalls and branch prediction
3 | Memory hierarchy and locality
3 | Cache organisation and performance
3 | Virtual memory and TLBs
4 | Instruction-level parallelism and superscalar processors
4 | Multicore processors and cache coherence
4 | SIMD, vector processing and GPUs
4 | Warehouse-scale computers
""",
bp=T1,
bank="""
1S Define CPI and the CPU performance equation.
1M A program runs 10^9 instructions with CPI 2 on a 2 GHz processor. Find its execution time.
1M Use Amdahl's law to find the speedup when 80% of a program is made 4 times faster.
1M Explain the differences between RISC and CISC instruction sets.
1M Encode the RISC-V instruction add x5, x6, x7 in binary.
1S Explain why MIPS alone is a misleading performance measure.
1M Compare two processors with different clock rates and CPIs for the given instruction mix.
1M Explain the addressing modes of RISC-V with examples.
1S What is a benchmark?
1M Translate the given C statement into RISC-V assembly.
1L Compare the performance of two machines on the given benchmark mix and explain which is faster and why.
1M Explain the power wall and why it led to multicore processors.
1S State Amdahl's law.
1M Explain the stored-program concept.
1M Compute the average CPI for the given instruction mix and cycle counts.
1M Explain why instruction formats are kept regular in RISC designs.
2M Draw the single-cycle datapath for R-type and load instructions and explain the control signals.
2M Explain the five stages of a classic RISC pipeline.
2M Identify the data hazards in the given code sequence and show how forwarding resolves them.
2M Draw the pipeline diagram for the given code with and without forwarding.
2M Explain control hazards and compare static and dynamic branch prediction.
2S What is a structural hazard?
2M Compute the speedup of a five-stage pipeline over a single-cycle design for 1000 instructions.
2M Explain how a carry-lookahead adder is faster than a ripple-carry adder.
2M Represent -6.75 in IEEE 754 single precision.
2L Analyse the pipeline execution of the given loop, count the stalls and reorder the code to remove them.
2S What is a load-use hazard?
2M Explain the role of the ALU control unit.
2M Explain how a 2-bit branch predictor works.
2M Explain how delayed branches reduce the branch penalty.
2M Draw the datapath changes needed to support the jump instruction.
3M Compute the hit ratio and average memory access time for the given cache.
3M Map the given addresses to a direct-mapped cache with 8 blocks and show hits and misses.
3M Compare direct-mapped, set-associative and fully associative caches.
3M Explain write-through and write-back policies.
3M Translate the given virtual address using the page table and TLB.
3S Explain temporal and spatial locality.
3L Analyse the effect of block size and associativity on the miss rate for the given access pattern.
3M Explain the three Cs of cache misses.
3M Compute the number of tag, index and offset bits for the given cache configuration.
3M Compare the performance of a two-level cache with a single-level cache for the given miss rates.
3M Explain how a TLB miss is handled and its cost.
4M Explain the MESI cache coherence protocol.
4M Evaluate whether the given workload benefits more from more cores or wider SIMD units.
4M Explain why GPUs are suited to matrix multiplication.
4M Compare superscalar and VLIW processors.
4L Evaluate the architecture choices for a server that runs many independent web requests.
4M Explain false sharing and how to avoid it.
4M Evaluate the speedup limits of a multicore processor using Amdahl's law and the given parallel fraction.
""",
proj="""
3 | Simulator configuration and experiments on pipeline or cache behaviour
3 | Correct measurement and interpretation of hit rates or stalls
3 | Analysis linking results to architectural concepts
3 | Code or trace optimisation that improves the measured performance
4 | Evaluation of a parallel version of the workload on multiple cores
4 | Recommendation of an architecture for the workload with justification
4 | Report with graphs comparing the configurations tested
4 | Presentation and answers to questions
""",
)

course('CSC354',
clos="""
2 | Explain the phases of a compiler and implement lexical analysis using regular expressions and finite automata. [C3 – Apply]
3 | Analyze context-free grammars and construct top-down predictive parsers. [C4 – Analyze]
3 | Construct bottom-up LR parsers and resolve parsing conflicts. [C4 – Analyze]
4 | Design syntax-directed translation, intermediate code generation and simple code optimisations. [C6 – Create]
""",
weeks="""
1 | Structure of a compiler and its phases
1 | Lexical analysis: tokens, patterns and lexemes
1 | Regular expressions to NFA and DFA for scanners
1 | Scanner generators (Lex/Flex)
2 | Context-free grammars and derivations
2 | Eliminating left recursion and left factoring
2 | FIRST and FOLLOW sets
2 | LL(1) parsing tables and recursive descent
3 | Bottom-up parsing and handles
3 | LR(0) items and SLR parsing
3 | Canonical LR and LALR parsing; parser generators
4 | Syntax-directed definitions and translation schemes
4 | Type checking and symbol tables
4 | Intermediate code: three-address code and quadruples
4 | Basic blocks, flow graphs and local optimisation
4 | Code generation and register allocation
""",
bp=T1,
bank="""
1S List the phases of a compiler and the output of each.
1M Identify the tokens, lexemes and patterns in the statement if (count >= 10) total = total + 1;
1M Write regular expressions for identifiers, integer literals and floating-point literals.
1M Convert the regular expression (a|b)*abb to an NFA using Thompson's construction.
1M Convert the given NFA to a DFA using subset construction.
1S Explain the difference between a compiler and an interpreter.
1M Write a Lex specification that recognises keywords, identifiers and numbers.
1M Explain how a scanner handles the longest-match rule and keyword priority.
1S What is a symbol table?
1M Minimise the DFA for the given token pattern.
1L Design a scanner, as a transition diagram, for relational operators and identifiers in a C-like language.
1M Explain lexical error recovery with examples.
1S Why is lexical analysis separated from parsing?
1M Explain input buffering with sentinels in a scanner.
1M Explain the front end and back end of a compiler and why the split is useful.
1M Trace the given DFA scanner on the input x1 = 42 and list the tokens produced.
2M Eliminate left recursion from the grammar E -> E + T | T, T -> T * F | F, F -> (E) | id.
2M Compute FIRST and FOLLOW sets for the given grammar.
2M Construct the LL(1) parsing table for the given grammar.
2M Show the moves of the LL(1) parser on the input id + id * id.
2M Left-factor the given grammar for if-then-else statements.
2S Explain why a left-recursive grammar cannot be used by a top-down parser.
2M Write a recursive-descent parser for the given expression grammar.
2M Determine whether the given grammar is LL(1) and justify.
2M Show that the given grammar is ambiguous and write an unambiguous version.
2L Transform the given grammar to LL(1) form, build its parsing table and parse the given string.
2S What is a predictive parser?
2M Explain panic-mode error recovery in LL(1) parsing.
2M Draw the parse tree and leftmost derivation for the given string.
2M Compute FIRST and FOLLOW for the grammar S -> aBDh, B -> cC, C -> bC | e, D -> EF, E -> g | e, F -> f | e.
2M Explain how operator precedence and associativity are encoded in an expression grammar.
3M Construct the LR(0) items and the SLR parsing table for the given grammar.
3M Show the moves of an SLR parser on the input id * id + id.
3M Explain shift-reduce and reduce-reduce conflicts with examples.
3M Compare SLR, canonical LR and LALR parsers.
3M Identify the handles in the given right-sentential forms.
3S What is a viable prefix?
3L Construct the canonical LR(1) items for the given grammar and determine whether it is LALR(1).
3M Explain how a parser generator such as Yacc resolves conflicts using precedence.
3M Construct the LALR table by merging the given LR(1) states.
3M Show that the given grammar is SLR(1) but not LR(0).
3M Explain error recovery in an LR parser using error productions.
4M Write a syntax-directed definition that computes the value of arithmetic expressions.
4M Generate three-address code for a = b * -c + b * -c.
4M Translate the given while loop into three-address code with labels.
4M Partition the given three-address code into basic blocks and draw the flow graph.
4M Apply constant folding, common subexpression elimination and dead-code elimination to the given code.
4L Design a translation scheme that generates three-address code for if-else and while statements.
4M Write the quadruple and triple representations of the given expression.
4M Explain type checking of expressions with an example of type coercion.
""",
proj="""
3 | Parser built for the course mini-language with correct handling of the grammar
3 | Error handling with helpful syntax error messages
3 | Grammar transformed and documented, with conflicts resolved
3 | Test programs covering every language construct
4 | Semantic actions that build a symbol table and check types
4 | Intermediate code generation for expressions and control flow
4 | Optimisation pass with measurable effect on the generated code
4 | Demonstration and report on the compiler's design
""",
)

course('CSC332',
clos="""
2 | Explain advanced SQL features, query processing and query optimisation in relational systems. [C2 – Understand]
3 | Analyze transaction management, concurrency control and recovery in multi-user databases. [C4 – Analyze]
4 | Design distributed databases using fragmentation, replication and allocation strategies. [C6 – Create]
5 | Use NoSQL databases to model and query data for given application requirements. [C3 – Apply]
""",
weeks="""
1 | Advanced SQL: window functions and common table expressions
1 | Stored programs, triggers and embedded SQL
1 | Query processing: parsing, translation and evaluation
1 | Query optimisation: cost estimation and join ordering
2 | Transactions and schedules
2 | Lock-based and timestamp-based concurrency control
2 | Multiversion concurrency control and isolation levels
2 | Recovery: logging, ARIES and checkpoints
3 | Distributed database architecture
3 | Fragmentation and allocation
3 | Replication and distributed transactions
3 | Distributed query processing
4 | NoSQL: key-value and document databases
4 | Column-family and graph databases
4 | Data warehousing and OLAP basics
4 | Choosing a database for an application
""",
bp=T1,
bank="""
1M Write a SQL query using a window function to rank students by CGPA within each program.
1M Write a recursive CTE that lists all managers above a given employee.
1M Explain the steps of query processing from SQL to execution plan.
1M Estimate the cost of a nested-loop join and a hash join for the given relation sizes.
1S What is a query execution plan?
1M Write a query using ROLLUP to show sales totals by region and product.
1M Explain heuristic query optimisation with an example of pushing selections down.
1M Write a trigger that maintains a running total in a summary table.
1S What is the purpose of a materialised view?
1M Explain how indexes affect the choice of query plan.
1L Read the given execution plan, explain each step and suggest an index to improve it.
1M Compare correlated subqueries with joins in terms of performance.
1S What is selectivity of a predicate?
1M Explain how statistics are used by the query optimiser.
1M Rewrite the given correlated subquery as a join and explain which is faster.
1M Explain embedded SQL and how a program retrieves rows using a cursor.
2M Determine whether the given schedule is conflict serialisable.
2M Show how strict two-phase locking prevents cascading rollback.
2M Explain the four SQL isolation levels and the anomalies each permits.
2M Explain the recovery of the given log after a crash using undo and redo.
2M Explain how multiversion concurrency control lets readers avoid blocking writers.
2S What is a deadlock in a database and how is it detected?
2M Apply the timestamp-ordering protocol to the given schedule.
2M Explain the steps of the ARIES recovery algorithm.
2M Explain the phantom problem and how it is prevented.
2L Analyse the given concurrent transactions under read committed and serializable isolation and show the outcomes.
2S Explain the difference between a cascadeless and a recoverable schedule.
2M Explain the wait-die and wound-wait deadlock prevention schemes.
2M Explain how checkpoints reduce recovery time.
2M Explain how a lock manager uses intention locks for multi-granularity locking.
2M Explain snapshot isolation and the write-skew anomaly.
3M Design horizontal and vertical fragmentation for the given customer table across three branches.
3M Explain the two-phase commit protocol and its blocking problem.
3M Compare synchronous and asynchronous replication.
3M Design an allocation scheme for the given fragments to minimise network traffic.
3M Explain the CAP theorem with an example.
3S What is location transparency?
3L Design a distributed database for a bank with branches in three cities and justify the fragmentation and replication.
3M Explain how a semi-join reduces data transfer in distributed query processing.
3M Explain the consistency problems of multi-master replication and how they are resolved.
3M Explain distributed deadlock detection with a global wait-for graph.
3S What is fragmentation transparency?
4M Model the given blog application in a document database and write two queries.
4M Compare key-value, document, column-family and graph databases.
4M Model the given social network in a graph database and write a query for friends of friends.
4M Recommend a database type for an IoT sensor platform and justify it.
4L Design the data model of an e-commerce product catalogue in a document database and compare it with a relational design.
4M Explain the star schema and OLAP operations with an example.
4M Write aggregation pipeline queries for the given document collection.
""",
proj="""
3 | Distributed design: fragmentation and replication suited to the scenario
3 | Distributed transactions handled with commit protocols or compensation
3 | Performance measurement of queries across the distributed setup
3 | Fault tolerance demonstrated when one node is unavailable
4 | NoSQL data model designed for the application's access patterns
4 | Queries implemented in the chosen NoSQL database
4 | Comparison of the NoSQL design with a relational alternative
4 | Demonstration and report
""",
)

course('CMC381',
clos="""
2 | Explain intelligent agents, task environments and the formulation of problems for AI techniques. [C2 – Understand]
3 | Apply uninformed, informed and adversarial search algorithms to solve problems. [C3 – Apply]
3 | Apply constraint satisfaction, logical inference and probabilistic reasoning to given problems. [C3 – Apply]
4 | Design simple learning-based solutions and evaluate their performance on real data. [C6 – Create]
""",
weeks="""
1 | Introduction to AI and its history
1 | Intelligent agents and task environments
1 | Problem formulation and state spaces
2 | Uninformed search: BFS, DFS, UCS and iterative deepening
2 | Informed search: greedy best-first and A*
2 | Heuristic design and local search
2 | Adversarial search: minimax and alpha-beta
3 | Constraint satisfaction problems
3 | Propositional logic and inference
3 | First-order logic and resolution
3 | Uncertainty, probability and Bayes' rule
3 | Bayesian networks
4 | Learning from examples: decision trees
4 | Naive Bayes, k-NN and evaluation
4 | Neural networks overview
4 | Ethics and the future of AI
""",
bp=T5,
bank="""
1S Define an intelligent agent and give one example of a rational agent.
1M Describe the PEAS of an automated taxi driver.
1M Classify the task environments of chess, poker and a self-driving car along the standard dimensions.
1M Formulate the 8-puzzle as a search problem.
1M Compare simple reflex, model-based, goal-based and utility-based agents.
1S What is the Turing test?
1M Formulate the missionaries and cannibals problem with states, actions and goal test.
1M Explain why a reflex agent fails in a partially observable environment.
1S What is a state space?
1M Formulate the route-finding problem between Pakistani cities as a search problem.
1L Design the PEAS description and agent type for a crop-disease advisory system for farmers.
1M Explain the difference between rationality and omniscience.
1S Give two applications of AI in healthcare.
2M Trace BFS and DFS on the given graph from S to G and give the paths found.
2M Apply A* to the given graph with the given heuristic and show the open and closed lists.
2M Show that the Manhattan distance heuristic is admissible for the 8-puzzle.
2M Apply minimax to the given game tree and find the best move.
2M Apply alpha-beta pruning to the given tree and mark the pruned branches.
2S Explain why uniform-cost search is optimal.
2M Compare the time and space complexity of BFS and iterative deepening search.
2M Explain hill climbing and simulated annealing with their weaknesses.
2M Compare greedy best-first search and A* on the given example.
2L Design an admissible heuristic for a robot path-planning problem and trace A* on the given map.
2S What is the branching factor?
2M Explain why A* with a consistent heuristic never re-expands a node.
2M Apply genetic algorithm operators to the given population for one generation.
3M Formulate the given map-colouring problem as a CSP and solve it with backtracking.
3M Apply arc consistency (AC-3) to the given CSP.
3M Convert the given sentences to propositional logic and determine entailment with a truth table.
3M Use resolution to prove the given query from the knowledge base.
3M Translate the given English sentences into first-order logic.
3M Compute the posterior probability for the given diagnosis problem using Bayes' rule.
3M Compute the joint probability from the given Bayesian network.
3S Explain the minimum-remaining-values heuristic.
3L Build a Bayesian network for the given alarm scenario and compute the probability of a burglary given that both neighbours call.
3M Explain forward chaining and backward chaining.
4M Build a decision tree from the given dataset using information gain.
4M Train a naive Bayes classifier on the given data and classify a new example.
4M Compute precision, recall and accuracy from the given confusion matrix.
4L Design a learning-based spam filter, including features, model, training data and evaluation.
4M Explain overfitting and how to detect it with a validation set.
4M Discuss one ethical risk of deploying an AI system for loan approval.
""",
proj="""
3 | Problem formulated with states, constraints or features suited to the real task
3 | Search or reasoning technique implemented correctly
3 | Comparison of at least two techniques on the problem
4 | Learning component designed with suitable features and data
4 | Evaluation with appropriate metrics and validation
4 | Discussion of limitations and ethical implications
4 | Presentation of the solution and results
""",
)

course('CSC382',
clos="""
3 | Analyze user needs and evaluate interactive systems using usability principles and heuristics. [C4 – Analyze]
4 | Design interactive prototypes using a user-centred design process. [C6 – Create]
4 | Develop simple 2D and 3D graphics applications applying transformations, viewing and shading. [C3 – Apply]
6 | Work in a team to design, test and improve an interactive application with real users. [A3 – Value]
""",
weeks="""
1 | Introduction to HCI and the human in the loop
1 | Usability, user experience and design principles
1 | User research: interviews, observation and personas
1 | Heuristic evaluation and cognitive walkthrough
2 | User-centred design process
2 | Interaction design: tasks, scenarios and storyboards
2 | Prototyping: low and high fidelity
2 | Visual design, accessibility and design systems
3 | Graphics systems and the rendering pipeline
3 | Raster algorithms: lines, circles and polygon filling
3 | 2D transformations and homogeneous coordinates
3 | 3D transformations and viewing
3 | Projections and hidden-surface removal
3 | Lighting, shading and texture mapping
4 | Usability testing with users
4 | Iterating designs and presenting results
""",
bp=T4_4,
bank="""
1S Define usability and list its five components.
1M Apply Nielsen's heuristics to the given university portal screen and list three violations.
1M Create a persona for a first-year student using a course registration app.
1M Explain the gulfs of execution and evaluation with an example.
1M Compare interviews and observation as user research methods.
1S What is a cognitive walkthrough?
1M Explain Fitts's law and its implication for button design.
1M Evaluate the given mobile banking screen for consistency and error prevention.
1S What is affordance?
1M Explain the difference between usability and user experience.
1L Carry out a heuristic evaluation of the given e-commerce checkout flow and rank the problems by severity.
1M Explain Norman's seven stages of action.
1S What is mental model mismatch?
1M Explain how cultural factors affect interface design for users in Pakistan.
1M Identify the accessibility problems in the given web form.
2M Draw a low-fidelity wireframe for a food ordering app's home screen.
2M Write a task scenario and storyboard for booking a doctor's appointment.
2M Explain the stages of the user-centred design process.
2M Compare low-fidelity and high-fidelity prototypes and when to use each.
2M Apply WCAG guidelines to improve the accessibility of the given form.
2S What is a design system?
2M Design the navigation structure of a university mobile app.
2L Design and justify the interaction flow for a ticket-booking kiosk for first-time users.
2M Explain how colour and typography affect readability.
2M Design an error message for a failed payment that follows usability guidelines.
2S What is progressive disclosure?
2M Design a card-sorting study to organise the menu of a news website.
2M Redesign the given cluttered settings screen and explain the principles you applied.
3M Apply the DDA algorithm to draw a line from (2, 3) to (10, 8).
3M Apply Bresenham's line algorithm to draw a line from (1, 1) to (8, 5).
3M Apply the midpoint circle algorithm for a circle of radius 6.
3M Find the composite matrix to rotate a point 90 degrees about (2, 3) and apply it to (5, 3).
3M Scale a triangle by factor 2 about its centroid using homogeneous coordinates.
3M Explain parallel and perspective projections with diagrams.
3M Explain the z-buffer algorithm for hidden-surface removal.
3M Compare flat, Gouraud and Phong shading.
3L Derive the 3D transformation matrix that rotates an object 30 degrees about the y-axis and then translates it by (2, 0, 5).
3S What are homogeneous coordinates and why are they used?
4M Plan a usability test with five users for your team's prototype, including tasks and metrics.
4M Explain how your team prioritised the problems found in usability testing.
4L Discuss how a design team can resolve disagreements about a design using evidence from users.
4M Describe how you would present usability test results to developers.
""",
proj="""
3 | Interactive prototype that applies the graphics techniques taught
3 | Rendering correctness: transformations, viewing and shading behave as expected
3 | Interface design follows usability principles and accessibility guidelines
3 | Implementation quality and responsiveness of the application
4 | Teamwork: user research and testing tasks shared among members
4 | Usability testing with real users and recorded findings
4 | Iteration: design changes made in response to the test findings
4 | Team reflection on collaboration and individual roles
""",
pres="""
4 | Team presentation of the design process and test results
4 | Evidence from users clearly presented
4 | Every member contributes and answers questions
4 | Demonstration of the final prototype
4 | Organisation and timing of the presentation
""",
)

course('CSC442',
clos="""
2 | Explain parallel architectures, programming models and performance laws. [C2 – Understand]
3 | Analyze shared-memory parallel programs for correctness, load balance and speedup. [C4 – Analyze]
4 | Develop distributed-memory parallel programs using message passing. [C3 – Apply]
5 | Use distributed data-processing frameworks such as MapReduce and Spark to process large datasets. [C3 – Apply]
""",
weeks="""
1 | Motivation for parallel and distributed computing
1 | Flynn's taxonomy and parallel architectures
1 | Performance: speedup, efficiency, Amdahl's and Gustafson's laws
1 | Parallel algorithm design: decomposition and mapping
2 | Shared-memory programming with threads
2 | OpenMP: parallel regions, loops and reductions
2 | Synchronisation, races and false sharing
2 | Load balancing and scheduling
3 | Distributed-memory programming with MPI
3 | Collective communication
3 | Parallel algorithms: matrix multiplication and sorting
3 | GPU programming overview
4 | Distributed systems: time, consistency and fault tolerance
4 | MapReduce and Hadoop
4 | Apache Spark and RDDs
4 | Case study: processing a large dataset
""",
bp=T1,
bank="""
1S Define speedup and efficiency of a parallel program.
1M Use Amdahl's law to find the maximum speedup when 10% of a program is serial.
1M Compare Amdahl's and Gustafson's laws.
1M Explain Flynn's taxonomy with an example of each class.
1M Compare shared-memory and distributed-memory architectures.
1S What is a race condition?
1M Explain domain decomposition and functional decomposition with examples.
1M Compute the efficiency of a program that takes 100 s on 1 core and 16 s on 8 cores.
1S What is scalability?
1M Explain the PRAM model and its limitations.
1L Design a parallel algorithm for summing an array, draw its task graph and analyse its speedup.
1M Explain why communication overhead limits speedup.
1S What is the critical path of a task graph?
1M Explain strong scaling and weak scaling.
1M Explain the difference between concurrency and parallelism.
1M Explain the role of interconnection networks in parallel computers.
2M Parallelise the given loop with OpenMP and explain the scheduling clause you chose.
2M Identify the race condition in the given OpenMP code and fix it with a reduction.
2M Explain false sharing and how to avoid it.
2M Compare static, dynamic and guided scheduling in OpenMP.
2M Write a pthreads program that sums an array using four threads.
2S What does the OpenMP critical directive do?
2M Analyse the load imbalance in the given parallel loop and propose a fix.
2M Explain the use of barriers in shared-memory programs.
2M Parallelise matrix-vector multiplication with OpenMP and estimate its speedup.
2L Analyse the given parallel program's measured run times on 1 to 16 cores and explain the speedup curve.
2S What is a private variable in OpenMP?
2M Explain how atomic operations differ from locks.
2M Explain how a parallel prefix sum works and analyse its complexity.
2M Explain thread-safe data structures and the cost of fine-grained locking.
2M Parallelise the given histogram computation with OpenMP and avoid contention.
3M Write an MPI program in which process 0 sends an array to all others.
3M Explain MPI_Bcast, MPI_Scatter, MPI_Gather and MPI_Reduce.
3M Write an MPI program that computes pi using numerical integration.
3M Explain deadlock in MPI point-to-point communication and how to avoid it.
3M Design a parallel matrix multiplication using MPI.
3S What is a communicator in MPI?
3L Design and analyse an MPI-based parallel merge sort.
3M Explain the difference between blocking and non-blocking communication.
3M Write an MPI program that performs a ring pass of a token among all processes.
3M Explain the domain decomposition of a 2D heat-diffusion grid with ghost-cell exchange in MPI.
3S What does MPI_Barrier do?
4M Explain the MapReduce model with the word-count example.
4M Write Spark code to count the most frequent words in a large text file.
4M Explain how Spark RDDs achieve fault tolerance.
4M Compare Hadoop MapReduce and Spark.
4L Design a Spark job to compute daily averages from a large sensor dataset.
4M Explain how HDFS stores and replicates data.
4M Explain the shuffle phase and why it is expensive.
""",
proj="""
3 | Message-passing implementation correct on several process counts
3 | Communication pattern chosen to minimise overhead
3 | Speedup and efficiency measured and explained
3 | Comparison with a shared-memory version of the same problem
4 | Data-processing job built with MapReduce or Spark on a large dataset
4 | Job tuned with partitioning and caching choices
4 | Results validated against a serial computation
4 | Report and demonstration
""",
)

course('CSC434',
clos="""
2 | Explain cloud service and deployment models, virtualisation and containerisation. [C2 – Understand]
5 | Use a cloud platform to provision and manage compute, storage, networking and container services. [C3 – Apply]
4 | Design scalable, highly available and fault-tolerant cloud architectures for given requirements. [C6 – Create]
8 | Evaluate the security, privacy, cost and legal implications of cloud adoption for an organisation. [C5 – Evaluate]
""",
weeks="""
1 | Cloud computing concepts and characteristics
1 | Service models: IaaS, PaaS, SaaS and FaaS
1 | Deployment models: public, private, hybrid and community
1 | Virtualisation and hypervisors
2 | Containers and Docker
2 | Compute services and auto scaling
2 | Cloud storage: object, block and file
2 | Cloud networking: VPCs, subnets and load balancers
3 | Designing for scalability and elasticity
3 | High availability and disaster recovery
3 | Microservices and serverless architectures
3 | Container orchestration with Kubernetes
4 | Cloud security and shared responsibility
4 | Cost management and pricing models
4 | Legal issues: data residency and compliance
4 | Cloud adoption strategy for organisations
""",
bp=T1,
bank="""
1S Define the five essential characteristics of cloud computing.
1M Compare IaaS, PaaS and SaaS with an example of each.
1M Compare public, private and hybrid clouds for a bank.
1M Explain type-1 and type-2 hypervisors.
1M Compare virtual machines and containers.
1S What is serverless computing?
1M Explain how virtualisation enables multi-tenancy.
1M Explain the role of the hypervisor in isolating virtual machines.
1S What is elasticity?
1M Explain the benefits of cloud computing for a small Pakistani software house.
1L Explain how a company should choose between SaaS, PaaS and IaaS for its new HR system.
1M Explain the difference between scalability and elasticity.
1S What is a container image?
1M Explain paravirtualisation and full virtualisation.
1M Explain what a cloud region and an availability zone are.
1M Explain the economics of cloud computing using capital and operational expenditure.
2M Write the steps to launch a virtual machine and host a web page on it.
2M Write a Dockerfile for a Python web application and explain each instruction.
2M Configure an auto-scaling group policy for the given traffic pattern.
2M Compare object, block and file storage and give a use case for each.
2M Design a VPC with public and private subnets for a web application.
2S What does a load balancer do?
2M Explain how to store and serve static website files from object storage.
2M Use infrastructure-as-code to describe a VM and a storage bucket.
2M Explain how a managed database service differs from running a database on a VM.
2L Describe the steps to containerise and deploy the given application on a managed container service.
2S What is a security group?
2M Explain how identity and access management policies control access to cloud resources.
2M Explain how to set up cloud monitoring and alarms for a web server's CPU and error rate.
2M Write a docker-compose file for a web application with a database and explain the networking.
2S What is the difference between a snapshot and a backup in cloud storage?
3M Design a highly available architecture for an online exam system.
3M Explain the difference between RPO and RTO and design a backup strategy.
3M Compare monolithic and microservice architectures in the cloud.
3M Design a serverless image-resizing pipeline.
3M Explain how Kubernetes keeps the desired number of pods running.
3S What is horizontal scaling?
3L Design a scalable architecture for a national e-commerce sale day with ten times normal traffic.
3M Explain how a content delivery network improves performance.
3M Design a multi-region deployment for a global application and explain data synchronisation.
3M Explain the circuit breaker pattern and how it improves resilience of microservices.
3M Design a message-queue-based architecture to decouple order processing from the web tier.
4M Explain the shared responsibility model.
4M Evaluate the security risks of storing patient records in the public cloud.
4M Compare on-demand, reserved and spot pricing and recommend one for the given workload.
4M Evaluate data residency requirements for a Pakistani bank using a foreign cloud.
4L Evaluate whether a university should move its systems to the cloud, considering cost, security and legal issues.
4M Explain vendor lock-in and strategies to reduce it.
4M Estimate the monthly cost of the given architecture using the provider's pricing.
""",
proj="""
3 | Scalable architecture designed for the application's load profile
3 | High availability across zones with failover tested
3 | Infrastructure defined as code and reproducible
3 | Monitoring and auto scaling configured and demonstrated
4 | Security controls: least-privilege access and encrypted storage
4 | Cost estimate with optimisation choices
4 | Compliance and data residency considerations documented
4 | Demonstration and report
""",
)
