"""Second-semester theory courses (common to BSCS, BSAI and BSSE)."""
from ._dsl import course

course('CMC112',
clos="""
2 | Explain object-oriented concepts: classes, objects, encapsulation, constructors, destructors and object lifetime. [C2 – Understand]
3 | Apply operator overloading, friend functions, static members and composition to build reusable C++ classes. [C3 – Apply]
3 | Apply inheritance, virtual functions and abstract classes to model class hierarchies with runtime polymorphism. [C3 – Apply]
4 | Design an object-oriented solution that uses templates, exception handling and file streams for a given problem. [C6 – Create]
""",
weeks="""
1 | From procedural to object-oriented programming: abstraction and encapsulation
1 | Classes and objects, access specifiers, getters and setters
1 | Constructors, overloading constructors, destructors and object lifetime
1 | The this pointer, const member functions and copy constructors
2 | Static data members and static member functions
2 | Friend functions and friend classes
2 | Operator overloading: arithmetic, relational, stream and subscript operators
2 | Composition and aggregation (has-a relationships)
3 | Inheritance: base and derived classes, protected members
3 | Types of inheritance and constructor/destructor order
3 | Function overriding, virtual functions and dynamic binding
3 | Abstract classes, pure virtual functions and interfaces
3 | Polymorphism through base-class pointers and virtual destructors
4 | Function and class templates
4 | Exception handling: try, throw, catch and custom exceptions
4 | File streams with objects and an end-of-term OOP mini-project
""",
bp="A1:1 A2:2 A3:3,4 Q1:1 Q2:2 Q3:3 CP1:3,4 M1:1,2 F1:1,2,3,4",
bank="""
1S Define encapsulation and explain how access specifiers enforce it.
1M Write a class Rectangle with private length and width, a parameterised constructor and member functions for area and perimeter.
1S Differentiate between a class and an object with a real-world example.
1M Write a class BankAccount with deposit and withdraw functions that reject invalid amounts.
1S State when a copy constructor is called and why a user-defined one is needed for classes with pointers.
1M Predict the output of the given program that prints messages in constructors and destructors of three objects.
1M Write a class Time with overloaded constructors (default, hours-minutes, hours-minutes-seconds) and a display function.
1S Explain the purpose of the this pointer with an example of returning *this.
1M Write a class Student with a dynamically allocated name, a deep-copy constructor and a destructor.
1S Explain why getters are often declared as const member functions.
1M Identify the errors in the given class definition that accesses private members from main().
1L Design a class Date with validation of day, month and year in the constructor and a function that returns the next day.
1M Draw the memory layout of two objects of the given class and explain which members are shared.
1S Explain the difference between struct and class in C++.
1M Write a class Temperature that stores Celsius privately and provides validated setters and Fahrenheit and Kelvin getters.
2S Write a class Counter with a static member that counts how many objects have been created.
2M Overload the + and == operators for a class Complex and show their use in main().
2M Overload the << and >> stream operators for a class Point as friend functions.
2M Write a class Matrix2x2 that overloads * for matrix multiplication.
2S Explain why the insertion operator << cannot be overloaded as a member function of the user's class.
2M Model a Car that has an Engine and four Wheel objects using composition, with constructors that initialise all parts.
2M Distinguish between aggregation and composition with a C++ example of each.
2M Overload the prefix and postfix ++ operators for a class Fraction.
2S State three operators that cannot be overloaded in C++.
2M Write a friend function that compares the salaries of objects of two different classes.
2L Write a class String that overloads =, +, [] and == and manages its own memory safely.
2M Overload the subscript operator for a class SafeArray so that it checks bounds.
2S Explain when a static member function is useful and why it cannot use the this pointer.
2M Write a class Polynomial that overloads + and - and prints the result in standard form.
2M Model a University that aggregates Department objects which exist independently, and explain the object lifetimes.
3M Write a base class Shape and derived classes Circle and Square that override a virtual area() function.
3M Explain the order in which constructors and destructors run in a three-level inheritance hierarchy, with output.
3S Differentiate between function overloading and function overriding.
3M Write an abstract class Employee with pure virtual pay(), and derived classes SalariedEmployee and HourlyEmployee.
3L Using an array of base-class pointers, compute the payroll of a mix of employee types and explain dynamic binding.
3S Explain why a base class with virtual functions should have a virtual destructor.
3M Explain the diamond problem in multiple inheritance and how virtual inheritance solves it.
3M Show public, protected and private inheritance of the same base class and state which members are accessible.
3M Predict the output of the given program that calls overridden functions through base pointers with and without virtual.
3M Draw a UML class diagram for the given vehicle hierarchy and implement it in C++.
4M Write a function template maxOf that returns the larger of two values and use it with int, double and string.
4L Write a class template Stack with push, pop, top and isEmpty, and throw an exception on popping an empty stack.
4M Write a program that reads a number of items and throws a custom exception if the number is negative.
4M Explain the flow of control when an exception is thrown inside a function called from a try block.
4L Design classes for a library management system (Book, Member, Loan) and save the loans to a file.
4M Write member functions that save and load an array of Product objects to and from a text file.
4L Design an inventory system with a template container class and exception handling for out-of-stock requests.
4M Explain the advantages of templates over function overloading, with an example.
""",
proj="""
3 | Class hierarchy with inheritance and virtual functions used where behaviour genuinely differs
3 | Encapsulation: data members private, with a minimal and meaningful public interface
4 | Persistence: objects saved to and restored from files correctly
4 | Exception handling for invalid input and file errors
4 | UML class diagram that matches the submitted code
4 | Working demonstration on the instructor's test scenario
3 | Code quality: no duplicated logic, sensible names and consistent formatting
""",
)

