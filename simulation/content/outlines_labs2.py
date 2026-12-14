"""Labs of semesters four to six."""
from ._dsl import course

LAB3 = "LP1:1 LP2:1 LP3:2 LP4:2 LP5:2 LP6:3 LR1:1 LR2:1 LR3:2 LR4:2 OEL1:2 P1:3 V1:1,2 M1:1,2 F1:1,2,3"
LAB2 = "LP1:1 LP2:1 LP3:2 LP4:2 LP5:2 LP6:2 LR1:1 LR2:1 LR3:2 LR4:2 OEL1:2 P1:2 V1:1,2 M1:1,2 F1:1,2"

course('CMC261L',
clos="""
5 | Use network simulators, packet analysers and command-line tools to observe and troubleshoot network behaviour. [P3 – Guided Response]
4 | Configure LANs, IP addressing, routing and common network services to meet a given specification. [P4 – Mechanism]
6 | Work in a team to design, configure and demonstrate a small campus network. [A3 – Value]
""",
weeks="""
1 | Network cables and devices :: Crimp a straight-through and a crossover Ethernet cable and test them :: Identify the ports and LEDs of a switch and a router
1 | Network commands :: Use ipconfig, ping, tracert and nslookup to diagnose connectivity :: Use netstat to list open connections and listening ports
1 | Packet Tracer basics :: Build a two-PC network with a switch and verify connectivity :: Add a router and configure its interfaces
1 | Wireshark: capturing traffic :: Capture an HTTP request and identify the Ethernet, IP and TCP headers :: Capture a DNS query and its response and explain the fields
1 | TCP and UDP analysis :: Observe the TCP three-way handshake in Wireshark :: Compare a UDP DNS exchange with a TCP HTTP exchange
2 | IP addressing and subnetting :: Subnet 192.168.10.0/24 into four subnets and assign addresses :: Configure the subnets in Packet Tracer and verify with ping
2 | VLANs :: Create two VLANs on a switch and assign ports :: Configure inter-VLAN routing with router-on-a-stick :: Configure port security on the access switch and test it with an unknown device
2 | Static routing :: Configure static routes between three routers :: Add a default route and test connectivity to all networks
2 | Dynamic routing with RIP and OSPF :: Configure RIP on three routers and view the routing tables :: Configure single-area OSPF and compare convergence with RIP
2 | DHCP and DNS :: Configure a DHCP server for two subnets :: Configure a DNS server and resolve a host name from a client
2 | Access control lists and NAT :: Configure a standard ACL that blocks one host :: Configure NAT overload for a private network to reach the internet router :: Configure an extended ACL that allows web traffic only to the server
3 | Team project: network design :: Draw the topology and addressing plan for the team's campus network :: Divide configuration tasks among team members
3 | Team project: configuration :: Configure the assigned devices and document the commands :: Integrate the parts and troubleshoot connectivity
3 | Team project: demonstration :: Demonstrate end-to-end connectivity and services :: Explain your configured devices and answer questions
""",
bp=LAB3,
exam="""
1S Use ping and tracert to show the path to a given host and explain the output.
1M Capture traffic while opening a web page and identify the source and destination ports.
1M Build the given topology in Packet Tracer and verify connectivity between all hosts.
1M Use nslookup to find the IP address and mail servers of a given domain.
1S Explain the colour coding of the T568B standard and crimp a cable to it.
1M Filter a Wireshark capture to show only TCP SYN packets and explain what they show.
1M Use netstat to identify which process is listening on port 80.
2M Subnet the given network for four departments with the given host counts using VLSM.
2M Configure two VLANs and inter-VLAN routing on the given topology.
2L Configure OSPF on the given three-router network and verify the routing tables.
2M Configure a DHCP server and show that clients in two subnets get correct addresses.
2M Configure an ACL that allows only HTTP traffic to the server and verify it.
2M Configure static routes so that all networks in the given topology can communicate.
2S Configure NAT overload and show the translation table.
2M Troubleshoot the given misconfigured network and list each fault you fixed.
2M Configure a DNS server and access a web server by name.
3M Demonstrate your team's campus network and show connectivity between all departments.
3M Make a change requested by the examiner to your team's network and verify it.
3M Explain your team's addressing plan and how it allows for growth.
3L Explain how your team divided the configuration and resolved one integration problem.
3M Show the documentation of the devices you configured and explain each command.
3M Add a new department subnet to your team's network and test it.
3S Explain which security measures your team applied to the network.
""",
viva="""
1 | What is the difference between a hub, a switch and a router?
1 | What information does a Wireshark capture show for each packet?
1 | Why does TCP need a three-way handshake?
2 | Why do we divide a network into subnets?
2 | How does OSPF choose the best path?
2 | What problem does NAT solve?
""",
oel="""
2 | Requirements analysed and a suitable topology proposed
2 | Addressing plan efficient and correct
2 | Devices configured correctly to meet the requirement
2 | Verification with ping, traceroute and show commands
2 | Troubleshooting approach systematic and documented
2 | Explanation of design choices during evaluation
""",
proj="""
3 | Team coordination: tasks divided and configuration documented by each member
3 | Topology and addressing plan suitable for the scenario
3 | Configuration: routing, VLANs and services work end to end
3 | Security: ACLs or other controls applied sensibly
3 | Demonstration: every member explains their part
3 | Report: topology diagram, addressing table and configuration files
""",
)

