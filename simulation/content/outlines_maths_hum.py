"""Mathematics, writing, management and general-education courses after the first year."""
from ._dsl import course

T2 = "A1:1 A2:2 A3:3,4 Q1:1 Q2:2 Q3:3 Q4:4 M1:1,2 F1:1,2,3,4"
T3 = "A1:1 A2:2,3 Q1:1 Q2:2 Q3:3 PR1:4 CPt1:4 M1:1,2 F1:1,2,3,4"

course('MTE212',
clos="""
1 | Describe data using measures of central tendency and dispersion and appropriate graphical summaries. [C2 – Understand]
2 | Apply the rules of probability, conditional probability and Bayes' theorem to solve problems. [C3 – Apply]
2 | Apply discrete and continuous probability distributions, including binomial, Poisson and normal, to model random phenomena. [C3 – Apply]
3 | Analyze data using sampling distributions, confidence intervals, hypothesis tests and simple linear regression. [C4 – Analyze]
""",
weeks="""
1 | Types of data, frequency distributions and graphs
1 | Measures of central tendency
1 | Measures of dispersion, skewness and box plots
2 | Sample spaces, events and counting techniques
2 | Axioms of probability and addition and multiplication rules
2 | Conditional probability, independence and Bayes' theorem
3 | Random variables, expectation and variance
3 | Binomial and Poisson distributions
3 | Continuous random variables and the uniform and exponential distributions
3 | The normal distribution and the normal approximation
4 | Sampling distributions and the central limit theorem
4 | Confidence intervals for means and proportions
4 | Hypothesis testing: z and t tests
4 | Chi-square test of independence
4 | Correlation and simple linear regression
4 | Applications of statistics in computing
""",
bp=T2,
bank="""
1S Find the mean, median and mode of the data 12, 15, 11, 15, 18, 20, 15, 13.
1M Construct a frequency distribution with five classes for the given 40 response times and draw its histogram.
1M Find the variance and standard deviation of the given grouped data.
1S Draw a box plot for the given data and identify any outliers.
1M Compute the coefficient of variation for two machines' output and say which is more consistent.
1S State when the median is a better measure of centre than the mean.
1M Find the quartiles and interquartile range of the given marks.
1M Find the weighted mean of the given course grades using credit hours as weights.
1S Classify the given variables as qualitative or quantitative and discrete or continuous.
1M Compute Pearson's coefficient of skewness for the given data and interpret it.
1L Summarise the given dataset of 30 server response times with a table, a histogram and appropriate statistics.
1M Draw a stem-and-leaf plot for the given marks and comment on its shape.
1S Explain why the standard deviation is preferred to the range as a measure of spread.
1M Find the mean and standard deviation of the given frequency table of daily website visits.
1M Compare the two given data sets using their means and standard deviations.
2S A die is rolled twice. Find the probability that the sum is 8.
2M Find the probability that a 5-card hand contains exactly two aces.
2M In a class, 60% study programming and 40% study statistics; 25% study both. Find the probability a student studies neither.
2M A test for a disease is 95% sensitive and 90% specific; prevalence is 2%. Find the probability of disease given a positive test.
2S State the conditions under which two events are independent.
2M Two machines produce 60% and 40% of items with defect rates 2% and 3%. Find the probability a defective item came from machine one.
2M Find the probability that at least two of five people share the same birth month.
2S How many ways can a password of 4 distinct digits be chosen?
2M Show whether the events "even number" and "number greater than 3" are independent when a die is rolled.
2M A spam filter flags 90% of spam and 2% of genuine mail; 30% of mail is spam. Find the probability a flagged email is spam.
2L Draw a tree diagram for drawing two balls without replacement from a bag of 5 red and 3 blue balls and find all probabilities.
2M Three components work independently with reliabilities 0.9, 0.95 and 0.8. Find the reliability of the series and parallel systems.
2S Explain the difference between mutually exclusive and independent events.
2M Find P(A union B) if P(A) = 0.5, P(B) = 0.4 and P(A given B) = 0.3.
2M A bag has 4 defective and 16 good chips. Two are drawn. Find the probability both are good.
3M Find the mean and variance of the random variable with the given probability distribution.
3M A server receives on average 4 requests per second. Find the probability of more than 6 requests in a second.
3M 10% of components are defective. Find the probability that a sample of 12 has at most one defective.
3M Exam marks are normal with mean 65 and SD 10. Find the percentage of students scoring above 80.
3M Find the probability that a bulb with exponential lifetime of mean 1000 hours lasts more than 1500 hours.
3S State the mean and variance of a binomial distribution.
3M Use the normal approximation to find the probability of more than 60 heads in 100 tosses.
3L Packet sizes are normal with mean 500 bytes and SD 60. Find the size exceeded by only 5% of packets.
3S Explain the difference between a discrete and a continuous random variable.
3M Find the expected number of defective chips and its standard deviation in a batch of 200 with defect rate 3%.
3M Find c so that f(x) = cx^2 on [0, 3] is a valid density and find P(X < 2).
4M A sample of 36 has mean 52 and the population SD is 6. Construct a 95% confidence interval for the mean.
4M Test at the 5% level whether a new algorithm's mean run time of 98 ms differs from 100 ms (n = 25, s = 5).
4M Find the 95% confidence interval for the proportion of students who own laptops if 168 of 240 do.
4M Use the chi-square test to decide whether program and preferred elective are independent from the given table.
4L Fit a regression line to the given data of study hours and marks, interpret the slope and predict marks for 8 hours.
4M Compute and interpret the correlation coefficient for the given data.
4S State the central limit theorem.
4M Explain type I and type II errors in the context of testing a new spam filter.
4M Find the sample size needed to estimate a mean within 2 units with 95% confidence if the SD is 10.
4M Test whether two sections' mean marks differ, using the given summary statistics.
4S Explain what a p-value of 0.03 means in a hypothesis test.
""",
)

