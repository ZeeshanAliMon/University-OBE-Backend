"""BSSE courses of semesters six to eight."""
from ._dsl import course

T1 = "A1:1 A2:2 A3:3,4 Q1:1 Q2:2 Q3:3 CP1:3,4 M1:1,2 F1:1,2,3,4"
T4_4 = "A1:1 A2:2,3 Q1:1 Q2:2 Q3:3 CP1:3,4 PR1:4 M1:1,2 F1:1,2,3,4"

course('SEN362',
clos="""
3 | Analyze users, tasks and contexts using user research methods and usability principles. [C4 – Analyze]
4 | Design interaction flows and prototypes using a user-centred, accessible design process. [C6 – Create]
3 | Evaluate interactive systems using usability testing, heuristic evaluation and analytics. [C5 – Evaluate]
7 | Communicate design rationale and evaluation findings to stakeholders. [A2 – Respond]
""",
weeks="""
1 | Foundations of HCI: humans, computers and interaction
1 | Human perception, memory and cognition
1 | User research: interviews, surveys and contextual inquiry
1 | Personas, scenarios and task analysis
2 | Design principles and interaction styles
2 | Information architecture and navigation
2 | Prototyping from sketches to high fidelity
2 | Accessible and inclusive design
3 | Heuristic evaluation and cognitive walkthrough
3 | Usability testing: planning and running sessions
3 | Analysing usability data and severity rating
3 | Quantitative evaluation: SUS, task success and time on task
3 | A/B testing and analytics
4 | Design critique and presenting design rationale
4 | Writing usability reports
4 | Project presentations
""",
bp=T4_4,
bank="""
1S Define usability according to ISO 9241-11.
1M Explain short-term memory limits and their implications for interface design.
1M Plan a contextual inquiry for designing a pharmacy point-of-sale system.
1M Create a persona and a scenario for an elderly user of a banking app.
1M Perform a hierarchical task analysis of withdrawing cash from an ATM.
1S What is a persona?
1M Write a survey with five questions to understand students' use of the learning portal.
1M Explain Hick's law and Fitts's law with design examples.
1M Analyse the given interview notes and produce an affinity diagram.
1M Explain the difference between user needs and user wants.
1L Analyse the users and tasks of a hospital's patient registration desk and list the design requirements.
1S What is contextual inquiry?
1M Explain the effect of cultural and language factors on users in Pakistan.
1M Explain recognition versus recall in interface design.
1M Explain how to recruit representative participants for user research.
2M Design the navigation and information architecture of an online learning portal.
2M Sketch three alternative designs for a mobile ticket-booking screen and compare them.
2M Apply WCAG principles to redesign the given registration form.
2M Design error prevention and recovery for a funds-transfer flow.
2M Explain direct manipulation and its advantages.
2S What is information architecture?
2M Design a high-fidelity prototype for a parking app's main flow and justify the layout.
2M Explain consistency and standards with examples.
2M Design a dashboard for a farmer's crop-monitoring app with limited literacy in mind.
2M Design the onboarding screens of a mobile wallet for first-time smartphone users.
2M Explain how to design for touch targets and one-handed use on phones.
2L Design the complete interaction flow for booking a doctor's appointment, including error states.
2S What is a wireframe?
3M Perform a heuristic evaluation of the given app screen and rate severities.
3M Plan a usability test with tasks, metrics and participants for the given website.
3M Compute and interpret the SUS score from the given responses.
3M Compare think-aloud testing with remote unmoderated testing.
3M Design an A/B test for two versions of a sign-up page.
3S What is task success rate?
3L Evaluate the given usability test results and recommend prioritised design changes.
3M Explain how analytics can reveal usability problems.
3M Carry out a cognitive walkthrough of the given checkout flow.
3M Explain the severity rating scale for usability problems.
4M Explain how to present design rationale to developers.
4M Write the executive summary of a usability report.
4L Explain how you would present usability findings to a manager who disagrees with them.
4M Explain how to run a design critique session.
4M Explain how to turn usability findings into actionable recommendations.
""",
proj="""
3 | Usability evaluation conducted with real users
3 | Findings analysed with severity ratings and metrics
3 | Design iterated based on evaluation results
3 | Accessibility checked against WCAG
4 | Design rationale documented for key decisions
4 | Usability report written for stakeholders
4 | Clear visuals and video clips supporting findings
4 | Recommendations prioritised and justified
""",
pres="""
4 | Design rationale explained clearly
4 | Evaluation findings presented with evidence
4 | Answers to stakeholder questions
4 | Visual quality of prototypes shown
4 | Organisation and timing
""",
)