course('CMC331L',
clos="""
5 | Use a relational DBMS, SQL client and modelling tool to create, query and inspect databases. [P3 – Guided Response]
4 | Implement normalised schemas, complex SQL queries, views, stored procedures and triggers for given requirements. [P4 – Mechanism]
6 | Work in a team to design and demonstrate a database application with a working front end. [A3 – Value]
""",
weeks="""
1 | Installing the DBMS and using the SQL client :: Create a database and a table for students and insert ten rows :: Back up and restore the database
1 | DDL: tables, keys and constraints :: Create related tables with primary keys, foreign keys and check constraints :: Alter a table to add a column with a default value
1 | Simple queries :: Retrieve students of a given program sorted by CGPA :: Use LIKE, BETWEEN and IN to filter the results
1 | Aggregate functions and grouping :: Count students per program and show only programs with more than five :: Find the average, minimum and maximum marks per course
1 | Joins :: Write inner, left and right joins between students, enrolments and courses :: Find students who have not enrolled in any course
2 | Subqueries :: Find students who scored above the course average :: Use EXISTS and NOT EXISTS to answer the given questions
2 | ER modelling :: Draw an ER diagram for the given library scenario :: Map the ER diagram to relational tables
2 | Normalisation :: Normalise the given unnormalised table to 3NF :: Decompose the given table into BCNF and check that the decomposition is lossless :: Identify the functional dependencies in the given table
2 | Views and indexes :: Create a view of student transcripts :: Create an index and compare query plans before and after
2 | Stored procedures and functions :: Write a procedure that enrols a student in a course with validation :: Write a function that returns a student's CGPA
2 | Triggers and transactions :: Write a trigger that logs changes to marks :: Demonstrate commit and rollback in a fund-transfer transaction :: Show a lost update between two sessions and prevent it with the correct isolation level
3 | Team project: database design :: Prepare the ER diagram and normalised schema for the team project :: Divide tables, queries and forms among team members
3 | Team project: implementation :: Implement the schema, sample data and CRUD forms :: Write the reports required by the project brief
3 | Team project: demonstration :: Demonstrate the application with sample data :: Explain your queries and forms and answer questions
""",
bp=LAB3,
exam="""
1S Create the given table with appropriate data types and a primary key.
1M Write queries to list, filter and sort the given employee data as specified.
1M Write a query that shows the number of employees and average salary per department.
1M Write a query using a join to list each order with its customer name and total.
1S Insert, update and delete rows in the given table according to the instructions.
1M Add foreign key and check constraints to the given tables and test them with invalid data.
1M Find the customers who have never placed an order using a left join.
2M Write a subquery that lists products priced above the average price of their category.
2M Normalise the given table to 3NF and write the CREATE TABLE statements.
2L Draw an ER diagram for the given clinic scenario and implement it as tables.
2M Create a view showing each student's courses and grades, and query it.
2M Write a stored procedure that transfers stock between warehouses inside a transaction.
2M Write a trigger that prevents marks greater than the maximum from being inserted.
2M Write a function that returns the total fee due for a given student.
2S Create an index on the given column and show its effect on the query plan.
2M Write a query using GROUP BY and HAVING to find courses with more than 30 students.
3M Demonstrate your team project and run three reports from the front end.
3M Add a new feature to your team's application as asked by the examiner.
3M Explain your team's schema and how it supports the project requirements.
3L Show how your team divided the work and how you integrated each member's tables and forms.
3M Show the normalisation steps your team took for one table of the project.
3M Write a new report query for your team's database on the examiner's request.
3S Explain the role you played in your team project.
""",
viva="""
1 | What is the difference between a primary key and a unique key?
1 | Why do we use a foreign key constraint?
1 | What is the difference between WHERE and HAVING?
2 | What anomalies does normalisation remove?
2 | When would you use a view instead of a table?
2 | What are the ACID properties of a transaction?
""",
oel="""
2 | Requirements translated into entities, relationships and constraints
2 | Normalised schema with justified keys
2 | Correct SQL for the required queries and reports
2 | Use of views, procedures or triggers where appropriate
2 | Testing with sample data, including edge cases
2 | Explanation of the design during evaluation
""",
proj="""
3 | Normalised schema (3NF) with ER diagram and working CRUD forms
3 | Team coordination: tasks divided and integrated through a shared repository
3 | Reports: required queries implemented and correct on the sample data
3 | Data integrity: constraints, transactions and validation in place
3 | Demonstration: every member explains their part
3 | Documentation: schema, queries and user guide
""",
)