course('MTE213',
clos="""
2 | Solve systems of linear equations using Gaussian elimination, matrix operations, inverses and determinants. [C3 – Apply]
1 | Describe vector spaces, subspaces, linear independence, basis and dimension. [C2 – Understand]
3 | Analyze linear transformations through their matrices, kernels, ranges, eigenvalues and diagonalisation. [C4 – Analyze]
2 | Apply orthogonality, the Gram-Schmidt process and least squares to problems in computing and data analysis. [C3 – Apply]
""",
weeks="""
1 | Systems of linear equations and Gaussian elimination
1 | Gauss-Jordan elimination and row echelon form
1 | Matrix operations and matrix inverses
1 | Determinants and their properties, Cramer's rule
2 | Vectors in R^n and vector spaces
2 | Subspaces, span and linear independence
2 | Basis, dimension and coordinates
2 | Row space, column space, null space and rank
3 | Linear transformations and their matrices
3 | Kernel and range of a linear transformation
3 | Eigenvalues and eigenvectors
3 | Diagonalisation and powers of matrices
4 | Inner products, norms and orthogonality
4 | Orthogonal projections and the Gram-Schmidt process
4 | Least squares approximation
4 | Applications: computer graphics, PageRank and PCA
""",
bp=T2,
bank="""
1S Solve x + y + z = 6, 2x - y + z = 3, x + 2y - z = 2 using Gaussian elimination.
1M Reduce the given 3x4 augmented matrix to reduced row echelon form and describe the solution set.
1M Find the inverse of the given 3x3 matrix using row operations.
1S Find the determinant of the given 3x3 matrix by cofactor expansion.
1M Use Cramer's rule to solve the given 3x3 system.
1M Determine the values of k for which the given system has no solution, one solution or infinitely many.
1S Compute AB and BA for the given 2x3 and 3x2 matrices.
1M Show that (AB)^-1 = B^-1 A^-1 for the given invertible matrices.
1M Use row operations to evaluate the determinant of the given 4x4 matrix.
1S State three properties of determinants.
1M Balance the given chemical equation by setting up and solving a linear system.
1L Solve the given network-flow problem by setting up a linear system and finding the general solution.
1M Write the given system in matrix form and solve it using the inverse matrix.
1S Determine whether the given matrix is invertible using its determinant.
1M Find the LU decomposition of the given 3x3 matrix.
2S Determine whether the set of vectors (1, 2), (3, 6) is linearly independent.
2M Show that the set of 2x2 symmetric matrices is a subspace of the space of 2x2 matrices.
2M Determine whether (1, 0, 1), (0, 1, 1), (1, 1, 0) form a basis of R^3.
2M Find a basis for and the dimension of the null space of the given matrix.
2M Find the rank of the given matrix and a basis for its column space.
2S Define span and give an example of two vectors that span R^2.
2M Find the coordinates of v = (5, 3) relative to the basis (1, 1), (1, -1).
2M Determine whether the set of polynomials of degree at most 2 with p(0) = 0 is a subspace.
2S State the rank-nullity theorem.
2M Find a basis for the row space of the given matrix.
2L Determine whether the given four vectors in R^4 are linearly independent and, if not, find a dependence relation.
2M Explain why the set of vectors (x, y) with x + y = 1 is not a subspace of R^2.
2M Find the dimension of the subspace spanned by the given vectors.
2M Find the change-of-basis matrix between the two given bases of R^2.
3M Find the standard matrix of the transformation that rotates vectors in R^2 by 45 degrees.
3M Find the kernel and range of the given linear transformation from R^3 to R^2.
3M Find the eigenvalues and eigenvectors of the given 2x2 matrix.
3M Diagonalise the given 3x3 matrix, if possible, and find P and D.
3M Use diagonalisation to compute A^10 for the given matrix.
3S Determine whether T(x, y) = (x + 1, y) is a linear transformation.
3L Find the eigenvalues and eigenvectors of the given 3x3 matrix and determine whether it is diagonalisable.
3M Find the matrix of the reflection in the line y = x and verify it on a sample vector.
3M Show that similar matrices have the same eigenvalues.
3M Determine whether the given transformation is one-to-one and onto.
3S State the characteristic equation of a 2x2 matrix in terms of its trace and determinant.
4S Find the length of v = (1, 2, 2) and a unit vector in its direction.
4M Find the projection of u = (1, 2, 3) onto v = (1, 1, 0).
4M Apply the Gram-Schmidt process to (1, 1, 0), (1, 0, 1), (0, 1, 1).
4M Find the least-squares line for the points (0, 1), (1, 3), (2, 4), (3, 4).
4M Find the orthogonal complement of the span of (1, 2, -1).
4L Use least squares to fit a quadratic to the given five data points and compute the residual error.
4M Explain how eigenvectors of a covariance matrix are used in principal component analysis.
4M Show that the given matrix is orthogonal and interpret its action geometrically.
4M Compute the PageRank vector of the given three-page web graph by solving the eigenvector equation.
4S State the Cauchy-Schwarz inequality.
4M Use a homogeneous transformation matrix to translate and then rotate the given 2D point.
""",
)

