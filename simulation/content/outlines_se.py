"""BSSE courses of semesters three to six."""
from ._dsl import course

T1 = "A1:1 A2:2 A3:3,4 Q1:1 Q2:2 Q3:3 CP1:3,4 M1:1,2 F1:1,2,3,4"
T4_4 = "A1:1 A2:2,3 Q1:1 Q2:2 Q3:3 CP1:3,4 PR1:4 M1:1,2 F1:1,2,3,4"
T4_5 = "A1:1 A2:2,3 Q1:1 Q2:2 Q3:3 CP1:3,4 PR1:4,5 M1:1,2 F1:1,2,3,4,5"

course('SEN231',
clos="""
3 | Analyze stakeholders, goals and the problem domain using appropriate elicitation techniques. [C4 – Analyze]
4 | Specify and model requirements using natural-language templates, use cases, user stories and UML. [C3 – Apply]
3 | Evaluate requirements for quality and manage them through validation, prioritisation, traceability and change control. [C5 – Evaluate]
6 | Work in a team to conduct elicitation sessions and negotiate requirements with stakeholders. [A3 – Value]
7 | Communicate requirements clearly through a software requirements specification and presentations. [A2 – Respond]
""",
weeks="""
1 | Requirements engineering and its role in project success
1 | Stakeholder identification and analysis
1 | Elicitation techniques: interviews, questionnaires and observation
1 | Workshops, prototyping and domain analysis
2 | Functional and non-functional requirements
2 | Use case modelling and scenarios
2 | User stories and acceptance criteria
2 | Domain and behaviour modelling with UML
3 | Requirements quality attributes and reviews
3 | Prioritisation techniques
3 | Traceability and requirements management tools
3 | Change management and requirements volatility
4 | Negotiation and conflict resolution with stakeholders
4 | Team-based elicitation and facilitation
5 | Writing the SRS: IEEE 29148 structure
5 | SRS presentations and walkthroughs
""",
bp=T4_5,
bank="""
1S Define a stakeholder and list five stakeholders of a hospital management system.
1M Prepare a stakeholder map for a university online admission system.
1M Compare interviews and questionnaires as elicitation techniques.
1M Write ten open and closed interview questions for eliciting requirements of a pharmacy app.
1M Explain the problems of scope, understanding and volatility in elicitation.
1S What is tacit knowledge and why is it hard to elicit?
1M Explain how observation (ethnography) reveals requirements that interviews miss.
1M Explain the role of prototyping in elicitation.
1S What is a domain model?
1M Analyse the given interview transcript and extract the stakeholder goals.
1L Analyse the stakeholders and goals of a city bus ticketing system and recommend an elicitation plan.
1S What is a JAD session?
1M Explain goal-oriented requirements engineering with an example goal tree.
1M Explain how to elicit requirements from existing documents and systems.
1M Compare brainstorming and focus groups for elicitation.
1M Explain the difference between a problem domain and a solution domain.
2M Write five functional requirements for an online exam system using the "shall" template.
2M Write measurable non-functional requirements for performance, availability and security.
2M Draw a use case diagram for a library system with include and extend relationships.
2M Write a fully dressed use case for "Withdraw Cash" at an ATM.
2M Write user stories with acceptance criteria in Given-When-Then form.
2S Distinguish between a functional and a non-functional requirement.
2M Draw an activity diagram for the online leave-application process.
2M Draw a state machine diagram for an order in an e-commerce system.
2M Convert the given vague requirement into a testable one.
2L Specify the requirements of a food delivery app using use cases and non-functional requirements.
2S What is an actor in a use case?
2M Draw a domain class diagram for the given clinic scenario.
3M Review the given requirements against the IEEE quality attributes and list defects.
3M Prioritise the given requirements using MoSCoW.
3M Explain the AHP method for prioritisation with a small example.
3M Build a traceability matrix linking the given requirements to design and tests.
3M Explain the steps of a requirements change control process.
3S What is requirements creep?
3L Evaluate the given SRS excerpt for ambiguity, completeness and consistency, and propose corrections.
3M Explain how requirements baselines are managed.
3M Explain how requirements volatility affects cost and schedule.
3M Compare inspections and walkthroughs for validating requirements.
4M Explain how a team should run a requirements workshop with conflicting stakeholders.
4M Describe how your team negotiated a requirements conflict during the project.
4M Explain the roles of a facilitator and scribe in a team elicitation session.
5M Outline the sections of an SRS according to IEEE 29148.
5M Write the introduction and scope section of an SRS for a campus parking system.
5L Explain how you would present an SRS to non-technical stakeholders and confirm their understanding.
5M Write a glossary entry and explain why a glossary improves an SRS.
""",
proj="""
3 | Requirements specified with measurable acceptance criteria
3 | Traceability from goals to requirements to tests
3 | Validation: review findings recorded and resolved
3 | Prioritisation justified with stakeholder input
4 | Team elicitation sessions planned and conducted
4 | Negotiation records showing how conflicts were resolved
4 | Balanced contribution of team members to the SRS
4 | Peer evaluation of collaboration
""",
pres="""
4 | Team walkthrough of the SRS with clear roles for each member
4 | Responses to stakeholder questions handled jointly
4 | Evidence of stakeholder involvement presented
5 | Clarity of the requirements presented to the audience
5 | Visual models used effectively to explain the system
5 | Structure and timing of the presentation
""",
)