course('CMC381L',
clos="""
5 | Use Python, Jupyter and AI libraries to implement and visualise search, reasoning and learning algorithms. [P3 – Guided Response]
4 | Implement search, game-playing, constraint satisfaction, logical inference and basic learning algorithms for given problems. [P4 – Mechanism]
6 | Work in a team to build and present an AI agent for a chosen problem. [A3 – Value]
""",
weeks="""
1 | Python for AI: lists, dictionaries and classes :: Implement a class for a grid world with walls and a goal :: Write a function that returns the valid moves from a grid cell
1 | Problem formulation :: Formulate the 8-puzzle as a search problem with states, actions and goal test :: Formulate the water-jug problem and list its successor function
1 | Uninformed search :: Implement BFS and DFS on the 8-puzzle and compare nodes expanded :: Implement uniform-cost search on a weighted map of Pakistani cities
1 | Informed search :: Implement A* with the Manhattan distance heuristic for the 8-puzzle :: Compare A* with greedy best-first search on the same problems
1 | Local search :: Solve the travelling salesperson problem for ten cities with hill climbing :: Solve it with simulated annealing and compare tour lengths
2 | Adversarial search :: Implement minimax for Connect-Four on a small board :: Add alpha-beta pruning and measure the time saved
2 | Constraint satisfaction :: Solve a timetabling CSP with backtracking :: Add the minimum-remaining-values heuristic and compare :: Solve a Sudoku puzzle as a CSP using backtracking with constraint propagation
2 | Propositional logic :: Implement truth-table entailment for a small knowledge base :: Use a SAT solver library to solve a logic puzzle
2 | First-order logic and Prolog :: Write Prolog facts and rules for a family tree and query relationships :: Write rules that find all ancestors of a person
2 | Probabilistic reasoning :: Compute posterior probabilities with Bayes' rule for a diagnosis problem :: Build a small Bayesian network and query it with a library
2 | Introduction to machine learning :: Train a decision tree classifier on the iris dataset and report accuracy :: Train a k-nearest-neighbour classifier and compare for three values of k :: Train a naive Bayes classifier on the same data and compare accuracy with the decision tree
3 | Team project: agent design :: Define the team's agent, its environment and performance measure :: Assign modules and set up the shared repository
3 | Team project: implementation :: Implement and test the agent's search or reasoning module :: Integrate the modules and evaluate the agent
3 | Team project: presentation :: Demonstrate the agent :: Present the evaluation results and each member's contribution
""",
bp=LAB3,
exam="""
1S Write the state representation and successor function for the given puzzle.
1M Implement BFS for the given graph and print the path and nodes expanded.
1M Implement A* on the given grid with obstacles and display the path.
1M Implement hill climbing for the n-queens problem and report how often it succeeds in 20 runs.
1S Explain why DFS may not find the shortest path, using the given example.
1M Implement uniform-cost search and find the cheapest route between two given cities.
1M Compare the nodes expanded by BFS and A* on three given start states.
2M Implement minimax with alpha-beta for the given game tree and report the pruned branches.
2M Solve the given map-colouring CSP with backtracking and forward checking.
2L Write Prolog rules for the given scenario and answer the four queries.
2M Compute the posterior probability for the given diagnosis problem using Bayes' rule.
2M Train a decision tree on the given dataset and report accuracy and the confusion matrix.
2M Implement truth-table entailment for the given knowledge base and query.
2S Train a k-NN classifier and report accuracy for k = 1, 3 and 5.
3M Demonstrate your team's AI agent and explain its performance measure.
3M Modify your team's agent as requested by the examiner and show the effect.
3M Explain your team's evaluation of the agent and its limitations.
3L Explain how your team divided the work and integrated the agent's modules.
3M Run your team's agent on a new environment configuration given by the examiner.
3M Show the commit history of your team project and explain your contribution.
3S Explain one ethical concern about deploying your team's agent.
""",
viva="""
1 | What is the difference between BFS and uniform-cost search?
1 | When is A* optimal?
1 | Why can hill climbing get stuck?
2 | How does alpha-beta pruning keep the minimax result unchanged?
2 | What is forward checking in a CSP?
2 | What does a Bayesian network represent?
""",
oel="""
2 | Problem formulated clearly as a search, CSP or learning task
2 | Suitable algorithm chosen and justified
2 | Correct implementation with readable code
2 | Experimental comparison of at least two approaches
2 | Interpretation of results and limitations
2 | Explanation during evaluation
""",
proj="""
3 | Team planning: environment, agent and performance measure agreed and documented
3 | Implementation: search or reasoning module works correctly
3 | Evaluation: agent tested on several scenarios with results reported
3 | Integration: members' modules work together through a shared repository
3 | Presentation: every member explains their part
3 | Reflection on limitations and ethical considerations
""",
)