course('SEN363',
clos="""
3 | Apply testing fundamentals and black-box test design techniques to derive test cases. [C3 – Apply]
3 | Analyze code using white-box techniques, control-flow graphs and coverage criteria. [C4 – Analyze]
4 | Design automated tests at unit, integration, system and performance levels. [C6 – Create]
6 | Work in a team to plan, execute and report the testing of a software product. [A3 – Value]
""",
weeks="""
1 | Testing fundamentals and the cost of defects
1 | Test levels and test types
1 | Equivalence partitioning and boundary value analysis
1 | Decision tables and cause-effect graphs
1 | State transition and use case testing
2 | Control-flow graphs and cyclomatic complexity
2 | Statement, branch and condition coverage
2 | Data-flow testing and mutation testing
3 | Unit testing frameworks and test doubles
3 | Integration testing strategies
3 | System and acceptance testing
3 | Test automation for UI and APIs
3 | Performance and security testing
4 | Test planning and management
4 | Defect reporting and test metrics
4 | Team test project reports
""",
bp=T4_4,
bank="""
1S Explain the difference between an error, a fault and a failure.
1M Derive equivalence classes and test cases for an input that accepts ages from 18 to 60.
1M Apply boundary value analysis to the given discount rule.
1M Build a decision table for the given insurance premium rule and derive test cases.
1M Derive test cases from the given state transition diagram of a door lock.
1S What is a test oracle?
1M Derive test cases from the given use case "Transfer Funds".
1M Explain the seven principles of testing.
1M Compare black-box and white-box testing.
1M Write test cases with expected results for the given login requirements.
1L Design a complete black-box test suite for the given tax calculator specification.
1S What is exhaustive testing?
1M Explain pairwise testing and its benefits.
1M Explain the difference between smoke testing and regression testing.
1M Explain error guessing and exploratory testing.
2M Draw the control-flow graph of the given method.
2M Compute the cyclomatic complexity of the given method and derive basis paths.
2M Derive test cases that achieve branch coverage for the given code.
2M Explain MC/DC coverage with an example.
2M Explain def-use pairs in data-flow testing.
2S What is statement coverage?
2M Explain mutation testing and the mutation score.
2M Compare statement, branch and path coverage.
2M Identify the infeasible paths in the given code.
2L Analyse the given function, draw its CFG, compute coverage of the given tests and add tests to reach full branch coverage.
2S What is a mutant?
2M Explain condition coverage with an example.
3M Write unit tests with a mocking framework for the given service.
3M Compare top-down and bottom-up integration testing.
3M Design an automated UI test for the checkout flow using the page object pattern.
3M Design API tests for the given REST endpoints.
3M Design a load test for a web application with 500 users.
3S What is a test stub?
3L Design a test automation strategy for a mobile banking app across all test levels.
3M Explain the test pyramid.
3M Explain how security testing differs from functional testing.
3M Explain user acceptance testing and who performs it.
4M Explain how a test team should divide test areas.
4M Describe how your team reviewed each other's test cases.
4L Explain how a test team should communicate a release-blocking defect to developers and managers.
4M Explain how to write a defect report that developers can act on.
""",
proj="""
3 | Test design techniques applied systematically
3 | Coverage measured and gaps addressed
3 | Automated tests at more than one level
3 | Defects reported with clear reproduction steps
4 | Team test plan with assigned responsibilities
4 | Peer review of test cases and defect reports
4 | Balanced contribution to execution and reporting
4 | Team retrospective on the testing process
""",
pres="""
4 | Team presentation of the test summary report
4 | Every member presents their test area
4 | Defect statistics explained clearly
4 | Answers to questions on test strategy
4 | Organisation and timing
""",
)