course('SEN241',
clos="""
3 | Analyze quality attributes and design principles such as cohesion, coupling and SOLID for a given system. [C4 – Analyze]
4 | Apply object-oriented design patterns to solve recurring design problems. [C3 – Apply]
4 | Design and evaluate software architectures using styles, views and quality-attribute trade-offs. [C6 – Create]
7 | Communicate architectural decisions through views, decision records and presentations. [A2 – Respond]
""",
weeks="""
1 | Software design and its place in the life cycle
1 | Design principles: abstraction, modularity and information hiding
1 | Cohesion, coupling and SOLID
1 | Quality attributes and scenarios
2 | Creational patterns
2 | Structural patterns
2 | Behavioural patterns
2 | Anti-patterns and refactoring towards patterns
3 | Architectural styles: layered, client-server and pipe-and-filter
3 | Event-driven and microservice architectures
3 | Architectural views: 4+1 and C4
3 | Architecture evaluation with ATAM
3 | Designing for performance, security and availability
3 | Architecture in agile projects
4 | Architecture decision records and documentation
4 | Architecture presentations
""",
bp=T4_4,
bank="""
1S Define cohesion and coupling.
1M Apply the single-responsibility principle to the given class and redesign it.
1M Explain the open-closed principle with an example of adding a new payment method.
1M Explain the Liskov substitution principle with a counterexample.
1M Explain dependency inversion and show how it decouples a service from its database.
1S What is information hiding?
1M Write a quality-attribute scenario for the availability of an online banking system.
1M Identify the coupling problems in the given class diagram.
1M Explain the interface segregation principle with an example.
1M Explain the difference between functional requirements and quality attributes in design.
1L Analyse the given design against SOLID and propose an improved class diagram.
1S What is a quality attribute?
1M Explain the trade-off between performance and modifiability.
1M Explain the law of Demeter.
1M Explain abstraction and modularity with examples.
2M Apply the Strategy pattern to the given sorting options.
2M Apply the Observer pattern to the given weather-station scenario.
2M Apply the Factory Method pattern to create different document types.
2M Apply the Adapter pattern to integrate a third-party payment API.
2M Apply the Decorator pattern to add features to a coffee order.
2S Name the three categories of GoF design patterns.
2M Explain the Singleton pattern and its drawbacks.
2M Apply the Composite pattern to a file-system hierarchy.
2M Apply the State pattern to an order's life cycle.
2L Identify the patterns needed for the given text-editor design and draw the resulting class diagram.
2S What is an anti-pattern?
2M Explain the God Class anti-pattern and how to refactor it.
3M Compare layered and microservice architectures for an e-commerce platform.
3M Draw the 4+1 views for a ride-hailing system.
3M Explain the pipe-and-filter style with an example.
3M Explain event-driven architecture and its benefits.
3M Explain the steps of ATAM.
3S What is an architectural tactic?
3L Design and evaluate an architecture for a national online examination system with 100,000 concurrent users.
3M Explain tactics for improving availability.
3M Draw a C4 container diagram for the given system.
3M Explain how architecture evolves in agile projects.
3M Explain tactics for improving security in an architecture.
4M Write an architecture decision record for choosing a message broker.
4M Explain how to present an architecture to developers and to managers differently.
4L Explain how you would document and communicate the architecture of your team project.
4M Explain why recording rejected alternatives is valuable.
""",
proj="""
3 | Architecture designed with justified styles and tactics
3 | Quality-attribute scenarios addressed by the design
3 | Design patterns applied where they solve real problems
3 | Evaluation of trade-offs and risks in the architecture
4 | Architecture views consistent with each other and the code
4 | Decision records explaining key choices and alternatives
4 | Documentation understandable by a new team member
4 | Walkthrough of the design with the instructor
""",
pres="""
4 | Clarity of architectural views presented
4 | Justification of decisions and trade-offs
4 | Answers to questions on design alternatives
4 | Visual quality of diagrams
4 | Organisation and timing of the presentation
""",
)