course('SEN242L',
clos="""
5 | Use an IDE, build tool, version control and unit-testing framework to construct and test software. [P3 – Guided Response]
4 | Implement well-structured, tested code using coding standards, refactoring, design patterns and defensive programming. [P4 – Mechanism]
6 | Work in a team using pull requests and code reviews to build and demonstrate a small application. [A3 – Value]
""",
weeks="""
1 | Setting up the development environment :: Create a Java project with Maven and run it from the command line :: Configure the IDE's formatter and code inspections
1 | Git workflow :: Create a feature branch, commit and open a pull request :: Resolve a merge conflict in the given repository
1 | Unit testing with JUnit :: Write unit tests for a Calculator class covering normal and boundary cases :: Measure code coverage and add tests to reach 90%
1 | Coding standards and static analysis :: Run a static analyser on the given code and fix the reported issues :: Rename variables and methods in the given class to follow the coding standard
1 | Defensive programming and exceptions :: Add input validation and meaningful exceptions to the given bank account class :: Write tests that check the exceptions are thrown
2 | Refactoring :: Refactor a long method using extract method and remove duplicated code :: Replace conditional logic with polymorphism in the given payment code
2 | Design patterns I :: Implement the Strategy pattern for different discount rules :: Implement the Observer pattern for stock price notifications :: Implement the Decorator pattern to add logging to a data source
2 | Design patterns II :: Implement the Factory Method pattern for creating report objects :: Implement the Singleton pattern safely for a configuration class
2 | Test-driven development :: Develop a string utility class test-first :: Develop a shopping cart class test-first with at least eight tests
2 | Mocking and integration tests :: Use a mocking library to test a service that depends on a repository :: Write an integration test against an in-memory database :: Write a test for a class that reads from a file using a temporary test file
2 | Build automation and continuous integration :: Configure a CI pipeline that builds and runs tests on each push :: Make the pipeline fail on a failing test and then fix it
3 | Team project: setup :: Create the team repository, branching strategy and task board :: Agree on coding standards and a definition of done
3 | Team project: construction :: Implement your assigned feature with tests and submit a pull request :: Review a teammate's pull request and leave constructive comments
3 | Team project: demonstration :: Demonstrate the integrated application with the CI pipeline passing :: Explain your feature, tests and review history
""",
bp=LAB3,
exam="""
1S Create a Maven project, add a dependency and build it from the command line.
1M Write JUnit tests for the given class covering normal, boundary and invalid inputs.
1M Fix the issues reported by the static analyser in the given code.
1M Create a branch, make a change, commit it and merge it, showing the Git log.
1S Explain the purpose of each section of the given pom.xml file.
1M Add input validation and exceptions to the given method and test them.
1M Measure the code coverage of the given test suite and add tests for the uncovered branch.
2M Refactor the given long method into smaller methods without changing its behaviour.
2L Implement the Strategy pattern for the given shipping-cost rules and test each strategy.
2M Implement the Observer pattern for the given notification scenario.
2M Develop the given function using test-driven development, showing the tests written first.
2M Use a mock object to test the given service class in isolation.
2M Replace the given switch statement with polymorphism.
2S Implement a thread-safe Singleton and explain why it is thread safe.
3M Demonstrate your team project and show the CI pipeline passing.
3M Implement a small change requested by the examiner through a pull request.
3M Show a pull request you reviewed and explain your comments.
3L Explain your team's branching strategy and how it prevented conflicts.
3M Show the task board of your team project and explain how work was assigned.
3M Write an additional test for a teammate's feature and run it in the pipeline.
3S Explain your team's definition of done.
""",
viva="""
1 | Why should unit tests be independent of each other?
1 | What is a merge conflict and how is it resolved?
1 | What does code coverage measure, and what does it not tell you?
2 | What is the difference between refactoring and rewriting?
2 | When would you use the Factory Method pattern?
2 | Why are mock objects useful in unit testing?
""",
oel="""
2 | Problem analysed and a clean design proposed
2 | Code follows the agreed coding standard
2 | Unit tests written and passing with good coverage
2 | Appropriate use of design patterns or refactoring
2 | Version control used with meaningful commits
2 | Explanation of design decisions during evaluation
""",
proj="""
3 | Pull requests and code reviews: every member reviewed and was reviewed
3 | Feature implementation: assigned features complete and working
3 | Testing: automated tests run in the CI pipeline
3 | Code quality: coding standard followed and duplication avoided
3 | Demonstration: each member explains their feature and tests
3 | Team process: task board and definition of done used consistently
""",
)