course('CMC121',
clos="""
1 | Describe number systems and codes and convert between binary, octal, decimal and hexadecimal representations. [C2 – Understand]
2 | Apply Boolean algebra and Karnaugh maps to simplify logic functions and implement them with gates. [C3 – Apply]
3 | Analyze and design combinational circuits such as adders, comparators, multiplexers and decoders. [C4 – Analyze]
3 | Analyze and design synchronous sequential circuits with flip-flops, registers and counters. [C4 – Analyze]
""",
weeks="""
1 | Digital systems and binary numbers
1 | Number base conversions, octal and hexadecimal
1 | Signed numbers, complements and binary arithmetic
1 | Binary codes: BCD, Gray code, ASCII and parity
2 | Boolean algebra: postulates, theorems and De Morgan's laws
2 | Logic gates, universal gates and canonical forms
2 | Karnaugh maps with don't-care conditions
3 | Combinational logic design procedure
3 | Half and full adders, ripple-carry adders and subtractors
3 | Magnitude comparators, decoders and encoders
3 | Multiplexers and demultiplexers
4 | Latches and flip-flops: SR, D, JK and T
4 | Analysis of clocked sequential circuits
4 | State diagrams, state tables and state reduction
4 | Registers and shift registers
4 | Synchronous and ripple counters
""",
bp="A1:1 A2:2 A3:3,4 Q1:1 Q2:2 Q3:3 Q4:4 M1:1,2 F1:1,2,3,4",
bank="""
1S Convert 156 (decimal) to binary, octal and hexadecimal.
1S Convert 3AF (hexadecimal) to decimal and to binary.
1M Represent -45 in 8-bit sign-magnitude, 1's complement and 2's complement.
1M Perform 57 - 98 using 8-bit 2's complement arithmetic and interpret the result.
1S Write the BCD and Gray code of the decimal number 59.
1S Add 10110111 and 01101101 in binary and state whether overflow occurs for 8-bit signed numbers.
1M Explain why 2's complement is preferred to sign-magnitude for representing signed integers.
1S Find the even-parity bit for each of the 7-bit ASCII codes of the letters C, S and E.
1M Convert 0.6875 (decimal) to binary and 101.101 (binary) to decimal.
1S State the range of numbers that can be represented in 8-bit 2's complement.
1M Encode the word "DLD" in ASCII and show the hexadecimal value of each character.
1M Convert 1101011 (Gray code) to binary and explain where Gray code is used.
1L Perform the BCD addition 478 + 365 showing every correction step.
1M Convert 1011.011 (binary) to octal and hexadecimal by grouping bits.
1S Convert 725 (octal) to binary and to hexadecimal.
2S Simplify F = AB + AB' + A'B using Boolean algebra.
2M Prove De Morgan's theorems using truth tables.
2M Express F(A,B,C) = A + B'C in sum-of-minterms and product-of-maxterms form.
2M Simplify F(A,B,C,D) = sum of minterms (0,2,5,7,8,10,13,15) using a K-map.
2M Simplify F(A,B,C,D) = sum of minterms (1,3,7,11,15) with don't-cares (0,2,5) using a K-map.
2S Implement F = (A + B)C' using only NAND gates.
2M Implement the XOR function using only NOR gates and draw the circuit.
2M Simplify F = (A + B')(A' + B)(B + C) and draw the simplified circuit.
2S State the duality principle and write the dual of A + A'B = A + B.
2L Simplify the four-variable function given in the truth table using a K-map and implement it with two-level NAND logic.
2M Find the complement of F = x'yz' + x'y'z using De Morgan's laws.
2S Draw the symbol and truth table of the XNOR gate.
2M Explain why NAND and NOR are called universal gates.
2M Use a K-map to find the minimal product-of-sums form of F(A,B,C) = sum of minterms (0,1,2,5,7).
2S Show that A + A'B = A + B using Boolean algebra.
3M Design a full adder, deriving its sum and carry expressions from the truth table.
3M Design a 2-bit magnitude comparator with outputs A>B, A=B and A<B.
3M Implement F(A,B,C) = sum of minterms (1,2,6,7) using an 8-to-1 multiplexer.
3M Design a 3-to-8 decoder with an enable input and use it to implement a full adder.
3S Explain the propagation delay problem in a ripple-carry adder.
3L Design a BCD-to-seven-segment decoder for segment a, simplifying with a K-map.
3M Design a 4-to-2 priority encoder and explain the role of the valid output.
3M Design a circuit that adds or subtracts two 4-bit numbers using full adders and XOR gates.
3M Implement a 1-to-4 demultiplexer and show its truth table.
3S Write the logic expression of a 4-to-1 multiplexer output.
4S Draw the logic diagram of an SR latch using NOR gates and give its truth table.
4M Convert a JK flip-flop into a T flip-flop and a D flip-flop.
4M Analyse the given clocked sequential circuit: write the state equations and draw the state diagram.
4L Design a synchronous mod-6 counter using JK flip-flops.
4M Design a 3-bit synchronous up counter using T flip-flops.
4M Explain the difference between a latch and an edge-triggered flip-flop with timing diagrams.
4M Draw a 4-bit serial-in parallel-out shift register and show its contents after four clock pulses for the input 1011.
4L Design a sequence detector that outputs 1 when it detects 101 on its input, using D flip-flops.
4M Reduce the given state table and draw the reduced state diagram.
4M Explain the working of a 3-bit ripple counter with a timing diagram.
""",
)