course('SEN471',
clos="""
3 | Analyze legacy systems using program comprehension, reverse engineering and software visualisation. [C4 – Analyze]
4 | Apply refactoring and restructuring techniques to improve the internal quality of existing code. [C3 – Apply]
4 | Design migration strategies for legacy systems, such as moving to services or the cloud. [C6 – Create]
7 | Communicate a re-engineering plan and its risks to stakeholders. [A2 – Respond]
""",
weeks="""
1 | Software evolution and Lehman's laws
1 | Legacy systems and their problems
1 | Program comprehension
1 | Reverse engineering: recovering design and architecture
2 | Software visualisation and dependency analysis
2 | Code smells and refactoring catalogue
2 | Restructuring and modularisation
2 | Database re-engineering
3 | Re-engineering process models
3 | Wrapping and service enablement
3 | Migration to microservices
3 | Migration to the cloud
3 | Testing during re-engineering
4 | Cost and risk of re-engineering
4 | Communicating re-engineering plans
4 | Project presentations
""",
bp=T4_4,
bank="""
1S State three of Lehman's laws of software evolution.
1M Explain the characteristics of a legacy system.
1M Explain top-down and bottom-up program comprehension strategies.
1M Recover a class diagram from the given source code.
1M Explain the difference between reverse engineering and re-engineering.
1S What is a legacy system?
1M Analyse the given dependency graph and identify highly coupled modules.
1M Explain how software visualisation helps understand large systems.
1M Explain how to recover architecture from code.
1M Explain the horseshoe model of re-engineering.
1L Analyse the given legacy payroll system description and identify its main maintenance problems.
1S What is program comprehension?
1M Explain the use of call graphs in reverse engineering.
1M Explain how version history helps understand a system.
1M Explain design recovery.
2M Apply extract method and rename to the given code.
2M Identify the feature envy smell in the given code and refactor it.
2M Apply move method and extract class to the given God Class.
2M Explain how to refactor safely with tests.
2M Restructure the given spaghetti code into structured modules.
2S What is a code smell?
2M Explain database re-engineering from a flat file to a relational schema.
2M Explain the strangler fig pattern.
2M Replace the given conditional with polymorphism.
2L Apply a sequence of refactorings to the given legacy class and show the result.
2S What is behaviour preservation?
2M Explain how to break dependencies to make legacy code testable.
2M Introduce a seam into the given legacy method so that it can be tested.
3M Design a strategy for migrating a monolith to microservices.
3M Explain wrapping a legacy system with a service interface.
3M Compare rehosting, replatforming and refactoring for cloud migration.
3M Design a data migration plan from a legacy database.
3M Explain characterisation tests for legacy code.
3S What is lift-and-shift?
3L Design a re-engineering plan for a university's 15-year-old student information system.
3M Explain the risks of a big-bang migration.
3M Explain how to keep a legacy system running during migration.
3M Explain how feature toggles support incremental migration.
4M Explain how to present the costs and benefits of re-engineering to management.
4M Write the risk section of a re-engineering proposal.
4L Explain how you would convince stakeholders to fund re-engineering instead of new features.
4M Explain how to communicate migration progress to users.
""",
proj="""
3 | Refactorings applied with tests showing behaviour preserved
3 | Restructured modules with reduced coupling
3 | Migration design for part of the legacy system
3 | Metrics showing quality before and after
4 | Re-engineering plan documented for stakeholders
4 | Risk analysis with mitigation actions
4 | Clear diagrams of current and target architecture
4 | Recommendations justified with evidence
""",
pres="""
4 | Plan and risks presented clearly
4 | Evidence of improvement shown
4 | Answers to stakeholder questions
4 | Visual clarity of diagrams
4 | Organisation and timing
""",
)