course('AIC351L',
clos="""
5 | Use scikit-learn, pandas and Jupyter to prepare data and train, tune and evaluate machine learning models. [P3 – Guided Response]
4 | Implement supervised and unsupervised learning pipelines and compare models with appropriate metrics. [P4 – Mechanism]
6 | Work in a team to deliver and present an end-to-end machine learning project on a real dataset. [A3 – Value]
""",
weeks="""
1 | Exploratory data analysis :: Explore the given housing dataset and report summary statistics and correlations :: Visualise feature distributions and relationships with the target
1 | Data preprocessing :: Impute missing values and scale numeric features :: Encode categorical features and split data into train and test sets
1 | Linear regression :: Implement linear regression with gradient descent in NumPy :: Train scikit-learn's LinearRegression and compare the coefficients
1 | Regularisation :: Train ridge and lasso models and plot validation error against alpha :: Explain which features lasso removes
1 | Logistic regression :: Train a logistic regression classifier and plot the decision boundary :: Report precision, recall and F1 on the test set
2 | k-nearest neighbours and naive Bayes :: Tune k for a k-NN classifier with cross-validation :: Train a naive Bayes spam classifier on the given SMS dataset
2 | Decision trees and random forests :: Train a decision tree and visualise it :: Train a random forest and compare feature importances :: Train a gradient boosting model and compare it with the random forest
2 | Support vector machines :: Train linear and RBF SVMs and compare accuracy :: Tune C and gamma with grid search
2 | Model evaluation :: Plot ROC curves for three classifiers :: Handle class imbalance with class weights and compare recall
2 | Clustering :: Apply k-means to customer data and choose k with the elbow method :: Apply hierarchical clustering and draw a dendrogram :: Apply DBSCAN to the same data and compare the clusters with k-means
2 | Dimensionality reduction and pipelines :: Apply PCA and plot the explained variance :: Build a scikit-learn Pipeline with preprocessing and a model
3 | Team project: problem and data :: Define the team's ML problem, dataset and success metric :: Clean and explore the data and share the notebook
3 | Team project: modelling :: Train and tune at least three models :: Compare models and select the final one with justification
3 | Team project: presentation :: Present the results and error analysis :: Explain your contribution and the model's limitations
""",
bp=LAB3,
exam="""
1S Load the given dataset and report the number of missing values per column.
1M Preprocess the given dataset with imputation, scaling and one-hot encoding using a ColumnTransformer.
1M Train a linear regression model and report RMSE and R-squared on the test set.
1M Plot the correlation matrix of the given features and identify two strongly related pairs.
1S Split the data into stratified train and test sets and verify the class proportions.
1M Implement gradient descent for linear regression and plot the cost against iterations.
1M Train a logistic regression model and interpret two of its coefficients.
2M Use 5-fold cross-validation to choose k for a k-NN classifier.
2L Train a decision tree, a random forest and an SVM on the given data and compare them in a table.
2M Plot the ROC curve and compute the AUC for the given classifier.
2M Apply k-means to the given data and choose k using the silhouette score.
2M Apply PCA to the given data and train a classifier on the first two components.
2M Tune the hyperparameters of an SVM using grid search and report the best parameters.
2S Explain the confusion matrix of the given classifier and compute precision and recall.
3M Present your team's ML project and justify the final model.
3M Retrain your team's model with a change requested by the examiner and compare results.
3M Explain the error analysis your team carried out.
3L Explain how your team divided the work and kept the notebooks reproducible.
3M Run your team's pipeline on a held-out sample given by the examiner.
3M Discuss one source of bias in your team's dataset and how it affects the model.
3S Explain the success metric your team chose and why.
""",
viva="""
1 | Why must the test set not be used for preprocessing decisions?
1 | What is the difference between normalisation and standardisation?
1 | What does R-squared measure?
2 | What is overfitting and how does cross-validation help detect it?
2 | When is recall more important than precision?
2 | How does a random forest reduce variance?
""",
oel="""
2 | Problem framed as a clear supervised or unsupervised task
2 | Data preparation appropriate and free of leakage
2 | Models trained and tuned correctly
2 | Evaluation with suitable metrics and validation
2 | Interpretation of results and errors
2 | Explanation during evaluation
""",
proj="""
3 | Team organisation: roles clear and notebooks shared under version control
3 | Data pipeline: cleaning and feature engineering documented
3 | Modelling: at least three models compared fairly
3 | Evaluation: metrics, validation and error analysis
3 | Presentation: every member explains their part
3 | Responsible ML: limitations and bias discussed
""",
)