course('MTE221',
clos="""
7 | Apply the principles of clear, concise and audience-centred writing to emails, memos and business letters. [C3 – Apply]
7 | Write technical documents such as instructions, proposals and reports with appropriate structure, visuals and style. [C3 – Apply]
10 | Gather, evaluate and cite information independently to prepare a recommendation or feasibility report. [C5 – Evaluate]
6 | Collaborate in a team to plan, write and present a technical proposal. [A3 – Value]
""",
weeks="""
1 | Principles of technical and business communication
1 | Audience analysis, purpose and plain language
1 | Professional emails and memos
1 | Business letters: request, response, complaint and adjustment
2 | Writing instructions and procedures
2 | Document design and use of visuals
2 | Proposals: solicited and unsolicited
2 | Progress and incident reports
3 | Researching and evaluating information sources
3 | Recommendation and feasibility reports
3 | Executive summaries, abstracts and citations
3 | Job application documents: CV and cover letter
4 | Collaborative writing and document review
4 | Meetings: agendas and minutes
4 | Presenting technical information
4 | Team proposal presentations
""",
bp=T3,
bank="""
1S Rewrite the given wordy sentences in plain, concise English.
1M Write a professional email to a client confirming the date and agenda of a project meeting.
1M Write a memo announcing a new IT security policy to all staff.
1M Write a request letter to a supplier asking for a quotation for 20 laptops.
1S Identify three problems in the given email and suggest improvements.
1M Write a complaint letter to an internet service provider about repeated outages.
1M Write an adjustment letter responding to a customer's complaint about a delayed delivery.
1S Explain the difference between a memo and an email in workplace use.
1M Analyse the audience of the given technical document and suggest changes for a non-technical reader.
1M Write a bad-news letter declining a vendor's proposal while keeping the relationship.
1L Write an email to a project manager reporting a missed milestone, explaining the cause and the recovery plan.
1S Rewrite the given passive, impersonal paragraph in a direct, reader-friendly style.
1M Write a follow-up email after a job interview.
1M Write a letter to a bank requesting the correction of an error in your statement.
1M Explain the "you-attitude" and rewrite the given message to apply it.
2M Write step-by-step instructions for setting up two-factor authentication on an email account.
2M Write the introduction and scope section of a proposal to digitise the department's library.
2M Write a progress report on a software project that is halfway through its schedule.
2M Write an incident report on a server outage that lasted three hours.
2M Choose suitable visuals for the given data and explain how each supports the report.
2S List the main parts of a formal proposal.
2L Write a short unsolicited proposal to introduce an online appointment system at a local clinic.
2M Revise the given instructions to add warnings, numbered steps and a troubleshooting section.
2M Design the layout of a one-page user guide for the given mobile app feature.
2S Explain the purpose of an executive summary.
2M Write the methodology section of a proposal for a student attendance app.
2M Convert the given paragraph of procedure into a numbered list of clear instructions.
3M Evaluate the reliability of the three given sources for a report on cloud adoption in Pakistan.
3M Write an executive summary for the given recommendation report.
3M Write the recommendations section of a feasibility report on moving the department's servers to the cloud.
3M Prepare an APA reference list for the given sources.
3L Write a short recommendation report comparing two learning management systems for the university.
3M Write a CV for a final-year computing student applying for a graduate trainee role.
3M Write a cover letter for the advertised software developer position.
3M Write the criteria and comparison table for a feasibility report on solar power for the campus.
3S Explain the difference between primary and secondary research.
3M Write an abstract of 150 words for the given technical report.
4M Explain how your team would divide and review sections of a collaborative proposal.
4M Write the agenda and minutes of a team meeting planning a technical proposal.
4L Describe a team writing process for a 20-page proposal and how you would resolve disagreements over content.
4M Explain how to prepare and rehearse a team presentation of a technical proposal.
4M Write a peer-review comment sheet for a teammate's section of a report.
""",
pres="""
4 | Proposal content: clear problem, solution, plan and budget
4 | Team coordination: smooth transitions and balanced contribution by every member
4 | Visual aids: clear slides and well-designed charts
4 | Delivery: clarity, pace, confidence and eye contact
4 | Questions: accurate and confident responses from the team
""",
part="""
4 | Class participation: contribution to peer review and collaborative writing workshops
4 | Class participation: active role in team meetings and document reviews
4 | Class participation: preparation and constructive feedback in class activities
""",
)