course('GER122',
clos="""
7 | Apply the stages of the writing process (planning, drafting, revising and editing) to produce coherent expository paragraphs. [C3 – Apply]
7 | Compose expository essays of different patterns with a clear thesis, logical organisation and effective transitions. [C6 – Create]
10 | Locate, evaluate, paraphrase and cite sources in APA style to support an argument while avoiding plagiarism. [C5 – Evaluate]
7 | Present a researched argument orally with appropriate structure, evidence and delivery. [A2 – Respond]
""",
weeks="""
1 | The writing process: prewriting, drafting, revising and editing
1 | Audience, purpose and tone in academic writing
1 | Paragraph development: unity, coherence and transitions
1 | Thesis statements and outlining
2 | Process and descriptive essays
2 | Cause-and-effect essays
2 | Comparison and contrast essays
2 | Argumentative essays: claims, evidence and counter-arguments
3 | Finding and evaluating sources: credibility and bias
3 | Summarising, paraphrasing and quoting
3 | APA citation and referencing
3 | Avoiding plagiarism and using similarity reports responsibly
3 | Writing a short research essay
4 | Turning an essay into an oral presentation
4 | Persuasive delivery and handling questions
4 | Student presentations and peer review
""",
bp="A1:1 A2:2,3 Q1:1 Q2:2 Q3:3 PR1:4 CPt1:4 M1:1,2 F1:1,2,3,4",
bank="""
1S Write a thesis statement for an essay on the effects of mobile phones on students' sleep.
1M Revise the given paragraph to improve its unity by removing sentences that do not support the topic sentence.
1M Prepare a sentence outline for an essay on the advantages of public transport in large cities.
1S Insert suitable transitional words in the given paragraph to improve its coherence.
1M Identify the audience and purpose of the given two texts and explain how their tone differs.
1S Rewrite the given wordy sentences concisely.
1M Write a well-developed paragraph explaining why students should learn a second language.
1M Edit the given draft for grammar, spelling, punctuation and consistency of tense.
1S Explain the difference between revising and editing.
1M Brainstorm and cluster ideas for an essay on water scarcity in Pakistan, then select a focus.
1L Plan, draft and revise a paragraph on the role of libraries in the digital age, showing both drafts.
1S Identify the weak thesis statements among the five given and improve them.
1M Write an introductory paragraph with a hook, background and thesis on the topic of online learning.
1M Write a concluding paragraph for the given essay that restates the thesis without repeating it word for word.
2L Write a 400-word cause-and-effect essay on the causes of urban air pollution in Lahore.
2L Write a 400-word comparison-and-contrast essay on studying at a public versus a private university.
2M Write a process essay explaining how to prepare effectively for a university examination.
2L Write a 400-word argumentative essay for or against making community service compulsory for students.
2M Identify the organisational pattern of the given essay and justify your answer.
2M Write a counter-argument and rebuttal paragraph for the claim that social media harms democracy.
2M Write a descriptive paragraph about a place in your city using sensory details.
2M Rewrite the given essay body paragraph using a point-by-point comparison instead of a block structure.
2M Evaluate the logic of the given argument and identify two logical fallacies.
2L Write an expository essay explaining how mobile banking has changed financial access in Pakistan.
2S List four signal words for each of cause-effect, comparison and contrast.
2M Write two body paragraphs of an argumentative essay on the four-day work week.
3M Paraphrase the given paragraph and cite it in APA style.
3M Evaluate the credibility of the three given websites using the CRAAP test.
3S Write the APA reference for the given journal article details.
3M Summarise the given research abstract in 60 words and cite it in text.
3M Distinguish between quoting, paraphrasing and summarising and say when each is appropriate.
3M Identify the instances of plagiarism in the given student paragraph and correct them.
3L Using the three sources provided, write a 250-word synthesis paragraph with proper in-text citations.
3S Correct the formatting errors in the given APA reference list.
3M Explain how a similarity report should be interpreted and why a low percentage does not always mean no plagiarism.
3M Write an annotated bibliography entry for the given book chapter.
4M Explain how you would adapt a written argumentative essay into a five-minute talk.
4M Write the script of the opening minute of a persuasive presentation on reducing plastic use.
4L Prepare a presentation outline with evidence and a counter-argument on whether universities should ban AI writing tools.
4M Describe three techniques for answering hostile or difficult questions after a presentation.
""",
pres="""
4 | Argument: clear claim supported by credible, cited evidence
4 | Structure: engaging opening, logical progression and strong conclusion
4 | Delivery: voice, pace, eye contact and confident body language
4 | Visual aids: slides that support the talk rather than repeat it
4 | Questions: thoughtful, accurate responses to audience questions
""",
part="""
4 | Class participation: contribution to peer review of drafts and class discussions
4 | Class participation: preparation for and engagement in writing workshops
4 | Class participation: constructive feedback to peers and active discussion
""",
)