course('SEN472',
clos="""
2 | Explain cloud-native principles, including the twelve-factor app, microservices and immutable infrastructure. [C2 – Understand]
5 | Use containers, Kubernetes and cloud services to build and deploy applications. [C3 – Apply]
4 | Design resilient, scalable microservice applications with service communication and data management patterns. [C6 – Create]
3 | Evaluate cloud-native applications using observability, cost and performance data. [C5 – Evaluate]
""",
weeks="""
1 | What is cloud native
1 | The twelve-factor app
1 | Microservices: benefits and costs
1 | Immutable infrastructure and declarative configuration
2 | Containers and Docker images
2 | Kubernetes: pods, deployments and services
2 | Configuration, secrets and storage in Kubernetes
2 | Managed cloud services and serverless
3 | Service communication: REST, gRPC and messaging
3 | Data management in microservices
3 | Resilience patterns
3 | Service mesh and API gateways
3 | Security in cloud-native applications
4 | Observability: logs, metrics and traces
4 | Cost and performance optimisation
4 | Project demonstrations
""",
bp=T1,
bank="""
1S Define a cloud-native application.
1M Explain five factors of the twelve-factor app.
1M Compare monoliths and microservices for a startup.
1M Explain immutable infrastructure and its benefits.
1M Explain declarative versus imperative configuration.
1S What is a microservice?
1M Explain the costs of microservices.
1M Explain how to identify service boundaries using domain-driven design.
1S What is a bounded context?
1M Explain stateless services and why they scale easily.
1L Explain whether a university's admission system should be built as microservices.
1S What is configuration drift?
1M Explain cattle versus pets in infrastructure.
1M Explain why logs should be treated as event streams.
1M Explain backing services in the twelve-factor model.
1M Explain the difference between scale-up and scale-out.
2M Write a multi-stage Dockerfile for a Java service.
2M Write a Kubernetes deployment and service manifest for a web API.
2M Explain how Kubernetes performs a rolling update.
2M Configure a ConfigMap and a Secret for a service.
2M Explain persistent volumes in Kubernetes.
2S What is a pod?
2M Explain horizontal pod autoscaling.
2M Explain liveness and readiness probes.
2M Deploy a function as a serverless service and explain cold starts.
2L Describe the steps to containerise and deploy a three-service application on Kubernetes.
2S What is a namespace in Kubernetes?
2M Explain Helm charts.
2M Explain how ingress routes traffic to services.
2M Explain how container image tags should be managed.
2M Explain resource requests and limits in Kubernetes.
3M Compare synchronous and asynchronous service communication.
3M Explain the database-per-service pattern.
3M Explain the saga pattern for distributed transactions.
3M Explain the circuit breaker and retry patterns.
3M Explain the role of an API gateway.
3S What is a service mesh?
3L Design a cloud-native order-processing system with services, events and resilience patterns.
3M Explain event sourcing and CQRS.
3M Explain how to secure service-to-service communication.
3M Explain idempotency and why consumers of events need it.
4M Explain the three pillars of observability.
4M Interpret the given distributed trace and find the slow service.
4M Evaluate the cost of the given deployment and suggest savings.
4L Evaluate the given service's metrics and logs during an outage and identify the cause.
4M Define SLIs and SLOs for an online store.
4M Evaluate whether to use managed services or self-hosted components.
""",
proj="""
3 | Services designed with clear boundaries and data ownership
3 | Resilience patterns implemented and tested
3 | Asynchronous messaging used where appropriate
3 | Security of service communication and secrets
4 | Containerised deployment on Kubernetes with manifests in version control
4 | Observability: logs, metrics and traces collected
4 | Load test with cost and performance analysis
4 | Demonstration and report
""",
)

course('SEN473',
clos="""
3 | Analyze agile values, principles and frameworks such as Scrum, XP and Kanban. [C4 – Analyze]
4 | Apply agile practices such as user stories, estimation, sprint planning and continuous integration. [C3 – Apply]
3 | Evaluate agile teams and projects using metrics and scaling frameworks. [C5 – Evaluate]
6 | Work effectively as a member of a self-organising agile team. [A3 – Value]
""",
weeks="""
1 | The agile manifesto and principles
1 | Scrum: roles, events and artefacts
1 | Extreme Programming practices
1 | Kanban and lean principles
2 | User stories and product backlogs
2 | Estimation with story points and planning poker
2 | Sprint planning and release planning
2 | Technical practices: TDD, pairing and CI
3 | Agile metrics: velocity, burndown and cycle time
3 | Retrospectives and continuous improvement
3 | Scaling agile: SAFe, LeSS and Scrum of Scrums
3 | Agile in regulated and distributed settings
3 | Agile contracts and stakeholder management
4 | Self-organising teams and servant leadership
4 | Running sprints in the team project
4 | Sprint reviews and presentations
""",
bp=T4_4,
bank="""
1S State the four values of the agile manifesto.
1M Explain three of the twelve agile principles with examples.
1M Explain the roles, events and artefacts of Scrum.
1M Compare Scrum and Kanban.
1M Explain the XP practices of pair programming and collective ownership.
1S What is a sprint?
1M Explain the lean principle of eliminating waste with examples from software.
1M Analyse whether Scrum suits a project with fixed regulatory deadlines.
1M Explain work-in-progress limits in Kanban.
1M Compare agile and waterfall for a government project.
1L Analyse the given team's situation and recommend Scrum, Kanban or a hybrid.
1S What is a definition of done?
1M Explain the role of the Scrum Master.
1M Explain the inspect-and-adapt principle.
1M Explain how agile handles changing requirements.
2M Write five user stories with acceptance criteria for a library app.
2M Split the given epic into smaller user stories.
2M Explain the INVEST criteria for user stories.
2M Estimate the given backlog items using planning poker and explain the result.
2M Plan a two-week sprint given the team's velocity and backlog.
2S What is a story point?
2M Explain continuous integration and its role in agile teams.
2M Explain how TDD supports agile development.
2M Prepare a release plan for three sprints.
2L Build a product backlog for a campus food-ordering app and plan its first sprint.
2S What is backlog refinement?
2M Explain the purpose of a sprint review.
3M Interpret the given burndown chart and identify problems.
3M Compute the team's average velocity and forecast the remaining sprints.
3M Explain cycle time and lead time in Kanban.
3M Compare SAFe and LeSS for scaling agile.
3M Evaluate the given retrospective actions for usefulness.
3S What is a cumulative flow diagram?
3L Evaluate the given agile team's metrics over five sprints and recommend improvements.
3M Explain how agile works with distributed teams.
3M Explain the risks of using velocity to compare teams.
3M Explain how a Scrum of Scrums coordinates several teams.
3S What is a release burnup chart?
4M Explain how a self-organising team decides who does what.
4M Describe how your team handled a blocked story during a sprint.
4L Explain how an agile team should deal with a member who does not participate in stand-ups.
4M Explain servant leadership.
""",
proj="""
3 | Product backlog with well-formed user stories
3 | Sprint plans and burndown charts for each sprint
3 | Working increments demonstrated at each review
3 | Metrics tracked and used to improve
4 | Self-organisation: tasks chosen and shared by the team
4 | Daily stand-up and retrospective records
4 | Pair programming or reviews among members
4 | Peer evaluation of collaboration
""",
pres="""
4 | Sprint review presented by the whole team
4 | Each member demonstrates their stories
4 | Answers to product owner questions
4 | Retrospective insights shared
4 | Organisation and timing
""",
)