course('SEN242',
clos="""
2 | Apply clean-code practices, coding standards and defensive programming to write readable, robust code. [C3 – Apply]
5 | Use version control, build tools, IDEs and continuous integration in software construction. [C3 – Apply]
4 | Develop well-tested code using test-driven development, refactoring and design patterns. [C6 – Create]
3 | Analyze code quality using static analysis, code metrics and code reviews. [C4 – Analyze]
""",
weeks="""
1 | Software construction and its challenges
1 | Clean code: naming, functions and comments
1 | Coding standards and style guides
1 | Defensive programming and error handling
2 | Version control with Git: branching and merging
2 | Build tools and dependency management
2 | Debugging techniques and tools
2 | Continuous integration
3 | Unit testing and test doubles
3 | Test-driven development
3 | Refactoring and code smells
3 | Construction with design patterns
3 | Concurrency in construction
4 | Static analysis and code metrics
4 | Code reviews and pull requests
4 | Construction for maintainability
""",
bp=T1,
bank="""
1S Rename the variables and functions in the given snippet to follow clean-code naming rules.
1M Refactor the given 60-line function into smaller, well-named functions.
1M Rewrite the given code to replace magic numbers with named constants.
1M Add defensive checks and meaningful exceptions to the given method.
1M Explain when comments help and when they are a code smell.
1S What is a guard clause?
1M Explain the difference between checked and unchecked exceptions with examples.
1M Rewrite the given nested if-else code using early returns.
1S What is a coding standard?
1M Explain design by contract with preconditions and postconditions.
1L Review the given class against clean-code principles and rewrite it.
1S What is the DRY principle?
1M Explain why functions should do one thing.
1M Explain assertions and when to use them.
1M Rewrite the given error-code-based function using exceptions.
1M Explain immutability and its benefits for robust code.
2M Explain a Git branching strategy for a team of five developers.
2M Write the Git commands to create a feature branch, commit, rebase and push.
2M Explain how dependency management tools resolve version conflicts.
2M Write a build script that compiles, tests and packages the given project.
2M Explain how a CI server builds and tests each commit.
2S What is a merge conflict?
2M Explain the use of a debugger's watch and conditional breakpoints.
2M Explain semantic versioning.
2M Explain why the build should fail when a test fails.
2L Design the version control and CI workflow for your semester project.
2S What is a pull request?
2M Explain git bisect for finding the commit that introduced a bug.
2M Explain the difference between merge and rebase.
2M Explain how to reproduce a bug reported by a user before fixing it.
2M Explain the purpose of a lock file in dependency management.
3M Write unit tests for the given Stack class.
3M Apply TDD to develop a function that validates Pakistani CNIC numbers, showing the tests first.
3M Identify three code smells in the given code and refactor them.
3M Use a mock object to test a service that sends emails.
3M Apply the Strategy pattern to remove the given switch statement.
3S What is the red-green-refactor cycle?
3L Develop a shopping-cart module using TDD and explain each iteration.
3M Explain how to make a class thread-safe.
3M Explain the difference between a stub and a mock.
3M Refactor the given code using extract class and move method.
3M Write parameterised tests for the given grading function.
4M Compute the cyclomatic complexity of the given method.
4M Interpret the static-analysis report for the given project.
4M Explain what a reviewer should look for in a code review.
4L Analyse the quality of the given module using metrics and recommend improvements.
4M Explain technical debt and how it is measured.
4M Explain code coverage and its limitations.
""",
proj="""
3 | Features developed test-first with passing automated tests
3 | Refactoring applied to remove identified code smells
3 | Design patterns used where they simplify the code
3 | Robust error handling and input validation
4 | Static analysis issues fixed and metrics within agreed limits
4 | Code reviews completed with documented feedback
4 | Maintainability improvements measured before and after
4 | Demonstration and report
""",
)