course('GER132',
clos="""
1 | Describe propositional and predicate logic and translate English statements into logical expressions. [C2 – Understand]
2 | Apply direct proof, proof by contradiction and mathematical induction to prove statements about integers and sets. [C3 – Apply]
2 | Solve counting problems using permutations, combinations, the pigeonhole principle and recurrence relations. [C3 – Apply]
3 | Analyze relations, functions and graphs, including trees, to model computing problems. [C4 – Analyze]
""",
weeks="""
1 | Propositional logic, truth tables and logical equivalence
1 | Predicates, quantifiers and nested quantifiers
1 | Rules of inference and valid arguments
2 | Direct proof, proof by contraposition and by contradiction
2 | Sets, set operations and set identities
2 | Mathematical induction and strong induction
2 | Sequences, summations and recursive definitions
3 | Basic counting: sum and product rules, inclusion-exclusion
3 | Permutations, combinations and the binomial theorem
3 | Pigeonhole principle
3 | Recurrence relations and their solutions
4 | Functions: injective, surjective, bijective and composition
4 | Relations and their properties, equivalence relations and partial orders
4 | Graphs: terminology, representations and isomorphism
4 | Euler and Hamilton paths, shortest paths
4 | Trees, spanning trees and tree traversals
""",
bp="A1:1 A2:2 A3:3,4 Q1:1 Q2:2 Q3:3 Q4:4 M1:1,2 F1:1,2,3,4",
bank="""
1S Construct the truth table of (p -> q) AND (q -> p).
1M Show that (p -> q) is logically equivalent to (NOT q -> NOT p) using a truth table.
1M Translate into logic using predicates and quantifiers: "Every student in this class has taken a programming course."
1S Write the negation of "For every x there exists y such that x + y = 0".
1M Determine whether the argument "If it rains, the match is cancelled. The match was not cancelled. So it did not rain." is valid.
1S Determine whether (p AND q) -> p is a tautology.
1M Use laws of logic (not truth tables) to show that NOT(p OR (NOT p AND q)) is equivalent to NOT p AND NOT q.
1S Let P(x) be "x^2 > x". Find the truth value of P(0), P(2) and "for all x, P(x)" over the integers.
1M Express the statement "There is exactly one student who scored full marks" using quantifiers.
1M Use rules of inference to derive r from the premises p -> q, q -> r and p.
1S Write the converse, inverse and contrapositive of "If n is even, then n^2 is even."
1L Translate the given system specification of four sentences into logic and determine whether it is consistent.
1M Explain the difference between "for all x there exists y" and "there exists y for all x" with an example.
1S State De Morgan's laws for quantifiers.
2M Prove directly that the sum of two odd integers is even.
2M Prove by contradiction that sqrt(2) is irrational.
2M Prove by induction that 1 + 2 + ... + n = n(n + 1)/2.
2M Prove by induction that 2^n > n^2 for all n >= 5.
2S Prove by contraposition that if n^2 is odd then n is odd.
2M Prove that A - (B union C) = (A - B) intersect (A - C) using set-builder notation.
2M Prove by induction that 6 divides n^3 - n for every positive integer n.
2S Find the power set of {a, b, c} and its cardinality.
2M Draw Venn diagrams to verify that (A union B)' = A' intersect B'.
2M Give a recursive definition of the set of strings over {0, 1} that contain an even number of 1s.
2L Use strong induction to prove that every amount of postage of 12 cents or more can be formed using 4- and 5-cent stamps.
2S Evaluate the summation of (2k + 1) for k = 1 to 10.
2M Prove that for any integer n, n^2 + n is even, using proof by cases.
2M Prove by induction that 3^n - 1 is divisible by 2 for every positive integer n.
2S Find A intersect B, A union B and A - B for A = {1,2,3,4,5} and B = {4,5,6,7}.
3S How many 8-character passwords can be formed from 26 letters and 10 digits if repetition is allowed?
3M How many ways can a committee of 3 men and 2 women be formed from 7 men and 5 women?
3M Use inclusion-exclusion to find how many integers from 1 to 1000 are divisible by 3 or 5.
3S Find the coefficient of x^5 y^3 in the expansion of (x + y)^8.
3M Show that among any 13 people at least two were born in the same month, using the pigeonhole principle.
3M Solve the recurrence a(n) = 5a(n-1) - 6a(n-2) with a(0) = 1 and a(1) = 4.
3M How many bit strings of length 10 contain exactly four 1s? At least four 1s?
3M Find a recurrence for the number of bit strings of length n with no two consecutive 0s.
3L Solve the Towers of Hanoi recurrence H(n) = 2H(n-1) + 1 with H(1) = 1 and prove the closed form by induction.
3S In how many ways can the letters of the word COMPUTER be arranged?
3M How many ways can 10 identical books be distributed among 4 students?
4M Determine whether the relation R = {(a, b) : a - b is divisible by 3} on the integers is an equivalence relation.
4M Determine whether f(x) = 3x + 2 from R to R is one-to-one and onto, and find its inverse.
4M Draw the Hasse diagram of the divisibility relation on {1, 2, 3, 4, 6, 12}.
4M Represent the given graph with an adjacency matrix and an adjacency list.
4M Determine whether the given graph has an Euler circuit or an Euler path and justify.
4L Use Dijkstra's algorithm to find the shortest path from A to F in the given weighted graph.
4M Find a minimum spanning tree of the given graph using Kruskal's algorithm.
4M Write the preorder, inorder and postorder traversals of the given binary tree.
4S Prove that a tree with n vertices has n - 1 edges for n = 1 to 4 by drawing all cases.
4M Determine whether the two given graphs are isomorphic.
4M Find the composition f o g and g o f for f(x) = x^2 + 1 and g(x) = 2x - 3.
""",
)