course('GER261',
clos="""
8 | Explain the functions of management and the influence of the organisational environment, culture and social responsibility. [C2 – Understand]
10 | Apply planning and decision-making techniques, such as SWOT analysis and SMART objectives, to organisational and personal goals. [C3 – Apply]
6 | Analyze organising, leadership, motivation and team dynamics in given organisational case studies. [C4 – Analyze]
7 | Present a management case analysis clearly and persuasively as part of a team. [A2 – Respond]
""",
weeks="""
1 | Introduction to management: managers, functions and roles
1 | Evolution of management thought
1 | The organisational environment and culture
1 | Social responsibility and managerial ethics
2 | Planning: types of plans and goal setting
2 | Strategic management and SWOT analysis
2 | Decision making: process, styles and biases
3 | Organising: structure, departmentalisation and span of control
3 | Human resource management basics
3 | Motivation theories: Maslow, Herzberg and expectancy theory
3 | Leadership styles and theories
3 | Teams and group dynamics
3 | Communication in organisations
4 | Controlling: process and tools
4 | Managing change and innovation
4 | Case presentations by student teams
""",
bp=T3,
bank="""
1S Name the four functions of management and give an example of each.
1M Explain Mintzberg's managerial roles with examples from a software company.
1M Compare the classical and behavioural approaches to management.
1M Explain how organisational culture affects employee behaviour, with an example.
1S Define corporate social responsibility.
1M Discuss the external environment factors that affect a telecom company in Pakistan.
1M Explain the difference between efficiency and effectiveness with an example.
1S State three contributions of Frederick Taylor's scientific management.
1M Discuss whether a business's only responsibility is to make profit.
1L Analyse the culture of a well-known Pakistani company and its effect on performance.
1M Explain the three levels of management and the skills each needs.
1S What is the difference between the general and the specific environment?
1M Explain the Hawthorne studies and their significance for management.
1M Discuss two ethical dilemmas a manager in an IT firm might face.
1M Explain the systems approach to management.
2M Write three SMART objectives for a university student society.
2M Carry out a SWOT analysis of a local food delivery startup.
2M Explain the steps of the rational decision-making process with an example.
2S Distinguish between strategic, tactical and operational plans.
2M Explain two common decision-making biases and how managers can avoid them.
2M Write a one-year plan with objectives and actions for improving a campus library.
2L Apply SWOT analysis to a software house planning to expand into the Middle East and recommend a strategy.
2M Compare programmed and non-programmed decisions with examples.
2S What is management by objectives?
2M Explain the use of a decision tree for choosing between two projects.
2M Apply Porter's generic strategies to a ride-hailing company.
2M Develop a personal study plan using SMART goals for one semester.
3M Compare functional and matrix organisational structures for a software company.
3M Apply Herzberg's two-factor theory to explain low motivation in the given case.
3M Analyse the leadership style of the manager in the given case and suggest improvements.
3M Explain the stages of team development and the role of a leader at each stage.
3M Analyse the causes of conflict in the given project team and recommend solutions.
3S Explain the difference between a group and a team.
3L Analyse the given case of a failing project team using motivation and leadership theories, and recommend actions.
3M Explain how span of control affects the structure of an organisation.
3M Discuss the advantages and disadvantages of remote teams for a software company.
3M Explain expectancy theory and how a manager can use it to motivate developers.
4M Explain how you would structure a team presentation of a management case analysis.
4M Discuss how a team should prepare for questions after presenting a case analysis.
4L Write the executive summary your team would present for the given management case.
4M Explain how a team presenter can make a case analysis persuasive to senior managers.
4M Describe the roles you would assign in a four-person case presentation and why.
""",
pres="""
4 | Case analysis: problem identified and analysed with relevant theory
4 | Recommendations: practical, justified and clearly linked to the analysis
4 | Team delivery: balanced participation and smooth transitions
4 | Visual aids and time management
4 | Questions: clear and well-reasoned answers
""",
part="""
4 | Class participation: contribution to case discussions and group activities
4 | Class participation: preparation of assigned cases and constructive questions
4 | Class participation: engagement in role plays and team exercises
""",
)