course('SEN481',
clos="""
2 | Apply discrete mathematics and logic to express software properties precisely. [C3 – Apply]
4 | Develop formal specifications of software systems using a notation such as Z or Alloy. [C6 – Create]
3 | Analyze specifications and designs using model checking and proof to verify properties. [C4 – Analyze]
6 | Work in a team to specify and verify a case-study system. [A3 – Value]
""",
weeks="""
1 | Why formal methods: failures and successes
1 | Propositional and predicate logic for specification
1 | Sets, relations and functions
1 | Sequences and specification of data
2 | The Z notation: schemas and state
2 | Operations, preconditions and the schema calculus
2 | Alloy: signatures, facts and predicates
2 | Analysing models with the Alloy Analyzer
3 | Hoare logic and program correctness
3 | Loop invariants and weakest preconditions
3 | Model checking and temporal logic
3 | Model checking with a tool
3 | Refinement from specification to design
4 | Formal methods in industry
4 | Team specification project
4 | Project presentations
""",
bp=T4_4,
bank="""
1S Translate "every user has exactly one password" into predicate logic.
1M Express the given library rules as predicates over sets and relations.
1M Determine whether the given relation is a function, an injection or a bijection.
1M Write the domain, range and inverse of the given relation.
1M Express "no two students share a registration number" formally.
1S What is a total function?
1M Compute the relational composition of the given relations.
1M Express a queue's behaviour using sequences.
1M Prove the given set identity.
1M Explain why natural language specifications are ambiguous, with an example.
1L Express the given access-control policy formally using sets, relations and predicates.
1S What is a partial function?
1M Explain the difference between a specification and an implementation.
1M Express the uniqueness of keys in a database table formally.
1M Explain the closure of a relation.
2M Write a Z state schema for a library with books and borrowers.
2M Write a Z operation schema for borrowing a book with its precondition.
2M Write an Alloy model of a file system with directories.
2M Write Alloy facts that prevent cycles in the directory structure.
2M Explain the schema calculus operations of conjunction and disjunction.
2S What is a schema in Z?
2M Write a Z specification for a bank account with deposit and withdraw.
2M Write Alloy predicates for adding and removing a user.
2M Explain the delta and xi conventions in Z.
2L Develop a formal specification of a course-registration system in Z or Alloy.
2S What is a signature in Alloy?
2M Specify an error-handling operation in Z for withdrawing more than the balance.
3M Prove the correctness of the given program fragment using Hoare logic.
3M Find a loop invariant for the given summation loop and prove correctness.
3M Compute the weakest precondition of the given assignment sequence.
3M Write a temporal logic property stating that every request is eventually granted.
3M Explain how the Alloy Analyzer finds counterexamples.
3S What is a loop invariant?
3L Analyse the given traffic-light model with a model checker and explain any property violation.
3M Explain state-space explosion in model checking.
3M Explain refinement and its proof obligations.
3M Use the Alloy Analyzer's output to find the flaw in the given model.
4M Explain how your team divided the specification work.
4M Describe how your team resolved a disagreement about a specification.
4L Explain how a team should review a formal specification together.
4M Explain how to present a formal specification to non-specialists.
""",
proj="""
3 | Verification of key properties with a model checker or proofs
3 | Counterexamples found and the specification corrected
3 | Refinement or traceability from specification to design
3 | Properties chosen that matter for the system's safety or correctness
4 | Team division of the specification into consistent parts
4 | Joint review sessions recorded
4 | Balanced contribution of members
4 | Team reflection on using formal methods
""",
pres="""
4 | Team presentation of the specification and results
4 | Each member explains part of the model
4 | Answers to questions on verification
4 | Clarity for non-specialists
4 | Organisation and timing
""",
)