course('SEN351',
clos="""
3 | Analyze software quality using quality models, standards and cost-of-quality concepts. [C4 – Analyze]
4 | Apply quality assurance practices such as QA planning, reviews, inspections and configuration management. [C3 – Apply]
3 | Analyze quality and reliability data using software metrics and reliability models. [C4 – Analyze]
6 | Work in a team to plan and carry out quality assurance activities on a project. [A3 – Value]
""",
weeks="""
1 | What is software quality
1 | Quality models: McCall, Boehm and ISO/IEC 25010
1 | Cost of quality
1 | Quality standards and CMMI
2 | Software quality assurance planning
2 | Reviews, walkthroughs and inspections
2 | Configuration management and change control
2 | Defect management and root-cause analysis
3 | Product quality metrics
3 | Process quality metrics
3 | Software reliability and reliability growth models
3 | Statistical process control
3 | Quality in agile teams
4 | Team QA planning and execution
4 | Quality audits
4 | QA project presentations
""",
bp=T4_4,
bank="""
1S Define software quality from the user's and the developer's perspective.
1M Explain the characteristics of the ISO/IEC 25010 quality model.
1M Compare McCall's and Boehm's quality models.
1M Explain the cost of quality with prevention, appraisal and failure costs.
1M Explain the CMMI maturity levels.
1S What is a quality attribute?
1M Analyse the quality problems in the given project post-mortem.
1M Explain why quality cannot be tested into a product.
1M Explain ISO 9001 and its relevance to software companies.
1M Compare the cost of finding defects in requirements and in production.
1L Analyse the quality requirements of a banking app using ISO/IEC 25010 and prioritise them.
1S What is a defect?
1M Explain the difference between quality assurance and quality control.
1M Explain the role of an SQA group in an organisation.
1M Explain how quality goals are set for a project.
2M Write the main sections of an SQA plan for a mobile app project.
2M Explain the steps of a Fagan inspection.
2M Compare walkthroughs, technical reviews and inspections.
2M Prepare a code review checklist for the given language.
2M Explain configuration items, baselines and version control in configuration management.
2S What is a baseline?
2M Explain the change control board and its role.
2M Perform a root-cause analysis of the given defect using a fishbone diagram.
2M Explain the defect life cycle.
2L Plan the quality assurance activities for a six-month project with three releases.
2S What is a configuration audit?
2M Explain how a defect-tracking system supports QA.
3M Compute defect density and defect removal efficiency for the given data.
3M Compute MTBF and availability from the given failure data.
3M Explain the Goel-Okumoto reliability growth model.
3M Draw a control chart for the given defect data and interpret it.
3M Explain how agile teams build quality in.
3S What is defect removal efficiency?
3L Analyse the given defect data from three releases and recommend process improvements.
3M Explain Pareto analysis of defects.
3M Explain how code churn relates to defects.
3M Compute the reliability of the system over 100 hours given its failure rate.
4M Explain how a QA team should divide review responsibilities.
4M Describe how your team carried out an inspection and what you found.
4L Explain how a QA team can build a quality culture in a development team that resists reviews.
4M Explain how to give review feedback constructively.
""",
proj="""
3 | QA plan with goals, activities, standards and metrics
3 | Inspection records with defects found and resolved
3 | Quality metrics collected and analysed
3 | Root-cause analysis and improvement actions
4 | Team roles in QA activities clearly assigned
4 | Collaboration between authors and reviewers
4 | Balanced contribution of all members
4 | Team reflection on QA effectiveness
""",
pres="""
4 | Team presentation of QA results
4 | Every member presents part of the findings
4 | Evidence from inspections and metrics shown
4 | Answers to questions on the QA process
4 | Organisation and timing
""",
)