course('SEN352L',
clos="""
5 | Use browser developer tools, a code editor, package managers and version control to build and debug web applications. [P3 – Guided Response]
4 | Implement responsive front ends and RESTful back ends with authentication and database access for given requirements. [P4 – Mechanism]
6 | Work in a team to build, deploy and demonstrate a full-stack web application. [A3 – Value]
""",
weeks="""
1 | HTML5 structure and semantics :: Build a semantic page for a university department with header, nav, main and footer :: Validate the page with the W3C validator and fix the errors
1 | CSS layout :: Lay out a product gallery with Flexbox :: Build a responsive page layout with CSS Grid and media queries
1 | JavaScript basics and the DOM :: Add form validation with JavaScript and show inline error messages :: Build a to-do list that adds and removes items in the DOM
1 | Developer tools and debugging :: Use the browser debugger to fix the given script :: Use the network tab to inspect requests and response times
1 | Asynchronous JavaScript :: Fetch data from a public API and display it :: Handle loading and error states of the fetch request
2 | Front-end framework basics :: Create a React app with components and props :: Manage form state with hooks
2 | Routing and state :: Add client-side routing with three pages :: Share state between components using context
2 | Node.js and Express :: Build a REST API with GET and POST endpoints :: Add input validation and proper status codes
2 | Database access :: Connect the API to a database and implement CRUD :: Use parameterised queries to prevent SQL injection :: Add pagination and sorting parameters to the list endpoint
2 | Authentication :: Implement login with hashed passwords and JSON Web Tokens :: Protect an API route and test it with and without a token :: Add role-based access so that only administrators can delete records
2 | Testing and security :: Write API tests for the CRUD endpoints :: Fix the cross-site scripting vulnerability in the given page
3 | Team project: planning :: Define the team's application, user stories and API contract :: Set up the repository, branches and task board
3 | Team project: development :: Implement your assigned front-end and back-end features :: Integrate the features and fix integration bugs
3 | Team project: deployment and demonstration :: Deploy the application to a hosting service :: Demonstrate the deployed application and explain your features
""",
bp=LAB3,
exam="""
1S Build a semantic HTML page from the given wireframe.
1M Make the given page responsive for mobile and desktop using media queries.
1M Add client-side validation to the given registration form.
1M Use the browser debugger to fix the given script and explain the bug.
1S Lay out the given cards in a responsive grid using CSS Grid.
1M Fetch and display the given API's data in a table with a loading indicator.
1M Build a DOM-based counter with increment, decrement and reset buttons.
2M Build a REST endpoint that returns paginated results from the given table.
2L Implement CRUD endpoints for the given resource with validation and tests.
2M Implement JWT-based login and protect one route.
2M Build a React component that lists items from an API and filters them by search text.
2M Fix the SQL injection vulnerability in the given endpoint.
2M Add client-side routing to the given React application.
2S Return the correct HTTP status codes for the given error cases.
3M Demonstrate your team's deployed application and its main user flow.
3M Implement a small change requested by the examiner and redeploy it.
3M Explain your team's API contract and how front end and back end were integrated.
3L Explain how your team divided the work and handled integration problems.
3M Show your team's task board and commit history and explain your contribution.
3M Run your team's API tests and explain one failing case you fixed.
3S Explain how your team deployed the application.
""",
viva="""
1 | What is the difference between Flexbox and CSS Grid?
1 | Why should HTML be semantic?
1 | What is the difference between synchronous and asynchronous code?
2 | What makes an API RESTful?
2 | Why should passwords be hashed rather than encrypted?
2 | How does a parameterised query prevent SQL injection?
""",
oel="""
2 | Requirements analysed and features prioritised
2 | Front end responsive and accessible
2 | Back end correct with validation and error handling
2 | Security: authentication and input sanitisation in place
2 | Testing of the main flows
2 | Explanation of design choices
""",
proj="""
3 | Team process: user stories, task board and pull requests used throughout
3 | Front end: responsive, usable interface for the main user flows
3 | Back end: REST API with authentication and database access
3 | Deployment: application deployed and reachable
3 | Demonstration: every member explains their feature
3 | Documentation: README with setup steps and API description
""",
)

course('AIC361L',
clos="""
5 | Use deep learning frameworks, GPUs and experiment tracking to build, train and monitor neural networks. [P3 – Guided Response]
4 | Implement and tune feed-forward, convolutional and recurrent networks for given classification and sequence tasks. [P4 – Mechanism]
""",
weeks="""
1 | Tensors and automatic differentiation :: Create tensors and compute gradients of a simple function with autograd :: Move tensors to the GPU and compare matrix multiplication time
1 | Perceptron and MLP from scratch :: Implement a perceptron that learns the AND and OR functions :: Implement a two-layer network with backpropagation in NumPy for XOR
1 | Building models with the framework :: Build and train an MLP on the MNIST dataset :: Plot training and validation loss curves
1 | Optimisers and learning rates :: Compare SGD, momentum and Adam on the same model :: Use a learning-rate scheduler and compare convergence
1 | Regularisation :: Add dropout and weight decay and compare validation accuracy :: Apply early stopping based on validation loss
2 | Convolutional neural networks :: Build a CNN for CIFAR-10 and report test accuracy :: Visualise the filters of the first convolutional layer
2 | Batch normalisation and data augmentation :: Add batch normalisation to the CNN and compare training speed :: Add random crops and flips and compare overfitting
2 | Transfer learning :: Fine-tune a pretrained ResNet on a small flower dataset :: Compare training from scratch with fine-tuning
2 | Recurrent networks :: Build an RNN for character-level text generation :: Train an LSTM for sentiment classification of movie reviews
2 | Sequence models with attention :: Add an attention layer to the sentiment model :: Visualise attention weights for three reviews
2 | Autoencoders :: Build an autoencoder for MNIST and visualise reconstructions :: Use the autoencoder's latent space to detect anomalies
2 | Experiment tracking :: Log hyperparameters and metrics of five runs with an experiment tracker :: Select the best run and reproduce it
2 | Model saving and inference :: Save and reload a trained model and run inference on new images :: Export the model and measure inference time on CPU
2 | Mini-project: tuning a model :: Tune a CNN on the given dataset to reach the target accuracy :: Report the tuning history and the final configuration
""",
bp="LP1:1 LP2:1 LP3:2 LP4:2 LP5:2 LP6:2 LR1:1 LR2:1 LR3:2 LR4:2 OEL1:2 P1:2 V1:1,2 M1:1,2 F1:1,2",
exam="""
1S Compute the gradient of the given function with autograd and verify it by hand.
1M Implement a two-layer network with backpropagation in NumPy for the given data.
1M Train an MLP on the given dataset and plot the loss curves.
1M Compare two optimisers on the given model and report the final validation accuracy.
1S Move a model and a batch of data to the GPU and run a forward pass.
1M Add dropout to the given model and show its effect on overfitting.
1M Implement early stopping for the given training loop.
1M Explain the shapes of the tensors at each layer of the given MLP and run it on a dummy batch.
1M Implement a custom training loop with gradient accumulation for the given model.
1S Initialise the weights of the given network with He initialisation and explain why it suits ReLU.
2M Build a CNN for the given image dataset and report the test accuracy.
2L Fine-tune a pretrained CNN on the given small dataset and compare with training from scratch.
2M Train an LSTM classifier for the given text dataset.
2M Add data augmentation to the given CNN and compare the validation accuracy.
2M Build an autoencoder and show five reconstructions.
2M Add batch normalisation to the given network and compare the training curves.
2M Save, reload and run inference with a trained model on the given images.
2S Visualise the feature maps of the first convolutional layer for one image.
2M Use an experiment tracker to compare three learning rates and report the best.
2M Diagnose why the given network is not learning and fix it.
""",
viva="""
1 | What does backpropagation compute?
1 | Why is a non-linear activation function needed?
1 | What is the difference between SGD and Adam?
2 | Why do convolutional layers need fewer parameters than dense layers on images?
2 | What problem do LSTMs solve compared with simple RNNs?
2 | Why does transfer learning work with small datasets?
""",
oel="""
2 | Task analysed and a suitable architecture proposed
2 | Data pipeline correct with appropriate augmentation
2 | Training carried out with sound validation
2 | Hyperparameters tuned and runs tracked
2 | Results interpreted with error analysis
2 | Explanation during evaluation
""",
proj="""
2 | Model reaches the target accuracy on the held-out set
2 | Systematic tuning with tracked experiments
2 | Reproducible code and saved model
2 | Error analysis of misclassified examples
2 | Demonstration of inference on new data
2 | Report on architecture, tuning and limitations
""",
)