course('CSC311',
clos="""
8 | Explain core marketing concepts, the marketing environment and the social and ethical responsibilities of marketers. [C2 – Understand]
10 | Apply market research, segmentation, targeting and positioning to identify opportunities for a product or service. [C3 – Apply]
10 | Analyze the product, pricing, distribution and digital promotion strategies of technology firms using current case studies. [C4 – Analyze]
7 | Present a marketing plan for a product or service clearly and persuasively. [A2 – Respond]
""",
weeks="""
1 | What is marketing: needs, wants, demand and value
1 | The marketing environment
1 | Marketing ethics and social responsibility
2 | Consumer and business buyer behaviour
2 | Marketing research and information
2 | Segmentation, targeting and positioning
2 | Building customer value and relationships
3 | Product and branding decisions
3 | New product development and the product life cycle
3 | Pricing strategies
3 | Marketing channels and distribution
3 | Integrated marketing communications
3 | Digital and social media marketing
3 | Marketing technology products and services
4 | Writing a marketing plan
4 | Marketing plan presentations
""",
bp=T3,
bank="""
1S Define marketing and explain the difference between needs, wants and demand.
1M Explain the marketing concept and how it differs from the selling concept.
1M Describe the micro-environment factors that affect a mobile phone company in Pakistan.
1M Explain how economic and technological forces in the macro-environment affect e-commerce in Pakistan.
1S What is meant by customer value?
1M Discuss two examples of unethical marketing practices and their effect on consumers.
1M Explain the concept of sustainable marketing with an example.
1S List the four Ps of the marketing mix.
1M Explain why consumer protection laws matter for online sellers.
1L Discuss the social responsibilities of a company that markets apps to children.
1M Explain customer relationship management and its benefits.
1S What is a marketing myopia?
1M Explain the role of marketing in a non-profit organisation.
1M Discuss the ethical issues in collecting customer data for targeted advertising.
1M Describe the demographic trends in Pakistan that marketers should consider.
2M Segment the market for laptops using demographic, geographic and behavioural variables.
2M Design a short questionnaire to research students' preferences for a food delivery app.
2M Choose a target segment for a coding bootcamp and justify your choice.
2M Write a positioning statement for a new budget smartphone.
2S Explain the difference between primary and secondary data in marketing research.
2M Explain the stages of the consumer buying decision process for buying a laptop.
2L Analyse the given survey data on online shopping habits and identify two market opportunities.
2M Draw a perceptual map for four ride-hailing services and interpret it.
2M Compare business buyer behaviour with consumer buyer behaviour for software products.
2S What is a target market?
2M Explain how a company can use web analytics as a market research tool.
2M Identify the segments a cloud storage provider could target and how its message would differ.
3M Explain the stages of the product life cycle and the marketing strategy at each stage for a mobile app.
3M Compare penetration pricing and skimming pricing for a new gaming console.
3M Analyse the freemium pricing model used by software companies.
3M Analyse the distribution channels used by a SaaS company and a hardware company.
3M Evaluate the social media marketing strategy of a Pakistani e-commerce company.
3M Explain brand equity and how a technology brand can build it.
3L Analyse the marketing mix of a popular ride-hailing app in Pakistan and recommend two improvements.
3S Define search engine optimisation.
3M Discuss the advantages and risks of influencer marketing.
3M Explain the stages of new product development for a fintech app.
4M Outline the sections of a marketing plan for a new mobile app.
4M Explain how you would present a marketing plan to potential investors.
4L Prepare the outline of a marketing plan presentation for a university's new online degree.
4M Describe the visual aids you would use to present market research findings.
4M Explain how to answer an investor's question about why your target segment will pay for your product.
""",
pres="""
4 | Marketing plan: clear situation analysis, objectives, strategy and budget
4 | Use of research: evidence supports the chosen segment and positioning
4 | Delivery: clarity, confidence and engagement with the audience
4 | Visual aids: professional, readable slides
4 | Questions: convincing answers to questions about the plan
""",
part="""
4 | Class participation: contribution to case discussions on current marketing campaigns
4 | Class participation: preparation of readings and active involvement in class activities
4 | Class participation: thoughtful questions and constructive feedback to peers
""",
)