course('SEN352',
clos="""
3 | Analyze web application requirements, architectures and protocols. [C4 – Analyze]
4 | Design and develop responsive front ends and RESTful back ends for web applications. [C6 – Create]
3 | Evaluate web applications for security, performance and accessibility. [C5 – Evaluate]
6 | Work in a team to deliver a web application using an agile process. [A3 – Value]
""",
weeks="""
1 | The web: HTTP, browsers and servers
1 | Web application architectures
1 | Requirements and information architecture for the web
1 | Web standards and accessibility basics
2 | HTML, CSS and responsive design
2 | JavaScript and front-end frameworks
2 | REST API design
2 | Server-side development and databases
3 | Authentication and session management
3 | Web security: OWASP Top 10
3 | Web performance optimisation
3 | Accessibility evaluation
3 | Testing web applications
4 | Deployment and hosting
4 | Team web project delivery
4 | Project presentations
""",
bp=T4_4,
bank="""
1S Explain the request-response cycle of HTTP.
1M Compare HTTP methods GET, POST, PUT and DELETE with their semantics.
1M Explain HTTP status codes 200, 201, 301, 400, 401, 404 and 500.
1M Compare client-side and server-side rendering.
1M Compare monolithic and single-page application architectures for a news website.
1S What is a cookie?
1M Draw the site map and navigation structure for a university website.
1M Explain the role of DNS, CDN and the web server in loading a page.
1M Analyse the requirements of an online shop and identify its main pages and APIs.
1M Explain HTTPS and why it matters.
1L Analyse the architecture needed for a ticket-booking site with sudden peaks of traffic.
1S What is a web standard?
1M Explain caching headers and how browsers use them.
1M Explain the difference between HTTP/1.1 and HTTP/2.
1M Explain stateless communication and its implications.
2M Design a responsive layout for a product page using CSS Grid and media queries.
2M Design REST endpoints for a blog with posts and comments.
2M Write a JSON response for a paginated list of products.
2M Explain how a front-end framework manages component state.
2M Design the database schema and API for a library reservation system.
2S What is a REST resource?
2M Design form validation on the client and the server.
2M Explain API versioning strategies.
2M Design the component hierarchy of a dashboard page.
2L Design the front end, API and database of a campus events website.
2S What is a media query?
2M Explain how to handle file uploads securely.
3M Explain SQL injection and cross-site scripting and how to prevent them.
3M Explain CSRF and how tokens prevent it.
3M Evaluate the performance of the given page and suggest improvements.
3M Evaluate the accessibility of the given form against WCAG.
3M Explain password hashing and secure session management.
3S What is the OWASP Top 10?
3L Evaluate the given web application for security, performance and accessibility and prioritise fixes.
3M Explain lazy loading and code splitting.
3M Explain how to test a web application end to end.
3M Explain rate limiting and why APIs need it.
4M Explain how your team organised sprints for the web project.
4M Describe how your team integrated front-end and back-end work.
4L Discuss how a web team should handle a production bug found the day before a release.
4M Explain how code reviews helped your team's web project.
""",
proj="""
3 | Security controls implemented and tested
3 | Performance optimised with measured results
3 | Accessibility checked and issues fixed
3 | Responsive design works on phones and desktops
4 | Sprint planning and task board used by the team
4 | Pull requests and reviews among team members
4 | Integration of front end and back end by the team
4 | Team retrospective with improvements
""",
pres="""
4 | Team demonstration of the deployed application
4 | Each member explains their features
4 | Answers to questions on design and security
4 | Clarity and organisation of the presentation
4 | Evidence of agile process shown
""",
)

