"""Final Year Project I and II (common to all three programs)."""
from ._dsl import course

course('CMC491',
clos="""
3 | Identify a real-world computing problem, review the related literature and systems, and formulate the project's objectives and scope. [C4 – Analyze]
10 | Investigate and learn new technologies independently and justify their selection for the project. [A3 – Value]
4 | Specify requirements and design the system architecture, data model and user interfaces. [C6 – Create]
6 | Plan and coordinate project work as a team, sharing tasks and meeting agreed milestones. [A4 – Organize]
7 | Communicate the project through a proposal, a requirements specification, a design document and presentations. [A2 – Respond]
""",
weeks="""
1 | Forming teams, choosing a supervisor and exploring project ideas
1 | Problem identification and stakeholder needs
1 | Literature review and analysis of existing systems
2 | Technology investigation and proof-of-concept spikes
2 | Selecting tools, frameworks and data sources
3 | Requirements elicitation with users
3 | Writing the software requirements specification
3 | Use case, domain and behaviour models
3 | System architecture and technology stack
3 | Data model and interface design
4 | Project planning: work breakdown and Gantt chart
4 | Version control, task boards and team meetings
4 | Prototype of core features
5 | Writing the design document
5 | Preparing the final evaluation presentation
5 | FYP-I final evaluation and demonstration
""",
bp="PR1:1,2,5 OA1:1,3,4 M1:1,2,3 F1:1,2,3,4,5",
fyp={
'PR': """
1 | Problem statement: a clear, real and significant problem with identified users
1 | Related work: existing systems reviewed and their gaps identified
1 | Objectives: specific, measurable and achievable within two semesters
1 | Significance: expected benefit to the identified users or community
2 | Proposed technologies justified with evidence of initial self-study
2 | Feasibility of the technical approach and of acquiring the needed skills
2 | Learning plan for the tools and techniques the team does not yet know
2 | Awareness of alternative technologies and their trade-offs
5 | Oral presentation: clarity, structure and time management
5 | Response to the panel's questions on the proposal
5 | Quality of the written proposal and slides
5 | Use of visuals and examples to explain the proposed system
5 | Coherence of the team's presentation with clear handovers
""",
'OA': """
1 | Literature review covers recent, relevant sources with correct citations
1 | Comparison of existing systems with their strengths and limitations
1 | Project scope derived clearly from the gaps found in the review
1 | Critical analysis rather than summary of the sources reviewed
3 | Functional requirements complete, testable and prioritised
3 | Non-functional requirements stated in measurable terms
3 | Use case and domain models consistent with the requirements
3 | Requirements validated with users or the supervisor and changes recorded
4 | Project plan with work breakdown, team roles and a Gantt chart
4 | Meeting minutes and task log showing regular team coordination
4 | Risk list with owners and mitigation actions
4 | Communication plan with the supervisor and stakeholders
4 | Version control repository set up with branches and access for all members
""",
'M': """
1 | Problem understanding and scope refined since the proposal defence
1 | Findings of the literature review reflected in the chosen approach
1 | Clarity of the objectives and success criteria for the project
2 | Progress in learning the chosen tools shown through working spikes
2 | Justification of the technology stack against alternatives
2 | Self-directed learning resources identified and used by the team
3 | Requirements specification complete and validated with users
3 | Initial architecture and key design decisions
3 | Early prototype or mock-ups of the main screens
""",
'F': """
1 | Final problem statement and objectives addressed by the design
1 | Design choices traced back to the literature and user needs
2 | Evidence that newly learned technologies are applied correctly in the prototype
2 | Critical reflection on technology choices and lessons learned
3 | System architecture and detailed design of data, interfaces and components
3 | Working prototype of the core features
3 | Design validated against the requirements specification
4 | Team coordination: every member's contribution evident in commits and logs
4 | Milestones met according to the project plan
4 | Individual viva: each member explains their own part of the work
5 | Design document: structure, diagrams and quality of writing
5 | Final presentation and demonstration delivery
5 | Answers to the examiners' questions
""",
},
)

course('CMC492',
clos="""
4 | Implement the designed system using sound engineering practices and appropriate technologies. [C3 – Apply]
5 | Test and evaluate the system with modern tools and techniques and interpret the results. [C5 – Evaluate]
9 | Apply professional ethics, licensing, privacy and responsible practice throughout the project. [A3 – Value]
6 | Function effectively as a team, managing tasks and integrating work to deliver the project. [A4 – Organize]
7 | Communicate the project through a thesis, a final presentation and a live demonstration. [A2 – Respond]
""",
weeks="""
1 | Revisiting the design and planning the implementation sprints
1 | Implementation sprint 1: core modules
1 | Implementation sprint 2: data and integration
1 | Implementation sprint 3: user interface
1 | Implementation sprint 4: remaining features
1 | Code reviews and refactoring
2 | Test planning and unit testing
2 | Integration and system testing with tools
2 | Performance and usability evaluation
2 | Analysing and reporting evaluation results
3 | Licensing, privacy and ethical review of the project
3 | Deployment and user documentation
4 | Final integration and team retrospectives
4 | Preparing the demonstration
5 | Writing the thesis
5 | Final defence and demonstration
""",
bp="CP1:1,4 CP2:2,3,4 PR1:4,5 M1:1,2 F1:1,2,3,4,5",
fyp={
'CP': """
1 | Implementation progress against the sprint plan
1 | Code quality: structure, readability and adherence to the design
1 | Core features working end to end in a demonstrable build
2 | Test plan with unit and integration tests for the implemented modules
2 | Automated testing tools used and results recorded
2 | Evaluation of performance or usability with real data or users
3 | Third-party licences checked and complied with
3 | Personal data handled with consent and protection
3 | Ethical risks of the system identified and addressed
4 | Tasks shared fairly and tracked on the team's board
4 | Integration of members' work through version control
4 | Regular meetings with the supervisor and recorded actions
4 | Each member able to explain the current state of the whole system
4 | Conflicts within the team resolved constructively and recorded
4 | Code reviews carried out between team members
""",
'PR': """
4 | Team presentation: every member presents and the parts fit together
4 | Coordinated answers to the panel's questions
5 | Clarity of the presentation of results and contributions
5 | Professional slides and time management
5 | Live demonstration integrated smoothly into the presentation
5 | Key results and contributions highlighted for a general audience
4 | Roles of team members in the project explained clearly
""",
'M': """
1 | Implementation progress: proportion of planned features completed
1 | Quality of the implemented modules and their integration
1 | Adherence to the approved design with justified deviations
1 | Use of sound engineering practices such as reviews and refactoring
2 | Testing strategy and tools selected for the project
2 | Test results so far and defects found and fixed
2 | Plan for performance or usability evaluation
2 | Evaluation criteria defined against the objectives
2 | Test environment and tools configured for repeatable testing
""",
'F': """
1 | Final demonstration: completeness of implemented features against the SRS
1 | Technical depth and quality of the implementation
2 | Testing and evaluation results with interpretation
2 | Comparison of the system's performance against its objectives
3 | Professional and ethical considerations: licensing, privacy and responsible use
3 | Discussion of the system's social impact and limitations
3 | Data protection and security measures appropriate to the system's users
4 | Team contribution: integration of all members' work in the final system
4 | Individual viva: each member explains their own contribution in depth
4 | Project management: milestones, meetings and decisions documented
5 | Thesis: structure, clarity, references and quality of writing
5 | Final defence presentation delivery
5 | Answers to the external examiner's questions
""",
},
)