course('SEN482',
clos="""
2 | Explain DevOps culture, the deployment pipeline and continuous delivery principles. [C2 – Understand]
5 | Use CI/CD servers, infrastructure-as-code and configuration management tools to automate delivery. [C3 – Apply]
4 | Design deployment pipelines and release strategies such as blue-green and canary releases. [C6 – Create]
3 | Evaluate system reliability using monitoring, incident data and delivery performance metrics. [C5 – Evaluate]
""",
weeks="""
1 | DevOps culture and the three ways
1 | Continuous integration, delivery and deployment
1 | The deployment pipeline
1 | Version control strategies for DevOps
2 | CI servers and pipeline-as-code
2 | Infrastructure as code with Terraform
2 | Configuration management with Ansible
2 | Containers in the pipeline
3 | Release strategies: blue-green, canary and feature flags
3 | Database changes in continuous delivery
3 | Security in the pipeline (DevSecOps)
3 | Deployment to Kubernetes
3 | GitOps
4 | Monitoring and alerting
4 | Incident management and post-mortems
4 | DORA metrics and site reliability engineering
""",
bp=T1,
bank="""
1S Define DevOps.
1M Explain the three ways of DevOps.
1M Compare continuous integration, continuous delivery and continuous deployment.
1M Explain the stages of a deployment pipeline.
1M Compare trunk-based development and Git Flow.
1S What is a build artefact?
1M Explain why the same artefact should be promoted through all environments.
1M Explain the cultural barriers to adopting DevOps.
1S What is a pipeline stage?
1M Explain the "you build it, you run it" principle.
1L Explain how a bank's release process could move from quarterly releases to continuous delivery.
1S What is a commit stage?
1M Explain shift-left testing.
1M Explain the role of automation in reducing lead time.
1M Explain the concept of a deployment pipeline as a feedback loop.
1M Explain value-stream mapping.
2M Write a pipeline-as-code definition that builds, tests and packages an application.
2M Write a Terraform configuration for a virtual machine and a storage bucket.
2M Write an Ansible playbook that installs and starts a web server.
2M Explain how to store and use secrets in a CI pipeline.
2M Build and push a container image in a pipeline.
2S What is idempotency in configuration management?
2M Explain Terraform state and why it must be shared safely.
2M Explain how to run tests in parallel to speed up the pipeline.
2M Explain caching of dependencies in CI.
2L Build a pipeline that tests, scans, packages and deploys a web application to a staging environment.
2S What is a runner or agent in CI?
2M Explain immutable servers and their benefits.
2M Explain how to manage environment-specific configuration.
2M Explain how to roll back a failed deployment automatically.
2M Explain how pipeline templates reduce duplication.
3M Design a blue-green deployment for a web application.
3M Design a canary release with automated rollback.
3M Explain feature flags and their risks.
3M Explain how to deploy database schema changes without downtime.
3M Explain the steps of DevSecOps scanning in a pipeline.
3S What is GitOps?
3L Design the complete delivery pipeline and release strategy for a high-traffic e-commerce site.
3M Explain progressive delivery.
3M Explain how to deploy to Kubernetes using GitOps.
3M Explain dark launches.
4M Explain the four DORA metrics.
4M Evaluate the given team's DORA metrics and suggest improvements.
4M Explain SLIs, SLOs and error budgets.
4L Evaluate the given incident timeline and write a blameless post-mortem.
4M Explain alert fatigue and how to avoid it.
4M Evaluate the given monitoring dashboard for missing signals.
""",
proj="""
3 | Deployment pipeline with automated build, test and deployment
3 | Release strategy such as blue-green or canary implemented
3 | Infrastructure defined as code and reproducible
3 | Security scanning integrated into the pipeline
4 | Monitoring and alerting configured with meaningful signals
4 | Delivery metrics measured over the project
4 | Incident drill with a blameless post-mortem
4 | Demonstration and report
""",
)