course('SEN355',
clos="""
2 | Explain mobile application architectures, platforms and cross-platform frameworks. [C2 – Understand]
5 | Use a cross-platform framework and its tooling to build multi-screen mobile interfaces. [C3 – Apply]
4 | Develop mobile applications with state management, cloud back ends and automated tests. [C6 – Create]
3 | Evaluate mobile app quality using testing, crash reports, analytics and user feedback. [C5 – Evaluate]
""",
weeks="""
1 | The mobile landscape and app architectures
1 | Native versus cross-platform development
1 | Dart language essentials
1 | Flutter architecture and the widget tree
2 | Layouts and responsive design in Flutter
2 | Navigation and routing
2 | Forms, input and validation
2 | Platform channels and device features
3 | State management with Provider and Bloc
3 | Back-end integration with REST and Firebase
3 | Local persistence and offline support
3 | Unit, widget and integration testing
3 | Continuous delivery for mobile apps
4 | Crash reporting and analytics
4 | Usability and performance evaluation
4 | Release management and store feedback
""",
bp=T1,
bank="""
1S Compare native, cross-platform and progressive web apps.
1M Explain the layered architecture of a mobile app (presentation, domain, data).
1M Explain how Flutter renders its UI and why it is fast.
1M Explain the difference between stateless and stateful widgets.
1M Write a Dart class with a named constructor and a factory constructor.
1S What is hot reload?
1M Explain async and await in Dart with an example.
1M Explain null safety in Dart.
1S What is a widget tree?
1M Compare Flutter and React Native.
1L Recommend an architecture and framework for a bank's customer app and justify your choice.
1S What is a build context?
1M Explain Dart streams with an example.
1M Explain the app lifecycle states in Flutter.
1M Explain how platform-specific code is called from Flutter.
1M Explain why separating UI from business logic helps testing.
2M Build a responsive login screen in Flutter.
2M Implement navigation with named routes and pass arguments between screens.
2M Build a form with validation for a registration screen.
2M Build a list view that loads more items as the user scrolls.
2M Use a platform channel to read the battery level.
2S What is a Scaffold?
2M Implement a tab layout with three screens.
2M Build a responsive layout that changes for tablets.
2M Display images from the network with caching and placeholders.
2L Build the screens and navigation of a campus cafeteria ordering app.
2S What is a route?
2M Implement a theme with light and dark modes.
2M Use the device camera to capture and display a photo.
2M Implement pull-to-refresh on a list.
2M Implement a search screen with a debounced input.
3M Manage the cart state of a shopping app with Provider.
3M Explain the Bloc pattern with events and states.
3M Fetch data from a REST API and handle loading and error states.
3M Store data offline with a local database and sync it later.
3M Write a widget test for the login form.
3S What is dependency injection?
3L Develop an expense-tracker app with state management, a cloud back end and tests.
3M Set up a CI pipeline that builds and tests a Flutter app.
3M Implement Firebase authentication and protect screens.
3M Write an integration test that completes a purchase flow.
4M Interpret the given crash report and identify the likely cause.
4M Evaluate the given app's analytics funnel and find where users drop off.
4M Evaluate the frame rendering performance of the given screen.
4L Evaluate the given app reviews and propose a prioritised improvement plan.
4M Explain how to run a usability test of a mobile app.
4M Explain staged rollouts and why they reduce release risk.
""",
proj="""
3 | App implements the agreed features across multiple screens
3 | State management keeps UI and data consistent
3 | Back-end integration with authentication and offline support
3 | Automated unit and widget tests
4 | Crash reporting and analytics integrated
4 | Performance measured and improved
4 | Usability tested with users and issues fixed
4 | Demonstration and report
""",
)