course('AIC362L',
clos="""
5 | Use OpenCV, image-processing libraries and annotation tools to load, process and label images and video. [P3 – Guided Response]
4 | Implement image filtering, feature extraction, detection and segmentation pipelines for given vision tasks. [P4 – Mechanism]
""",
weeks="""
1 | Images as arrays :: Load an image, convert it to grayscale and plot its histogram :: Crop, resize and rotate an image and save the results
1 | Point operations and histogram equalisation :: Apply contrast stretching and gamma correction :: Equalise a low-contrast image and compare histograms
1 | Spatial filtering :: Apply mean, Gaussian and median filters to a noisy image :: Sharpen an image with the Laplacian
1 | Edge detection :: Detect edges with Sobel and Canny and compare :: Tune Canny thresholds for the given images
1 | Image annotation :: Annotate twenty images with bounding boxes using an annotation tool :: Export the annotations and load them in Python
2 | Morphological operations :: Clean a binary image with opening and closing :: Count coins in an image using thresholding and connected components
2 | Feature detection and matching :: Detect ORB keypoints and match them between two images :: Stitch two overlapping images into a panorama
2 | Geometric transformations :: Correct the perspective of a photographed document :: Estimate a homography and warp an image
2 | Segmentation :: Segment an image with k-means colour clustering :: Use watershed to separate touching objects
2 | Video processing :: Read a video and detect moving objects with background subtraction :: Track an object across frames with optical flow
2 | Face detection :: Detect faces with a Haar cascade :: Compare Haar detection with a DNN-based detector
2 | Object detection with deep learning :: Run a pretrained detector on street images and draw the boxes :: Evaluate detections against ground truth using IoU
2 | Image classification with CNNs :: Fine-tune a CNN on a small image dataset :: Visualise class activation maps for correct and wrong predictions
2 | Mini-project: vision pipeline :: Build the vision pipeline specified in the mini-project brief :: Evaluate the pipeline and report its failure cases
""",
bp="LP1:1 LP2:1 LP3:2 LP4:2 LP5:2 LP6:2 LR1:1 LR2:1 LR3:2 LR4:2 OEL1:2 P1:2 V1:1,2 M1:1,2 F1:1,2",
exam="""
1S Load the given image and display its histogram for each colour channel.
1M Remove the salt-and-pepper noise from the given image and justify the filter chosen.
1M Detect edges in the given image with Canny and tune the thresholds.
1M Equalise the histogram of the given low-contrast image and compare the results.
1S Resize, rotate and crop the given image as specified.
1M Annotate the given images with bounding boxes and export them in the required format.
1M Apply gamma correction to brighten the given dark image.
1M Convert the given image to HSV and isolate the red objects with a colour threshold.
1M Correct the uneven illumination of the given document image before thresholding.
1S Explain the effect of kernel size on Gaussian blurring using the given image.
2M Count the objects in the given binary image using morphology and connected components.
2L Stitch the two given images into a panorama using feature matching and a homography.
2M Correct the perspective of the given document photograph.
2M Segment the given image using k-means and report the number of clusters chosen.
2M Detect moving objects in the given video with background subtraction.
2M Detect faces in the given images and report the detection count.
2M Run a pretrained detector on the given images and compute IoU with the ground truth.
2S Track the given object across the video frames with optical flow.
2M Fine-tune a CNN on the given image set and report the test accuracy.
2M Separate the touching cells in the given image using the watershed algorithm.
""",
viva="""
1 | Why is a median filter better than a mean filter for salt-and-pepper noise?
1 | What does histogram equalisation do to an image?
1 | What do the two thresholds of the Canny detector control?
2 | Why are ORB features invariant to rotation?
2 | What does a homography represent?
2 | What does IoU measure in object detection?
""",
oel="""
2 | Vision problem analysed and the pipeline designed
2 | Appropriate preprocessing and feature choices
2 | Correct implementation with clear code
2 | Quantitative evaluation of the pipeline
2 | Failure cases identified and discussed
2 | Explanation during evaluation
""",
proj="""
2 | Pipeline meets the mini-project specification on the test images
2 | Evaluation with appropriate metrics
2 | Robustness to changes in lighting and scale
2 | Clean, documented code
2 | Demonstration on new images or video
2 | Report on design, results and limitations
""",
)