course('SEN483',
clos="""
3 | Analyze measurement goals and the validity of measures using measurement theory and the GQM approach. [C4 – Analyze]
4 | Apply size, complexity and design metrics to evaluate software artefacts. [C3 – Apply]
3 | Analyze process, product and quality data using statistical techniques to support decisions. [C4 – Analyze]
7 | Present the results of a measurement programme clearly to technical and managerial audiences. [A2 – Respond]
""",
weeks="""
1 | Why measure software
1 | Measurement theory: scales and validity
1 | Goal-Question-Metric approach
1 | Designing a measurement programme
2 | Size metrics: LOC and function points
2 | Complexity metrics: cyclomatic and Halstead
2 | Object-oriented design metrics: CK suite
2 | Coupling and cohesion metrics
3 | Process metrics and productivity
3 | Quality metrics: defect density and reliability
3 | Statistical analysis of software data
3 | Estimation models built from data
3 | Benchmarking and dashboards
4 | Presenting metrics to decision makers
4 | Pitfalls and misuse of metrics
4 | Project presentations
""",
bp=T4_4,
bank="""
1S Explain the difference between a measure, a metric and an indicator.
1M Classify the given measures by scale type: nominal, ordinal, interval or ratio.
1M Apply GQM to define metrics for the goal "reduce defects in releases".
1M Explain internal and external attributes of software.
1M Explain construct validity of a software measure.
1S What is a measurement scale?
1M Design a measurement programme for a small software company.
1M Explain why averaging ordinal measures is misleading.
1M Explain direct and indirect measurement.
1M Explain the role of a measurement plan.
1L Apply GQM to the goal of improving code review effectiveness and define questions and metrics.
1S What is GQM?
1M Explain representational measurement theory.
1M Explain the costs of collecting metrics.
1M Explain how to choose metrics that teams will not game.
2M Count the LOC of the given code using two different counting rules.
2M Compute function points for the given system.
2M Compute the cyclomatic complexity of the given function.
2M Compute Halstead's volume and difficulty for the given code.
2M Compute the CK metrics for the given class diagram.
2S What is the depth of inheritance tree?
2M Compute LCOM for the given class.
2M Compute coupling between objects for the given design.
2M Explain how complexity metrics relate to defect proneness.
2L Apply size and design metrics to the given module and identify the classes most at risk.
2S What is fan-in?
2M Compare function points and story points.
2M Compute the maintainability index of the given module and interpret it.
3M Compute productivity and defect density for the given projects.
3M Compute the correlation between size and defects in the given data and interpret it.
3M Build a simple linear model to estimate effort from size.
3M Draw a box plot of defect density across modules and identify outliers.
3M Explain how to build a metrics dashboard.
3S What is a lagging indicator?
3L Analyse the given data from twelve projects and recommend where to focus quality effort.
3M Explain benchmarking against industry data.
3M Explain the risks of comparing productivity across teams.
3M Explain statistical significance in software data analysis.
4M Explain how to present metrics to senior management.
4M Design a one-page dashboard for a release-readiness meeting.
4L Explain how you would present a measurement programme's results that show a team's performance has fallen.
4M Explain how to avoid misinterpretation of charts in a metrics report.
""",
proj="""
3 | Data collected and analysed with appropriate statistics
3 | Findings linked to decisions about process or quality
3 | Comparison across releases or modules
3 | Limitations and threats to validity discussed
4 | Measurement report written for managers
4 | Dashboard designed for the audience
4 | Charts accurate and easy to read
4 | Recommendations clearly stated
""",
pres="""
4 | Measurement results presented clearly
4 | Visuals suited to the audience
4 | Answers to questions about the data
4 | Recommendations justified
4 | Organisation and timing
""",
)