course('SEN356',
clos="""
2 | Explain game design principles, game loops and the structure of game engines. [C2 – Understand]
5 | Use a game engine and its tools to build scenes, physics, animation and user interfaces. [C3 – Apply]
4 | Develop gameplay systems including player control, enemy AI and game state management. [C6 – Create]
3 | Evaluate games through playtesting, balancing and performance profiling. [C5 – Evaluate]
""",
weeks="""
1 | What makes a game: mechanics, dynamics and aesthetics
1 | Game design documents
1 | The game loop and frame timing
1 | Game engine architecture
2 | Unity editor, scenes and game objects
2 | Components and scripting in C#
2 | Physics, colliders and rigid bodies
2 | Animation and audio
3 | Player controllers
3 | Enemy AI: finite state machines and pathfinding
3 | Game state, saving and loading
3 | User interface and menus
3 | Level design
4 | Playtesting and balancing
4 | Performance profiling and optimisation
4 | Publishing a game
""",
bp=T1,
bank="""
1S Explain the MDA framework of game design.
1M Write a one-page game design document for a 2D platformer.
1M Explain the game loop and why frame-rate independence matters.
1M Explain the components of a game engine.
1M Compare fixed and variable time steps.
1S What is a game mechanic?
1M Explain the core loop of a popular mobile game.
1M Explain flow theory and its use in game difficulty.
1S What is a game engine?
1M Explain the difference between 2D and 3D game development.
1L Design the core mechanics, progression and win conditions for an educational game on road safety.
1S What is a sprite?
1M Explain entity-component architecture.
1M Explain the role of feedback in game design.
1M Explain how player motivation differs among player types.
1M Explain rendering order and layers in a 2D game.
2M Write a C# script that moves a player with keyboard input using Time.deltaTime.
2M Set up colliders and rigid bodies so that the player lands on platforms.
2M Write a script that plays a sound when a coin is collected.
2M Create an animation controller with idle, run and jump states.
2M Explain prefabs and how they help level building.
2S What is a collider?
2M Write a script that spawns enemies at random positions every three seconds.
2M Explain triggers versus collisions.
2M Implement a camera that follows the player smoothly.
2L Build a scene with a player, platforms, collectibles and a scoring system.
2S What is a component in Unity?
2M Implement a health bar UI that updates when the player is hit.
2M Use raycasting to detect what the player is looking at.
2M Explain coroutines in Unity.
2M Implement a particle effect for an explosion.
3M Implement a finite state machine for an enemy with patrol, chase and attack states.
3M Use a navigation mesh to make an enemy follow the player.
3M Implement saving and loading of game progress.
3M Implement a pause menu and game-over screen.
3M Design a level that teaches the player a new mechanic.
3S What is a navigation mesh?
3L Develop a complete level with player control, enemy AI, scoring and a win condition.
3M Implement a difficulty system that adapts to the player's performance.
3M Implement an inventory system.
3M Implement object pooling for bullets.
4M Plan a playtest session, including tasks and questions.
4M Balance the given weapon statistics using playtest data.
4M Profile the given scene and identify the performance bottleneck.
4L Evaluate the given playtest results and propose design changes.
4M Explain draw-call batching and its benefits.
4M Explain how to measure player engagement after release.
""",
proj="""
3 | Playable game with complete core loop and win or lose conditions
3 | Player control and enemy AI behave reliably
3 | Game state, menus and saving implemented
3 | Level design introduces mechanics progressively
4 | Playtesting conducted with recorded feedback
4 | Balancing changes made from playtest data
4 | Performance profiled and optimised
4 | Demonstration and post-mortem report
""",
)