course('SEN363L',
clos="""
5 | Use test management, unit, UI and performance testing tools to plan, execute and report tests. [P3 – Guided Response]
4 | Implement black-box, white-box, automated UI and API tests for given software and report defects. [P4 – Mechanism]
6 | Work in a team to plan, execute and report the testing of a real application. [A3 – Value]
""",
weeks="""
1 | Test management tools :: Create a test plan and ten test cases for a login feature in the test management tool :: Log a defect with steps to reproduce, severity and screenshot
1 | Black-box techniques: equivalence partitioning and boundaries :: Design equivalence classes and boundary tests for an age field :: Execute the tests and record actual results
1 | Decision tables and state transitions :: Build a decision table for a loan eligibility rule and derive tests :: Derive test cases from the state diagram of an ATM
1 | Unit testing :: Write unit tests for a date utility class :: Use parameterised tests for the given validation rules
1 | Code coverage :: Measure statement and branch coverage of the given tests :: Add tests to cover the remaining branches
2 | White-box testing :: Draw the control flow graph of the given method and compute cyclomatic complexity :: Derive basis-path test cases and run them
2 | Mocking and test doubles :: Test a payment service with a mocked gateway :: Use a stub to simulate a slow external service
2 | UI test automation :: Automate the login and search flows with Selenium :: Use the page object pattern to organise the UI tests :: Add explicit waits to make the UI tests reliable on a slow page
2 | API testing :: Test the given REST API with Postman for status codes and response bodies :: Automate the API tests and run them from the command line
2 | Performance testing :: Run a load test on the given web application with JMeter :: Analyse response times and identify the bottleneck :: Run a stress test to find the number of users at which errors begin
2 | Test automation in CI :: Run the automated tests in a CI pipeline on every push :: Generate and publish a test report
3 | Team project: test planning :: Write the team's test plan for the chosen application :: Assign test areas to team members
3 | Team project: test execution :: Execute manual and automated tests and log defects :: Review the defects logged by teammates for clarity
3 | Team project: test report :: Present the test summary report :: Explain the defects you found and the tests you automated
""",
bp=LAB3,
exam="""
1S Write five test cases for the given password field using boundary value analysis.
1M Design equivalence partitions and test cases for the given discount rule.
1M Build a decision table for the given business rule and derive the test cases.
1M Log the defect you observe in the given application with full reproduction steps.
1S Explain the difference between severity and priority for the given defect.
1M Write unit tests for the given class and report the coverage achieved.
1M Derive test cases from the given state transition diagram.
2M Draw the control flow graph of the given method and derive basis-path tests.
2L Automate the given user flow with Selenium using the page object pattern.
2M Test the given API endpoints with Postman and automate the checks.
2M Use a mock to test the given class that depends on an email service.
2M Run a load test with 100 virtual users and report the 90th-percentile response time.
2M Add the given automated tests to a CI pipeline and show the report.
2S Compute the cyclomatic complexity of the given function.
3M Present your team's test summary report and the major defects found.
3M Automate one additional test case for your team's application as requested.
3M Explain how your team prioritised the areas to test.
3L Explain how your team divided the testing work and reviewed each other's defect reports.
3M Show the traceability between your team's requirements and test cases.
3M Re-test a defect your team reported and update its status.
3S Explain one lesson your team learned from the testing project.
""",
viva="""
1 | What is the difference between verification and validation?
1 | Why are boundary values a common source of defects?
1 | What should a good defect report contain?
2 | What does branch coverage measure that statement coverage does not?
2 | Why is the page object pattern useful in UI automation?
2 | What is the difference between load testing and stress testing?
""",
oel="""
2 | Test objectives and scope defined for the open-ended task
2 | Suitable test design techniques applied
2 | Tests executed and results recorded accurately
2 | Defects reported clearly with evidence
2 | Automation used where it adds value
2 | Explanation during evaluation
""",
proj="""
3 | Test plan with scope, approach, schedule and roles
3 | Test design: techniques applied and traceability to requirements
3 | Execution: manual and automated tests run with recorded results
3 | Defect reporting: clear, reproducible defect reports
3 | Team coordination: work divided and reviewed among members
3 | Test summary report presented by all members
""",
)