course('GER462',
clos="""
8 | Explain entrepreneurship, innovation and the startup ecosystem in Pakistan, including legal and social considerations. [C2 – Understand]
10 | Apply opportunity identification, customer discovery and the lean canvas to develop a technology venture idea. [C3 – Apply]
10 | Analyze business models, unit economics and funding options for technology ventures. [C4 – Analyze]
6 | Pitch a team venture to a panel, demonstrating effective teamwork and coordination. [A4 – Organize]
""",
weeks="""
1 | Entrepreneurship and the entrepreneurial mindset
1 | Innovation and types of innovation
1 | The startup ecosystem in Pakistan: incubators, accelerators and funding
1 | Legal forms of business, registration and intellectual property
2 | Opportunity identification and idea generation
2 | Customer discovery and problem validation
2 | Lean canvas and value proposition design
2 | Minimum viable product and experimentation
3 | Business models for technology ventures
3 | Market sizing and competitive analysis
3 | Unit economics and financial projections
3 | Funding options: bootstrapping, angels, venture capital and grants
3 | Growth, scaling and exit strategies
4 | Building and managing a founding team
4 | Pitching and storytelling
4 | Team pitch day
""",
bp=T3,
bank="""
1S Define entrepreneurship and technopreneurship.
1M Explain three characteristics of successful entrepreneurs with examples from Pakistan.
1M Compare incremental, radical and disruptive innovation with examples.
1M Describe the role of incubators and accelerators in Pakistan's startup ecosystem.
1S List the legal forms of business that can be registered in Pakistan.
1M Explain how a startup can protect its software and brand through intellectual property.
1M Discuss the social and environmental responsibilities of a technology startup.
1S What is the role of the Securities and Exchange Commission of Pakistan for startups?
1M Explain why many startups fail in their first three years.
1L Discuss how government policy can help or hinder technology startups in Pakistan.
1M Explain the difference between a small business and a startup.
1S What is an incubator?
1M Explain the importance of ethics when a startup collects user data.
1M Describe the contribution of the IT sector to Pakistan's exports.
1M Explain why intellectual property agreements are needed between co-founders.
2M Identify a problem faced by university students and propose a technology solution.
2M Prepare five customer interview questions to validate a problem without leading the customer.
2M Fill in a lean canvas for a mobile app that connects tutors with school students.
2M Write a value proposition statement for a farmer-advisory app.
2S Explain what a minimum viable product is.
2M Design a simple experiment to test whether customers will pay for a premium feature.
2L Develop a lean canvas and a customer discovery plan for a venture idea of your choice.
2M Explain the difference between a problem worth solving and a nice-to-have idea.
2M Describe three sources of startup ideas with examples.
2S What is customer discovery?
2M Explain how a startup should pivot after customer interviews reject its main assumption.
2M Map the customer journey for buying a used car online and identify a pain point.
3M Compare subscription, freemium and marketplace business models.
3M Estimate the total, serviceable and obtainable market for an online tutoring platform in Pakistan.
3M Calculate the customer lifetime value and acquisition cost for the given data and comment.
3M Compare angel investment and venture capital for an early-stage startup.
3M Prepare a simple break-even analysis for the given startup data.
3M Analyse the competition of a food delivery startup using a competitor matrix.
3L Analyse the business model and funding history of a Pakistani technology startup and assess its sustainability.
3S What is burn rate?
3M Explain the difference between equity and debt financing.
3M Prepare a three-year revenue projection for the given subscription business.
4M Explain how a founding team should divide roles and responsibilities.
4M Describe the structure of an effective five-minute investor pitch.
4L Explain how your team would prepare and rehearse a pitch, and how you would handle a weak team member.
4M Discuss how co-founders can resolve disagreements about the direction of the startup.
4M Explain how a team should answer tough investor questions during a pitch.
""",
pres="""
4 | Pitch content: problem, solution, market, business model and ask clearly covered
4 | Team coordination: every member contributes and transitions are smooth
4 | Evidence: customer discovery and financial figures support the claims
4 | Delivery: confident, engaging and within time
4 | Questions: convincing team answers to the panel's questions
""",
part="""
4 | Class participation: contribution to team activities and ideation workshops
4 | Class participation: active role in customer discovery exercises and peer feedback
4 | Class participation: preparation and engagement in class discussions on case studies
""",
)