course('SEN361',
clos="""
3 | Analyze project feasibility, scope and work breakdown for software projects. [C4 – Analyze]
4 | Apply estimation and scheduling techniques such as function points, COCOMO and the critical path method. [C3 – Apply]
3 | Analyze project risk, quality and progress using risk registers and earned value management. [C4 – Analyze]
6 | Lead and coordinate a project team, managing roles, conflicts and stakeholder expectations. [A4 – Organize]
7 | Communicate project status through plans, reports and presentations to stakeholders. [A2 – Respond]
""",
weeks="""
1 | Software project management and the project life cycle
1 | Project selection and feasibility
1 | Scope management and the work breakdown structure
1 | Project charter and stakeholders
2 | Size estimation: LOC, function points and story points
2 | Effort estimation: COCOMO II
2 | Scheduling: network diagrams and the critical path
2 | Resource allocation and Gantt charts
3 | Risk management
3 | Quality management in projects
3 | Monitoring and control: earned value
3 | Agile project management
4 | Managing people and teams
4 | Conflict management and leadership
5 | Communication management and status reporting
5 | Project presentations
""",
bp=T4_5,
bank="""
1S List the five process groups of project management.
1M Prepare a work breakdown structure for developing a hospital appointment app.
1M Perform a feasibility analysis of the given project proposal.
1M Write a project charter for a university attendance system.
1M Compute the NPV of the given two projects and recommend one.
1S What is scope creep?
1M Explain the triple constraint of scope, time and cost.
1M Identify the stakeholders of a national ID system and their interests.
1M Explain how to control scope changes in a fixed-price project.
1M Compute the payback period for the given investment.
1L Analyse the given project scenario and prepare its scope statement and WBS.
1S What is a project charter?
1M Compare predictive and adaptive project life cycles.
1M Explain a RACI matrix with an example.
1M Explain why projects fail, using a case study.
2M Compute unadjusted and adjusted function points for the given system.
2M Estimate effort using basic COCOMO for a 30 KLOC organic project.
2M Draw the network diagram for the given activities and find the critical path.
2M Compute early and late start times and float for the given network.
2M Explain planning poker for story-point estimation.
2S What is float in a schedule?
2M Draw a Gantt chart for the given activities and resources.
2M Apply resource levelling to the given schedule.
2M Compute PERT estimates for the given optimistic, likely and pessimistic durations.
2L Estimate and schedule the given project, showing the critical path and the effect of a two-week delay.
2S What is a milestone?
2M Explain crashing and fast-tracking a schedule.
3M Prepare a risk register with five risks for a mobile banking project.
3M Compute SV, CV, SPI and CPI from the given earned value data.
3M Forecast the estimate at completion from the given data.
3M Explain risk response strategies with examples.
3M Explain quality planning, assurance and control in projects.
3S What is the cost performance index?
3L Analyse the earned value data of the given troubled project and recommend corrective actions.
3M Explain burndown charts and velocity in agile projects.
3M Compute risk exposure for the given risks and rank them.
4M Explain how a project manager should handle a conflict between two senior developers.
4M Explain Tuckman's stages of team development and the manager's role.
4L Describe how you would lead a team that is behind schedule and demotivated.
4M Explain how to motivate a distributed project team.
5M Write a weekly status report for the given project situation.
5M Explain how to communicate bad news about a delay to a client.
5L Prepare a communication plan for a project with ten stakeholder groups.
5M Write the agenda and minutes of a project steering committee meeting.
""",
proj="""
3 | Project plan with WBS, estimates and schedule
3 | Risk register maintained throughout the project
3 | Earned value tracking with corrective actions
3 | Quality plan with measurable criteria
4 | Team leadership: roles rotated and responsibilities clear
4 | Conflict and issue log with resolutions
4 | Stakeholder management activities documented
4 | Peer evaluation of team contribution
""",
pres="""
4 | Team presentation with every member leading a part
4 | Coordinated answers to stakeholder questions
4 | Evidence of how the team managed issues
5 | Clear status reporting with charts
5 | Professional slides and timing
5 | Recommendations communicated persuasively
""",
)