course('GER142',
clos="""
8 | Describe the ideological foundations of Pakistan and the main phases of the Pakistan Movement. [C2 – Understand]
8 | Explain the constitutional development of Pakistan from 1947 to the 1973 Constitution and its major amendments. [C2 – Understand]
9 | Explain the fundamental rights and duties of citizens and the separation of powers under the 1973 Constitution. [C2 – Understand]
8 | Present an informed analysis of a contemporary national issue such as governance, federalism or foreign policy. [A3 – Value]
""",
weeks="""
1 | Ideology: meaning and the ideology of Pakistan
1 | Two-Nation Theory: Sir Syed Ahmed Khan, Allama Iqbal and Quaid-e-Azam
1 | The Pakistan Movement: 1906 to the Lahore Resolution
1 | From the Lahore Resolution to independence in 1947
2 | Early problems of Pakistan and the Objectives Resolution 1949
2 | Constitution of 1956 and its abrogation
2 | Constitution of 1962 and the presidential system
2 | Constitution of 1973: salient features
3 | Fundamental rights and principles of policy
3 | Parliament, executive and judiciary: separation of powers
3 | Federalism and the 18th Amendment
3 | Duties of citizens and the rule of law
4 | Contemporary issues: governance and accountability
4 | Pakistan's foreign policy and relations with neighbours
4 | Economy, population and national integration
4 | Student presentations on national issues
""",
bp="A1:1 A2:2,3 Q1:1 Q2:2 Q3:3 PR1:4 CPt1:4 M1:1,2 F1:1,2,3,4",
bank="""
1S Define ideology and state the basic elements of the ideology of Pakistan.
1M Explain the Two-Nation Theory and its role in the creation of Pakistan.
1M Describe the contribution of Sir Syed Ahmed Khan to Muslim political awakening.
1M Explain the main points of Allama Iqbal's Allahabad Address of 1930.
1S State the main demands of the Fourteen Points of Quaid-e-Azam.
1M Explain the significance of the Lahore Resolution of 1940.
1S When and why was the All-India Muslim League founded?
1M Describe the Cabinet Mission Plan and why it failed.
1M Explain the importance of the 3 June Plan of 1947.
1L Discuss the role of Quaid-e-Azam Muhammad Ali Jinnah in the creation of Pakistan.
1S What was the Khilafat Movement?
1M Describe the results of the 1945-46 elections and their significance.
1M Explain the role of students and women in the Pakistan Movement.
1S Name the first Governor General and first Prime Minister of Pakistan.
1M Explain the significance of the Simla Deputation of 1906.
2M Describe the main provisions of the Objectives Resolution of 1949.
2M Discuss the salient features of the 1956 Constitution.
2M Explain why the 1956 Constitution was abrogated in 1958.
2M Describe the salient features of the 1962 Constitution.
2M Describe the salient features of the 1973 Constitution.
2S What is meant by a parliamentary form of government?
2M Discuss the early administrative and economic problems faced by Pakistan after independence.
2L Compare the 1956, 1962 and 1973 Constitutions in terms of the form of government and the status of Islam.
2S What was the Basic Democracies system?
2M Explain the significance of the 8th Amendment.
2M Explain the importance of the 18th Amendment for provincial autonomy.
2S When was the 1973 Constitution adopted and who led its framing?
2M Explain the role of the Constituent Assembly between 1947 and 1954 and why constitution-making was delayed.
3M Explain any five fundamental rights guaranteed by the 1973 Constitution.
3M Describe the composition and powers of the National Assembly and the Senate.
3M Explain the principle of the independence of the judiciary.
3M Explain the duties of a citizen under the Constitution and why they matter.
3S What are the Principles of Policy in the Constitution?
3M Explain the role of the Supreme Court in protecting fundamental rights.
3M Discuss the importance of the rule of law in a democratic state.
3L Discuss how the separation of powers between the legislature, executive and judiciary works in Pakistan.
3S What is the Council of Common Interests?
3M Explain the right to information and how a citizen can use it.
4M Discuss two major challenges to good governance in Pakistan and suggest remedies.
4M Analyse the main objectives of Pakistan's foreign policy.
4L Write an essay on national integration in Pakistan: challenges and the way forward.
4M Discuss the role of youth in strengthening democracy in Pakistan.
4M Analyse the impact of population growth on Pakistan's development.
""",
pres="""
4 | Knowledge: accurate facts, dates and constitutional references
4 | Analysis: balanced discussion of causes, effects and possible solutions
4 | Delivery: clarity, confidence, eye contact and time management
4 | Response to questions: well-informed and respectful answers
4 | Organisation: clear introduction, logical flow and conclusion
""",
part="""
4 | Class participation: informed contributions to discussions on national issues
4 | Class participation: preparation of assigned readings and active engagement
4 | Class participation: respectful debate and constructive questions in class
""",
)