course('GER443',
clos="""
8 | Explain citizenship, civil society, democracy and the rights and responsibilities of citizens in Pakistan. [C2 – Understand]
9 | Explain the values of ethical civic conduct, including tolerance, respect for diversity and the rule of law. [C2 – Understand]
8 | Analyze a local community problem and propose a feasible and ethical intervention. [C4 – Analyze]
9 | Present the outcomes of a community engagement activity and reflect on its ethical dimensions. [A3 – Value]
""",
weeks="""
1 | Civics, citizenship and civic education
1 | State, government and civil society
1 | Democracy, elections and political participation
1 | Rights and responsibilities of citizens
2 | Tolerance, pluralism and respect for diversity
2 | Rule of law, justice and accountability
2 | Ethics of civic life and social responsibility
3 | Community engagement: concepts and approaches
3 | Identifying community needs
3 | Volunteerism and service learning
3 | Non-governmental organisations and social enterprises
3 | Planning a community engagement activity
3 | Sustainable development goals in the local context
4 | Reflection and reporting on community work
4 | Presenting community engagement outcomes
4 | Student presentations
""",
bp=T3,
bank="""
1S Define citizenship and state two rights and two duties of a citizen of Pakistan.
1M Explain the difference between state, government and civil society.
1M Describe the role of civil society organisations in a democracy.
1M Explain the importance of voting and how young people can participate in elections.
1S What is civic education?
1M Discuss the role of local government in solving community problems.
1M Explain how the media influences democracy in Pakistan.
1S Name three civil society organisations working in Pakistan and their focus areas.
1M Explain the concept of active citizenship with examples.
1L Discuss the challenges to democratic participation in Pakistan and suggest solutions.
1M Explain the right to information and its role in accountability.
1S What is meant by political participation?
1M Discuss the role of students in civic life on and off campus.
1M Explain the difference between a right and a privilege with examples.
1M Explain how citizens can hold elected representatives accountable.
2M Explain the importance of tolerance in a diverse society like Pakistan.
2M Discuss how respect for diversity can be promoted in universities.
2M Explain the rule of law and why it is essential for a just society.
2M Discuss the ethical responsibilities of citizens on social media.
2S Define pluralism.
2M Explain how corruption harms society and what citizens can do about it.
2L Discuss a recent example of intolerance in society and how civic education could prevent it.
2M Explain the ethical duties of citizens towards public property and the environment.
2M Discuss the importance of gender equality in civic life.
2S What does accountability mean in public life?
2M Explain how ethical behaviour by professionals strengthens society.
2M Discuss the civic responsibility of reporting wrongdoing.
3M Identify a community problem in your area and analyse its causes.
3M Propose a feasible community intervention for improving waste management in your neighbourhood.
3M Explain how a needs assessment is carried out before a community project.
3M Analyse the role of volunteers in disaster relief, with reference to the 2022 floods.
3M Discuss how technology can help a local community solve a problem.
3M Explain the stages of planning a community engagement activity.
3L Analyse a local literacy problem and design an ethical, sustainable intervention with measurable outcomes.
3S Name three sustainable development goals relevant to your city.
3M Discuss the ethical issues in working with vulnerable communities.
3M Evaluate the work of an NGO in your area.
4M Reflect on what you learned from a community engagement activity and how it changed your view.
4M Describe how you would report the outcomes of a community activity to the community itself.
4L Write a reflective essay on the ethical challenges of a community engagement project.
4M Explain how to present the outcomes of a community project honestly, including what did not work.
4M Discuss how your community activity could be sustained after you leave.
""",
pres="""
4 | Outcomes: clear account of the activity, its results and evidence
4 | Reflection: honest discussion of ethical issues and lessons learned
4 | Delivery: clarity, confidence and use of time
4 | Visual evidence: photos, data or testimonials used responsibly
4 | Questions: thoughtful answers to audience questions
""",
part="""
4 | Class participation: contribution to discussions on civic issues
4 | Class participation: active engagement in planning community activities
4 | Class participation: respectful debate and reflection in class
""",
)

course('GER463',
clos="""
9 | Explain professional codes of ethics and the responsibilities of computing professionals to clients, employers and the public. [C2 – Understand]
8 | Explain intellectual property, cyber law, privacy and data protection as they apply to computing in Pakistan. [C2 – Understand]
9 | Analyze ethical dilemmas in computing case studies and recommend justified courses of action. [C4 – Analyze]
7 | Communicate professionally on workplace and professional issues through written reports and presentations. [A2 – Respond]
""",
weeks="""
1 | Computing as a profession and professional bodies
1 | Codes of ethics: ACM, IEEE and national codes
1 | Responsibilities to clients, employers and the public
2 | Intellectual property: copyright, patents and trade secrets
2 | Software licensing and open source
2 | Cyber law in Pakistan: PECA 2016
2 | Privacy and data protection
3 | Ethical theories and decision making
3 | Case studies: software failures and safety
3 | Case studies: privacy, surveillance and AI ethics
3 | Whistle-blowing and professional dissent
3 | Workplace issues: contracts, harassment and health and safety
4 | Career development and professional communication
4 | Writing professional reports
4 | Presentations on professional issues
4 | Student presentations
""",
bp=T3,
bank="""
1S Name two professional bodies for computing professionals and their purpose.
1M Explain the main principles of the ACM Code of Ethics.
1M Explain the responsibilities of a software engineer towards the public.
1M Discuss the conflicts that can arise between duties to an employer and duties to the public.
1S What is a profession? State three characteristics.
1M Explain why computing professionals should maintain their competence.
1M Discuss the ethical duties of a consultant who discovers that a client's system is insecure.
1S What is meant by conflict of interest?
1M Compare the ACM and IEEE codes of ethics.
1L Discuss whether software engineering should be a licensed profession like medicine.
1M Explain the duties of a team leader towards junior developers.
1S State two duties of a professional towards colleagues.
1M Explain the importance of honesty in estimating project costs and schedules.
1M Explain why computing professionals should not accept work beyond their competence.
1M Discuss the professional responsibility of reporting a colleague who falsifies test results.
2M Explain the difference between copyright, patents and trade secrets with software examples.
2M Compare GPL and MIT licences and their implications for commercial software.
2M Explain the main offences defined in PECA 2016.
2M Explain the principles of data protection and how they apply to a university's student database.
2S What is fair use?
2M Discuss whether software should be patentable.
2L Analyse the legal and ethical issues when a developer copies code from an online forum into a commercial product.
2M Explain the privacy risks of mobile apps that request unnecessary permissions.
2M Explain the legal position of a freelancer who reuses a former client's code.
2S What is a non-disclosure agreement?
2M Explain how GDPR affects Pakistani software companies serving European clients.
2M Discuss the legal and ethical issues of web scraping.
3M Apply utilitarian and duty-based ethics to the given case of a self-driving car accident.
3M Analyse the given case of a software failure in a medical device and identify the ethical failures.
3M Recommend a course of action for an engineer asked to hide a known security vulnerability.
3M Analyse the ethical issues of using facial recognition for attendance in universities.
3M Discuss when whistle-blowing is justified, with reference to a real case.
3M Analyse the ethical issues of algorithmic bias in a hiring system.
3L Analyse the given case of a data breach at an e-commerce company and recommend what the company should have done.
3S What is a stakeholder in an ethical analysis?
3M Discuss the ethics of using employee monitoring software.
3M Analyse the ethics of releasing a product with known minor defects to meet a deadline.
4M Write the summary section of a report to management on adopting a code of conduct.
4M Explain how to present an ethical concern to senior management professionally.
4L Write a short professional report recommending a data protection policy for a software house.
4M Describe how you would prepare a presentation on a professional issue for a non-technical audience.
4M Write a professional email raising a concern about unsafe working hours in your team.
""",
pres="""
4 | Analysis: issue explained with relevant codes, laws or ethical theories
4 | Recommendations: justified and practical
4 | Delivery: professional, clear and well timed
4 | Visual aids: concise and relevant slides
4 | Questions: thoughtful and professional responses
""",
part="""
4 | Class participation: contribution to case study discussions on professional ethics
4 | Class participation: preparation and respectful debate in class
4 | Class participation: active involvement in role plays of workplace situations
""",
)