course('MTE111',
clos="""
2 | Apply vector algebra and the geometry of lines and planes in three-dimensional space. [C3 – Apply]
2 | Compute partial derivatives, gradients, directional derivatives and tangent planes of functions of several variables. [C3 – Apply]
3 | Analyze extrema of functions of several variables using critical points and Lagrange multipliers. [C4 – Analyze]
2 | Evaluate double and triple integrals in Cartesian, polar, cylindrical and spherical coordinates. [C3 – Apply]
""",
weeks="""
1 | Three-dimensional coordinate systems and vectors
1 | Dot and cross products and their geometric meaning
1 | Equations of lines and planes
2 | Functions of several variables, level curves and surfaces
2 | Limits and continuity in several variables
2 | Partial derivatives and higher-order partials
2 | Chain rule for several variables
2 | Directional derivatives, the gradient and tangent planes
3 | Local maxima, minima and saddle points
3 | Second derivative test
3 | Lagrange multipliers
4 | Double integrals over rectangles and general regions
4 | Double integrals in polar coordinates
4 | Applications: area, volume and mass
4 | Triple integrals in Cartesian coordinates
4 | Triple integrals in cylindrical and spherical coordinates
""",
bp="A1:1 A2:2 A3:3,4 Q1:1 Q2:2 Q3:3 Q4:4 M1:1,2 F1:1,2,3,4",
bank="""
1S Find the distance between the points (1, -2, 3) and (4, 2, -1).
1S Find a unit vector in the direction of v = 2i - j + 2k.
1M Find the angle between the vectors u = i + 2j - k and v = 3i - j + k.
1M Find the area of the triangle with vertices (1, 0, 0), (0, 2, 0) and (0, 0, 3).
1M Find the parametric equations of the line through (1, 2, 3) parallel to the vector 2i - j + 4k.
1M Find the equation of the plane through the points (1, 1, 0), (2, 0, 1) and (0, 1, 2).
1S Determine whether the planes x + 2y - z = 4 and 2x - y + 0z = 1 are perpendicular.
1M Find the distance from the point (2, -1, 3) to the plane 2x + y - 2z = 5.
1M Find the point where the line x = 1 + t, y = 2t, z = 3 - t meets the plane x + y + z = 6.
1S Find the projection of u = 3i + 4j onto v = i + j.
1L Find the equation of the plane containing the line x = t, y = 1 + t, z = 2t and the point (1, 0, 1).
1M Find the volume of the parallelepiped spanned by u = i + j, v = j + k and w = i + k.
1S State the condition for two vectors to be orthogonal and for two vectors to be parallel.
1M Determine whether the lines L1: (1,2,3) + t(1,0,1) and L2: (2,1,0) + s(0,1,1) intersect.
1M Find the angle between the planes x + y + z = 1 and x - 2y + 3z = 1.
2S Find the partial derivatives of f(x, y) = x^3 y^2 - 4xy + y^3.
2M Find all second-order partial derivatives of f(x, y) = e^(xy) and verify Clairaut's theorem.
2M Find the gradient of f(x, y, z) = x^2 y + yz^3 at (1, 2, -1).
2M Find the directional derivative of f(x, y) = x^2 + 3xy at (1, 2) in the direction of 3i + 4j.
2M Find the equation of the tangent plane to z = x^2 + y^2 at (1, 1, 2).
2M Use the chain rule to find dz/dt if z = x^2 y, x = cos t, y = sin t.
2S Sketch the level curves of f(x, y) = x^2 + y^2 for k = 1, 4 and 9.
2M Show that the limit of xy/(x^2 + y^2) as (x, y) approaches (0, 0) does not exist.
2M Find the maximum rate of change of f(x, y) = x e^y at (2, 0) and the direction in which it occurs.
2L Find dz/dx and dz/dy for the surface x^2 + y^2 + z^2 = 3xyz using implicit differentiation.
2S Find the domain of f(x, y) = ln(9 - x^2 - y^2).
2M Use differentials to estimate the change in z = x^2 y when (x, y) changes from (2, 3) to (2.02, 2.97).
2M Find the partial derivatives of f(r, theta) = r^2 cos(2 theta).
2M Find the gradient of f(x, y) = x^2 y - y^3 at (2, 1) and the equation of the tangent line to its level curve there.
2S Find fx and fy for f(x, y) = sin(x^2 y).
3M Find and classify the critical points of f(x, y) = x^3 + y^3 - 3xy.
3M Find the local extrema and saddle points of f(x, y) = x^2 + xy + y^2 - 6x.
3M Use Lagrange multipliers to find the maximum of f(x, y) = xy subject to x + y = 10.
3L Find the dimensions of the closed rectangular box of volume 1000 cm^3 with minimum surface area.
3M Find the absolute maximum and minimum of f(x, y) = x^2 + y^2 - 2x on the closed disc x^2 + y^2 <= 4.
3M Use Lagrange multipliers to find the points on the sphere x^2 + y^2 + z^2 = 9 closest to (2, 1, 2).
3M A company's profit is P(x, y) = 40x + 60y - x^2 - y^2 - xy. Find the production levels that maximise profit.
3S State the second derivative test for functions of two variables.
3M Find the extreme values of f(x, y, z) = x + 2y + 3z on the sphere x^2 + y^2 + z^2 = 14.
3L Analyse the critical points of f(x, y) = x^4 + y^4 - 4xy + 1 and classify each.
4S Evaluate the double integral of (x + 2y) over the rectangle [0, 2] x [0, 1].
4M Evaluate the double integral of xy over the region bounded by y = x and y = x^2.
4M Reverse the order of integration and evaluate the integral of e^(x^2) dx dy for 0 <= y <= x <= 1.
4M Use polar coordinates to evaluate the double integral of (x^2 + y^2) over the disc of radius 2.
4M Find the volume under z = 4 - x^2 - y^2 and above the xy-plane.
4M Evaluate the triple integral of xyz over the box [0,1] x [0,2] x [0,3].
4L Use spherical coordinates to find the volume of the solid inside the sphere of radius 3 and above the cone z = sqrt(x^2 + y^2).
4M Use cylindrical coordinates to evaluate the triple integral of z over the cylinder x^2 + y^2 <= 4, 0 <= z <= 3.
4M Find the mass of the lamina occupying the triangle with vertices (0,0), (1,0), (0,2) and density x + y.
4S Evaluate the iterated integral of (x^2 y) dy dx for x from 0 to 1 and y from 0 to 2.
4M Find the area of the region inside the cardioid r = 1 + cos(theta).
""",
)
