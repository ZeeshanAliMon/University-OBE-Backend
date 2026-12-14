"""Labs of the first three semesters."""
from ._dsl import course

LAB3 = "LP1:1 LP2:1 LP3:2 LP4:2 LP5:2 LP6:3 LR1:1 LR2:1 LR3:2 LR4:2 OEL1:2 P1:3 V1:1,2 M1:1,2 F1:1,2,3"
LAB2 = "LP1:1 LP2:1 LP3:2 LP4:2 LP5:2 LP6:2 LR1:1 LR2:1 LR3:2 LR4:2 OEL1:2 P1:2 V1:1,2 M1:1,2 F1:1,2"

course('CMC111L',
clos="""
5 | Use an IDE, compiler and debugger to build, run and trace C++ programs that use input/output, selection and loops. [P3 – Guided Response]
4 | Implement C++ programs using selection, loops, functions, arrays and strings that meet a given specification. [P4 – Mechanism]
6 | Work in a pair to develop and demonstrate a small console application, sharing tasks and integrating code. [A3 – Value]
""",
weeks="""
1 | Getting started with the IDE: creating, building and running a C++ project :: Create a project that prints your name, registration number and program on separate lines :: Introduce three deliberate syntax errors into a working program and record the compiler messages
1 | Variables, input/output and arithmetic expressions :: Read two integers and print their sum, difference, product, quotient and remainder :: Convert a temperature from Fahrenheit to Celsius and print it to one decimal place
1 | Using the debugger: breakpoints, stepping and watches :: Set a breakpoint in the given program and record the values of three variables after each step :: Use watches to locate the logical error in the given average-calculation program
1 | Selection statements: if, else-if and switch :: Read a year and report whether it is a leap year :: Write a menu that converts between metres, feet and inches using switch
1 | Loops: while, do-while and for :: Print the first n terms of the Fibonacci series :: Read numbers until -1 is entered and print the maximum and minimum
2 | Nested loops and patterns :: Print a pyramid of numbers with n rows :: Print all prime numbers between 1 and 200 using nested loops
2 | Functions and parameter passing :: Write a function isPalindrome(int) and test it on five numbers :: Write a function that returns both quotient and remainder using reference parameters :: Write a function that converts a number of minutes to hours and minutes and test it on five inputs
2 | Recursion :: Write recursive functions for factorial and for the GCD of two numbers :: Write a recursive function that prints the binary representation of a number
2 | One-dimensional arrays :: Read ten marks into an array and print the highest, lowest and average :: Implement linear search on an array and report the index or not found
2 | Sorting and two-dimensional arrays :: Sort an array with selection sort and print each pass :: Add and multiply two 3x3 matrices read from the user :: Find the transpose of a 3x4 matrix and print both matrices
2 | Strings and character arrays :: Count the words, vowels and digits in a line of text :: Check whether two strings are anagrams of each other
3 | Pair project: planning and design :: Agree the features, split the work and write function prototypes for the pair project :: Prepare a test plan listing inputs and expected outputs for each feature
3 | Pair project: implementation and integration :: Integrate both partners' functions and fix interface mismatches :: Demonstrate one completed feature and explain your own code
3 | Pair project: testing and demonstration :: Run the test plan and record the results :: Demonstrate the finished application and answer questions on your contribution
""",
bp=LAB3,
exam="""
1S Write and run a program that reads the price and quantity of an item and prints the bill with 5% tax.
1S Use the debugger to find and fix the error in the given loop program, recording the breakpoint you used.
1M Build the given two-file project from the command line, fix the linker error and run it.
1M Step through the given loop in the debugger and record i and total at the third and seventh iterations.
1M Use a conditional breakpoint to find the input value at which the given program first divides by zero.
1S Read the given compiler warnings, explain what each means and remove them.
1M Create a new project, add the given source file, set a command-line argument in the IDE and run it.
2M Write a function that returns the second largest element of an array and test it.
2M Write a program that reads a sentence and prints each word on a new line with its length.
2L Write a program that stores 5 students' marks in 4 subjects and prints each student's total and the subject averages.
2M Write a recursive function that sums the digits of a number and call it from main().
2M Implement bubble sort as a function and use it to sort names entered by the user.
2L Write a program that removes duplicate values from an array of 15 integers.
2M Write a function that rotates an array to the right by k positions.
2S Write a function that counts the occurrences of a given character in a string.
2M Write a program that reads three sides and reports whether they form a valid triangle and of which type.
2M Write a program that prints a hollow square of asterisks of size n.
2M Write a menu-driven program that converts a number to binary, octal or hexadecimal.
3M Demonstrate your pair project and explain how you divided and integrated the work.
3M Extend your pair project with one new feature specified by the examiner.
3M Explain one bug you found while integrating your partner's code and how you fixed it.
3L Add input validation to your pair project so that it never crashes on wrong input, and demonstrate it.
3M Walk through the test plan of your pair project and show the result of each test case.
3M Refactor one long function of your pair project into smaller functions and show that it still works.
3S Show the user guide of your pair project and run the feature it describes.
""",
viva="""
1 | What is the difference between a compiler error and a run-time error? Give one example of each.
1 | How does a breakpoint help you find a logical error?
1 | What happens if you forget the break statement in a switch case?
2 | Why do we pass arrays to functions by reference by default?
2 | What is the base case in recursion and what happens without one?
2 | How does selection sort differ from bubble sort?
""",
oel="""
2 | Problem understanding: requirements restated correctly with sample inputs and outputs
2 | Algorithm: clear flowchart or pseudocode before coding
2 | Implementation: correct, modular code that handles the stated cases
2 | Testing: evidence of testing with normal, boundary and invalid inputs
2 | Explanation: student can justify design choices during the evaluation
2 | Efficiency: avoids unnecessary loops and repeated computation
""",
proj="""
3 | Division of work: both partners contributed a fair, identifiable share of the code
3 | Integration: modules from both partners work together without errors
3 | Functionality: all agreed features work on the demonstration data
3 | Testing: a test plan was followed and results recorded
3 | Demonstration: both partners explain their own code and answer questions
3 | Report: short user guide with screenshots and a description of each feature
""",
)

course('GER111L',
clos="""
5 | Operate an operating system, word processor, spreadsheet and presentation software to complete guided tasks. [P3 – Guided Response]
4 | Develop documents, spreadsheet models and a simple web page that meet a given specification. [P4 – Mechanism]
6 | Collaborate in a team to plan and produce a short multimedia awareness project. [A3 – Value]
""",
weeks="""
1 | Operating system basics: files, folders and settings :: Create the given folder structure and move, copy and rename the provided files :: Change display, power and language settings and record the steps with screenshots
1 | Internet, email and cloud storage :: Send a formal email with an attachment and CC to your instructor :: Upload a file to cloud storage and share it with view-only permission
1 | Word processing: formatting and styles :: Format the given unformatted text using heading styles and a numbered list :: Insert a header, footer and page numbers into the document
1 | Word processing: tables, references and mail merge :: Create a timetable using a table with merged cells :: Generate ten personalised invitation letters using mail merge
1 | Spreadsheet basics: data entry and formulas :: Enter the given marks data and compute totals and percentages :: Use absolute references to compute tax for a list of salaries
2 | Spreadsheet functions :: Use IF and VLOOKUP to assign grades from a grade table :: Use COUNTIF and AVERAGEIF to summarise results by section :: Use a pivot table to summarise the marks by program and section
2 | Charts and data analysis :: Create a column chart and a pie chart from the given sales data :: Sort and filter the data to show the top five products
2 | Presentation design :: Build a six-slide presentation using a consistent theme and master slide :: Add transitions and speaker notes to the presentation
2 | Introduction to HTML :: Create a web page with headings, paragraphs and a list about your hometown :: Add an image and links to two external websites
2 | HTML tables and forms :: Build a class timetable as an HTML table :: Create a simple registration form with text fields and a submit button
2 | Basic CSS styling :: Style your web page with colours, fonts and margins using an external stylesheet :: Make the navigation links appear as a horizontal menu :: Make the page layout adapt to a phone screen using a media query
3 | Team project: planning :: Agree a topic, divide roles and create a storyboard for the awareness project :: Collect and cite the images and facts your team will use
3 | Team project: production :: Produce the team's poster, slides or short video :: Review each other's parts and integrate them into one product
3 | Team project: presentation :: Present the team's project to the class :: Submit a short reflection on your role in the team
""",
bp=LAB3,
exam="""
1S Create the given folder structure and compress it into a zip file.
1M Format the given two-page document with heading styles, a table of contents and page numbers.
1M Create a mail merge that generates certificates for the five given participants.
1M Build a spreadsheet that computes each employee's gross pay, tax and net pay from the given data.
1S Insert a table with merged cells and apply a table style as shown in the printout.
1M Send an email to two recipients with a file attachment and a meaningful subject, and show the sent item.
1S Share a cloud document with edit access for one person and view access for another.
2M Use IF and VLOOKUP to assign letter grades to the given marks.
2M Create a chart comparing monthly expenses and format it with titles and labels.
2L Create a web page with a heading, an image, a table and a link, styled with an external CSS file.
2M Build an HTML form that collects name, email, program and gender.
2M Create a five-slide presentation on a given topic with consistent design and speaker notes.
2M Use COUNTIF, SUMIF and conditional formatting to analyse the given attendance data.
2S Sort the given data by two columns and filter it to show one department.
3M Present your team's awareness project and explain your own contribution.
3M Modify one part of your team's project as asked by the examiner and explain the change.
3M Explain how your team divided the work and resolved one disagreement.
3L Combine the given team members' slides into one consistent presentation and justify the edits you made.
3M Show the storyboard of your team project and explain how the final product follows it.
3M Replace one image in your team project with a properly licensed alternative and cite it.
3S Explain the target audience of your team's project and how the design suits it.
""",
viva="""
1 | What is the difference between Save and Save As?
1 | Why should heading styles be used instead of manual formatting?
1 | What is the difference between relative and absolute cell references?
2 | What does the href attribute of an anchor tag do?
2 | Why is an external stylesheet better than inline styles?
2 | Which chart type would you use to show the share of each category in a total, and why?
""",
oel="""
2 | Specification met: all requested elements are present and correct
2 | Design: consistent layout, readable fonts and suitable colours
2 | Efficiency: formulas or styles reused rather than repeated by hand
2 | Accuracy: results checked and free of errors
2 | Explanation: student can explain how each part was built
2 | Originality: own work with sources acknowledged
""",
proj="""
3 | Teamwork: roles were clear and every member contributed visibly
3 | Content: accurate, well-researched message suited to the audience
3 | Production quality: consistent design and clear visuals
3 | Presentation: confident delivery by all team members
3 | Citations: all images and facts properly acknowledged
3 | Reflection: honest account of each member's contribution
""",
)

course('GER151L',
clos="""
5 | Use measuring instruments such as the vernier caliper, screw gauge, multimeter and oscilloscope with correct technique. [P3 – Guided Response]
4 | Perform experiments to verify physical laws and build simple circuits, recording data and analysing results with error estimates. [P4 – Mechanism]
""",
weeks="""
1 | Measurement and errors: vernier caliper and screw gauge :: Measure the diameter of a wire with a screw gauge and compute the mean and its uncertainty :: Measure the dimensions of a cylinder with a vernier caliper and find its volume
1 | Simple pendulum and the value of g :: Record the time period for five lengths of a pendulum :: Plot length against T^2 and find g from the slope
1 | Using the digital multimeter :: Measure resistance, DC voltage and current in the given circuit :: Verify the colour-code values of five resistors with the multimeter
1 | Using the oscilloscope and function generator :: Measure the amplitude and frequency of a sine wave on the oscilloscope :: Compare the period read from the oscilloscope with the generator setting
1 | Newton's second law with a trolley and pulley :: Measure acceleration for four different hanging masses :: Plot force against acceleration and find the trolley mass
2 | Verification of Ohm's law :: Record voltage and current for a resistor and plot the V-I graph :: Determine the resistance from the slope and compare with the colour code
2 | Series and parallel resistor networks :: Build the given series-parallel network and measure the equivalent resistance :: Compare measured branch currents with calculated values
2 | Kirchhoff's voltage and current laws :: Build the two-loop circuit and measure all branch currents :: Verify KCL at two nodes and KVL around two loops
2 | Charging and discharging of a capacitor :: Record the capacitor voltage every 5 s while charging :: Find the time constant from the graph and compare with RC
2 | Characteristics of a p-n junction diode :: Record forward and reverse bias characteristics of a silicon diode :: Find the knee voltage from the plotted curve
2 | Half-wave and full-wave rectifiers :: Build a half-wave rectifier and sketch the output on the oscilloscope :: Build a bridge rectifier with a smoothing capacitor and measure the ripple
2 | Zener diode as a voltage regulator :: Plot the Zener breakdown characteristic :: Measure the output voltage of a Zener regulator for three load resistances
2 | Transistor as a switch :: Build a transistor switch that turns on an LED from a logic input :: Measure the base and collector currents in on and off states
2 | Magnetic field of a current-carrying coil :: Measure the field at the centre of a coil for five currents :: Plot field against current and compare with theory
""",
bp=LAB2,
exam="""
1S Measure the diameter of the given steel ball with a screw gauge, applying zero correction.
1M Find the value of g using a simple pendulum with at least four lengths.
1S Measure the given unknown resistance and DC voltage using the multimeter.
1M Measure the frequency and peak voltage of the given signal using the oscilloscope.
1M Measure the internal dimensions of the given beaker with a vernier caliper and compute its capacity.
1S Find the least count of the given vernier caliper and screw gauge.
1M Determine the acceleration of the trolley for two different masses and compare with Newton's second law.
1M Measure the volume of the given irregular solid using a vernier caliper and displacement and compare.
1S Measure the current through the given lamp at two supply voltages using the multimeter.
1M Compare the rise time of the given square wave on the oscilloscope at two time-base settings.
2M Verify Ohm's law for the given resistor and determine its resistance graphically.
2M Verify Kirchhoff's laws for the given circuit and report the percentage difference from theory.
2M Determine the time constant of the given RC circuit experimentally.
2L Build a full-wave bridge rectifier, observe the waveform with and without a filter capacitor and explain the difference.
2M Plot the forward characteristic of the given diode and find its dynamic resistance.
2M Build a Zener regulator and show that the output stays constant as the input changes.
2M Build a transistor switch that drives an LED and measure the saturation voltage.
2S Find the equivalent resistance of the given network experimentally and theoretically.
2M Measure the magnetic field of the given coil at three currents and compare with the formula.
2M Estimate the percentage error in your measurement of g and identify its main sources.
""",
viva="""
1 | What is the least count of an instrument and how does it limit accuracy?
1 | What is zero error and how is it corrected?
1 | Why is the multimeter connected in series to measure current?
2 | Why does the capacitor voltage rise quickly at first and then slowly?
2 | What is the function of the smoothing capacitor in a rectifier?
2 | Why is a Zener diode operated in reverse bias as a regulator?
""",
oel="""
2 | Experimental design: suitable method and circuit chosen for the open-ended task
2 | Data collection: enough readings, taken carefully with correct units
2 | Analysis: correct graphs, calculations and error estimates
2 | Conclusion: results compared with theory and differences explained
2 | Safety and handling: instruments used safely and correctly
2 | Explanation: student can justify the method chosen
""",
proj="""
2 | Mini-project circuit designed and built to the given specification
2 | Measurements recorded systematically with uncertainties
2 | Comparison of measured performance with theoretical expectations
2 | Report with diagrams, data tables, graphs and conclusions
2 | Demonstration of the working circuit and explanation of its behaviour
2 | Neat wiring and safe use of the power supply and instruments
""",
)

course('CMC112L',
clos="""
5 | Use an IDE, debugger and version control to build and test classes with constructors, static members and friends in multi-file C++ projects. [P3 – Guided Response]
4 | Implement classes with constructors, operator overloading, inheritance and polymorphism that meet a given specification. [P4 – Mechanism]
6 | Work in a team to design and demonstrate an object-oriented application, integrating each member's classes. [A3 – Value]
""",
weeks="""
1 | Classes, objects and multi-file projects :: Create a class Student in separate header and source files and test it from main() :: Add a validated setter for CGPA that rejects values outside 0 to 4
1 | Constructors, destructors and copy semantics :: Write a class with default, parameterised and copy constructors and print a message from each :: Show the difference between shallow and deep copy with a class holding a dynamic array
1 | Using the debugger with objects :: Inspect object members in the debugger while stepping through member functions :: Find the bug in the given class whose destructor deletes memory twice
1 | Static members and friend functions :: Count live objects with a static member that updates in constructors and destructors :: Write a friend function that compares private data of two classes
1 | Introduction to Git :: Initialise a repository, commit your class files and view the history :: Create a branch, change a function and merge it back
2 | Operator overloading :: Overload +, -, == and << for a class Money :: Overload [] with bounds checking for a class IntArray :: Overload the assignment operator for a class that manages a dynamic array
2 | Composition :: Build a class Computer composed of CPU, RAM and Storage objects :: Initialise member objects using a member initialiser list
2 | Inheritance :: Derive Manager from Employee and override the display function :: Trace constructor and destructor order in a three-level hierarchy
2 | Virtual functions and polymorphism :: Store different shapes in an array of base pointers and print their areas :: Add a new shape class without changing the existing loop
2 | Abstract classes :: Create an abstract class Account with pure virtual withdraw() and two concrete accounts :: Demonstrate that an abstract class cannot be instantiated
2 | Templates and exceptions :: Write a class template Pair and use it with two different types :: Throw and catch a custom exception for an invalid withdrawal :: Write a function template that returns the maximum element of an array of any type
3 | Team project: class design :: Draw the UML class diagram for the team project and agree the interfaces :: Set up a shared Git repository and assign classes to members
3 | Team project: implementation :: Implement and unit-test your assigned classes :: Merge your branch and resolve any conflicts with teammates
3 | Team project: demonstration :: Demonstrate the integrated application :: Explain your classes and how they interact with the rest of the system
""",
bp=LAB3,
exam="""
1S Write a class Book with private members, a parameterised constructor and a display function, in separate files.
1M Implement a class with a dynamically allocated array, a deep-copy constructor and a destructor, and test copying.
1M Write a class that uses a static member to generate unique IDs for each new object.
1M Use the debugger to find the bug in the given class and explain the fix.
1S Commit the given program to a Git repository and show the log with two commits.
1M Write a friend function that adds the private values of two different classes.
1M Write a class Distance (feet, inches) with getters, setters and input validation.
2M Overload +, < and << for a class Fraction and test them.
2L Implement a hierarchy Vehicle, Car and Bike with a virtual describe() and process an array of base pointers.
2M Implement an abstract class Shape with pure virtual area() and perimeter() and two derived classes.
2M Write a class template Box that stores a value and returns it, and use it with int and string.
2M Throw a custom exception when an invalid date is set and catch it in main().
2M Implement composition: a class Library containing an array of Book objects with add and search functions.
2S Show the order of constructor calls in the given inheritance hierarchy by printing messages.
3M Demonstrate your team project and explain the classes you wrote.
3M Add a new feature to your team project as asked by the examiner and commit it to the repository.
3M Show your team's Git history and explain how you resolved one merge conflict.
3L Extend your team's class hierarchy with a new derived class without modifying existing classes, and explain why this works.
3M Show the UML diagram of your team project and point out one change made during implementation.
3M Write a unit test for one of your team's classes and run it.
3S Explain how your team agreed on the interfaces between classes.
""",
viva="""
1 | What is the difference between a shallow copy and a deep copy?
1 | Why are class declarations usually placed in header files?
1 | What does git commit do and how is it different from git push?
2 | What is the role of the virtual keyword?
2 | Why should a base class have a virtual destructor?
2 | What is the difference between an abstract class and a concrete class?
""",
oel="""
2 | Object-oriented design: sensible classes, responsibilities and relationships
2 | Use of inheritance or composition where it fits the problem
2 | Correctness: program produces the required output for the test cases
2 | Robustness: exceptions handled and invalid input rejected
2 | UML diagram consistent with the implementation
2 | Explanation of design decisions during evaluation
""",
proj="""
3 | Team coordination: shared repository with commits from every member
3 | Integration: members' classes work together through agreed interfaces
3 | Functionality: required features work on the demonstration data
3 | Design quality: UML diagram, encapsulation and use of polymorphism
3 | Demonstration: each member explains their own classes
3 | Documentation: README with build steps and feature list
""",
)

course('CMC121L',
clos="""
5 | Use digital trainer kits, logic probes and simulation software to build and test logic circuits. [P3 – Guided Response]
4 | Implement combinational and sequential circuits from given specifications and verify their behaviour. [P4 – Mechanism]
6 | Work in a team to design, build and demonstrate a digital mini-project such as a counter display or traffic-light controller. [A3 – Value]
""",
weeks="""
1 | Introduction to the trainer kit and basic gates :: Verify the truth tables of AND, OR, NOT, NAND, NOR and XOR gates using ICs :: Identify the pin configuration of the 7400 and 7408 ICs from the datasheet
1 | Universal gates :: Implement AND, OR and NOT using only NAND gates :: Implement the XOR function using only NOR gates
1 | Logic simulation software :: Simulate a half adder in the simulator and verify its truth table :: Simulate De Morgan's theorems and compare the outputs
1 | Boolean simplification and implementation :: Simplify the given function with a K-map and implement it on the trainer :: Compare the gate count before and after simplification
1 | Binary adders :: Build a full adder using XOR, AND and OR gates :: Cascade two full adders to add 2-bit numbers
2 | Code converters :: Implement a binary-to-Gray code converter :: Implement a BCD-to-excess-3 converter
2 | Multiplexers and demultiplexers :: Implement a function of three variables using a 74151 multiplexer :: Cascade two 4-to-1 multiplexers to build an 8-to-1 multiplexer :: Build a 1-to-4 demultiplexer and verify its outputs
2 | Decoders and seven-segment displays :: Drive a seven-segment display using a 7447 decoder :: Implement a full adder using a 74138 decoder
2 | Comparators :: Build a 1-bit comparator from gates :: Use a 7485 IC to compare two 4-bit numbers
2 | Latches and flip-flops :: Build an SR latch with NAND gates and observe the invalid state :: Verify the behaviour of D and JK flip-flops using the 7474 and 7476 ICs
2 | Counters :: Build a 4-bit ripple counter with JK flip-flops :: Build a decade counter using the 7490 IC :: Build a 3-bit synchronous up counter with JK flip-flops and observe its outputs on LEDs
3 | Team mini-project: design :: Draw the block diagram and state diagram of the team's mini-project :: Simulate the design before wiring it
3 | Team mini-project: build :: Wire the circuit on the trainer and test each block :: Debug faults with the logic probe and record them
3 | Team mini-project: demonstration :: Demonstrate the working mini-project :: Explain your team's design choices and your own contribution
""",
bp=LAB3,
exam="""
1S Verify the truth table of the given gate IC and identify any faulty gate.
1M Implement F = A'B + AB'C using only NAND gates on the trainer.
1M Simulate the given circuit and write its truth table.
1M Simplify the given four-variable function and implement it with the minimum number of gates.
1S Identify the inputs, outputs and power pins of the given IC from its datasheet.
1M Build a full subtractor and verify its truth table.
1M Use a logic probe to locate the fault in the given wired circuit.
2M Implement the given three-variable function using a 4-to-1 multiplexer.
2M Display the digits 0 to 9 on a seven-segment display using a BCD decoder.
2L Design and build a 2-bit magnitude comparator from gates and verify all input combinations.
2M Build a 3-bit synchronous counter using JK flip-flops and show its count sequence.
2M Build a 4-bit shift register with D flip-flops and shift the pattern 1011 through it.
2M Build a binary-to-Gray code converter and verify it for all 4-bit inputs.
2S Verify the toggle behaviour of a JK flip-flop with J = K = 1.
3M Demonstrate your team mini-project and explain its state diagram.
3M Modify your mini-project to change its count sequence or timing as requested.
3M Explain how your team tested and debugged the mini-project.
3L Present the block diagram of your mini-project and justify the ICs chosen for each block.
3M Show the simulation of your mini-project and compare it with the hardware behaviour.
3M Locate a fault inserted by the examiner into your mini-project circuit.
3S Explain which part of the mini-project you wired and tested.
""",
viva="""
1 | Why are NAND and NOR called universal gates?
1 | What is the purpose of a K-map?
1 | What is the difference between a half adder and a full adder?
2 | What is the difference between a latch and a flip-flop?
2 | Why is a ripple counter slower than a synchronous counter?
2 | What does the enable input of a decoder do?
""",
oel="""
2 | Specification analysis: truth table or state table derived correctly
2 | Design: minimised logic and a sensible choice of ICs
2 | Implementation: neat wiring that works on the trainer
2 | Verification: all input combinations or states tested
2 | Simulation: design simulated before wiring
2 | Explanation: student can justify each design step
""",
proj="""
3 | Team planning: roles assigned and block diagram agreed
3 | Circuit design: state diagram, simplified equations and IC selection
3 | Hardware build: neat, working circuit on the trainer
3 | Testing: systematic testing of each block and of the whole system
3 | Demonstration: all members explain the design and their part
3 | Report: diagrams, truth tables, simulation results and conclusions
""",
)

course('CMC251L',
clos="""
5 | Use the debugger, test drivers and the STL to implement and test linear data structures such as lists, stacks and queues. [P3 – Guided Response]
4 | Implement queues, sorting algorithms, search trees, heaps and hash tables in C++ and apply them to given problems. [P4 – Mechanism]
6 | Work in a pair to build and demonstrate an application whose performance depends on the choice of data structure. [A3 – Value]
""",
weeks="""
1 | Arrays, dynamic arrays and the STL vector :: Implement a dynamic array class that doubles its capacity when full :: Compare insertion time of your class with std::vector for 100,000 elements
1 | Singly linked lists :: Implement insert at head, insert at tail and delete by value :: Reverse a singly linked list in place
1 | Doubly and circular linked lists :: Implement a doubly linked list with forward and backward traversal :: Solve the Josephus problem using a circular linked list
1 | Stacks :: Implement a stack using a linked list :: Check balanced brackets in an expression using your stack
1 | Stack applications :: Convert an infix expression to postfix :: Evaluate a postfix expression
2 | Queues :: Implement a circular queue using an array :: Simulate a bank queue with random arrivals and report the average waiting time
2 | Recursion and sorting :: Implement merge sort and count the comparisons :: Implement quick sort with a median-of-three pivot :: Implement insertion sort and compare its comparisons with merge sort on sorted input
2 | Binary search trees :: Implement BST insertion, search and inorder traversal :: Implement deletion of a node with two children
2 | AVL trees :: Implement left and right rotations :: Insert a sequence of keys into an AVL tree and print it after each insertion
2 | Heaps and priority queues :: Implement a min-heap with insert and extract-min :: Implement heap sort using your heap
2 | Hash tables :: Implement a hash table with chaining :: Compare linear probing and chaining for the same key set :: Implement a hash map that stores word frequencies of a text file
3 | Pair project: design :: Choose the data structures for the pair project and justify them in writing :: Prepare test data sets of increasing size
3 | Pair project: implementation :: Implement and integrate the pair project modules :: Measure running time on the test data sets
3 | Pair project: demonstration :: Demonstrate the pair project :: Present the timing results and explain the choice of data structures
""",
bp=LAB3,
exam="""
1S Implement a function that removes duplicates from a sorted std::vector in place.
1M Implement a singly linked list with insert at a given position and display.
1M Implement a stack and use it to reverse the words of a sentence.
1M Use the debugger to fix the given linked list deletion function.
1M Convert the given infix expression to postfix using your stack and print each step.
1S Write a test driver that checks the size, push and pop of a stack class.
1M Implement a doubly linked list function that deletes all nodes with a given value.
2M Implement a circular queue and show the front and rear indices after a given sequence of operations.
2M Implement merge sort and sort an array of 20 random integers.
2L Implement a BST with insert, delete and the three depth-first traversals.
2M Insert the given keys into an AVL tree and show the rotations performed.
2M Implement a min-heap and use it to print the k smallest elements of an array.
2M Implement a hash table with linear probing and show the table after the given insertions.
2M Find the height and number of leaves of a binary tree recursively.
2S Implement level-order traversal of a binary tree using a queue.
3M Demonstrate your pair project and explain which data structure gave the best performance.
3M Add a new query to your pair project as asked by the examiner.
3M Explain how you and your partner divided the implementation and tested the integration.
3L Present your project's timing graph and explain the growth in terms of time complexity.
3M Replace the data structure in one module of your pair project and compare the running time.
3M Run your pair project on the examiner's data set and explain the output.
3S Explain one design decision you and your partner disagreed on and how you resolved it.
""",
viva="""
1 | What is the advantage of a linked list over an array?
1 | How does a stack help in checking balanced brackets?
1 | Why does a dynamic array double its capacity rather than grow by one?
2 | When does a BST degenerate into a linked list?
2 | What is the balance factor of a node in an AVL tree?
2 | What is a collision in hashing and how is it handled?
""",
oel="""
2 | Choice of data structure justified for the open-ended problem
2 | Correct implementation of the required operations
2 | Testing with small and large inputs
2 | Time complexity of the main operations stated and explained
2 | Clean, modular code with meaningful names
2 | Explanation of alternatives considered
""",
proj="""
3 | Work division: both partners implemented and can explain distinct modules
3 | Data structure choice justified with measurements
3 | Functionality: all required operations work correctly
3 | Performance evaluation: timing results on increasing input sizes
3 | Demonstration and answers to questions on the design
3 | Report: design, results table and conclusions
""",
)

course('CMC222L',
clos="""
5 | Use an assembler, linker and debugger to write and trace x86 programs for data movement, arithmetic, I/O and branching. [P3 – Guided Response]
4 | Implement assembly programs using arithmetic, branching, loops, procedures, the stack and interrupts for given tasks. [P4 – Mechanism]
""",
weeks="""
1 | Introduction to the assembler, emulator and debugger :: Assemble and run a program that prints a message using DOS interrupts :: Single-step the program and record register values after each instruction
1 | Registers, data movement and addressing modes :: Move data between registers and memory using direct and indirect addressing :: Swap two memory variables using XCHG
1 | Arithmetic instructions and flags :: Add and subtract 16-bit numbers and record the flags after each operation :: Multiply and divide unsigned numbers and display the result
1 | Input and output with interrupts :: Read a character and display its ASCII code :: Read a string and display it in reverse
1 | Conditional jumps and comparisons :: Compare two numbers and display the larger :: Check whether an input character is upper case, lower case or a digit
2 | Loops :: Display the numbers 0 to 9 using the LOOP instruction :: Sum the elements of a byte array
2 | Arrays and string instructions :: Find the largest element of an array :: Copy a string using MOVSB and REP
2 | Procedures and the stack :: Write a procedure that converts a binary number to decimal and displays it :: Pass parameters to a procedure using the stack
2 | Bit manipulation :: Count the number of 1 bits in a register using shifts :: Use AND, OR and XOR to set, clear and toggle given bits
2 | Multiplication tables and nested loops :: Print the multiplication table of a number entered by the user :: Print a triangle of asterisks using nested loops
2 | Macros and modular programs :: Define macros for printing a string and a new line :: Split a program into two modules and link them
2 | Video memory and BIOS interrupts :: Display coloured text by writing directly to video memory :: Clear the screen and move the cursor using BIOS interrupts
2 | Calling assembly from C :: Write an assembly function that adds two integers and call it from C :: Inspect the generated assembly of a simple C loop
2 | Sorting in assembly :: Sort an array with bubble sort in assembly :: Search a sorted array for a value entered by the user
""",
bp="LP1:1 LP2:1 LP3:2 LP4:2 LP5:2 LP6:2 LR1:1 LR2:1 LR3:2 LR4:2 OEL1:2 P1:2 V1:1,2 M1:1,2 F1:1,2",
exam="""
1S Write a program that reads two single-digit numbers and displays their sum.
1M Trace the given program in the debugger and report the values of AX, BX and the flags after each instruction.
1M Write a program that reads a lowercase letter and displays it in uppercase.
1M Write a program that checks whether an input number is even or odd.
1S Explain the effect of the given four instructions on the carry and zero flags.
1M Write a program that reads two characters and displays them in alphabetical order.
1M Write a program that displays the ASCII codes of the characters of a string in hexadecimal.
1S Write a program that multiplies two numbers entered by the user using MUL and shows the result.
1M Write a program that reads a string and counts its vowels.
1M Write a program that swaps the contents of two arrays of five bytes.
2M Write a procedure that displays a 16-bit number in decimal and call it for three values.
2L Write a program that sorts an array of ten numbers in ascending order and displays it.
2M Write a program that finds the factorial of a number using a recursive procedure.
2M Write a program that counts the 1 bits in a number read from the user.
2M Write a program that reverses a string using the stack.
2M Write a macro that prints a string and use it to print a menu.
2M Write a program that displays a number in binary using shifts.
2S Write a program that clears the screen and prints your name at row 10, column 30.
2M Write an assembly routine that computes the sum of an array and call it from C.
2M Write a program that searches an array for a value and displays its position.
2M Write a program that converts a hexadecimal digit typed by the user to binary.
""",
viva="""
1 | What is the role of the instruction pointer?
1 | What happens to the carry flag when an unsigned addition overflows?
1 | Why must DS be initialised in a program that uses data variables?
2 | How do PUSH and POP change the stack pointer?
2 | What is the difference between a macro and a procedure?
2 | How does the LOOP instruction use the CX register?
""",
oel="""
2 | Problem analysis and algorithm before coding
2 | Correct use of registers, memory and the stack
2 | Working program tested on several inputs
2 | Efficient use of instructions and procedures
2 | Comments explaining each logical block
2 | Explanation of the program flow during evaluation
""",
proj="""
2 | Feature set: menu-driven assembly program meeting the project brief
2 | Modular design with procedures and macros
2 | Correct input handling and output formatting
2 | Testing evidence with screenshots of runs
2 | Demonstration and answers on the code
2 | Documentation of procedures, registers used and limitations
""",
)

course('AIC231L',
clos="""
5 | Use Python, Jupyter notebooks, NumPy, pandas and Matplotlib to load, clean and explore data. [P3 – Guided Response]
4 | Implement data processing pipelines and classical AI search algorithms in Python for given problems. [P4 – Mechanism]
6 | Work in a team to build and present a small AI application on a real dataset. [A3 – Value]
""",
weeks="""
1 | Python and Jupyter basics :: Write functions that compute the mean, median and mode of a list without libraries :: Use list and dictionary comprehensions to count word frequencies in a paragraph
1 | NumPy arrays :: Create arrays and perform element-wise operations and broadcasting :: Compute the dot product and matrix inverse with NumPy and verify the result
1 | pandas DataFrames :: Load a CSV of student results and compute group averages by program :: Handle missing values by dropping and by filling with the mean
1 | Data visualisation :: Plot a histogram, a box plot and a scatter plot of the given dataset :: Customise titles, labels and legends for a publication-quality figure
1 | Data cleaning :: Detect and remove duplicate rows and outliers :: Encode categorical columns with one-hot encoding
2 | Object-oriented Python :: Write a class Agent with sense and act methods for a vacuum world :: Write a class that wraps a dataset with load and summary methods
2 | Uninformed search :: Implement breadth-first search on a graph of cities :: Implement depth-first search and compare the paths found
2 | Informed search :: Implement A* search on a grid with obstacles :: Compare the nodes expanded by A* with two different heuristics :: Implement greedy best-first search on the same grid and compare the path cost with A*
2 | Local search :: Solve the 8-queens problem with hill climbing :: Add random restarts and compare success rates
2 | Constraint satisfaction :: Solve a map-colouring problem with backtracking :: Add forward checking and compare the number of backtracks
2 | Game playing :: Implement minimax for tic-tac-toe :: Add alpha-beta pruning and count the nodes saved :: Add a depth limit and an evaluation function to minimax for a larger board
3 | Team project: dataset and goal :: Choose a dataset and define the question your team will answer :: Clean and explore the dataset and share a notebook
3 | Team project: build :: Implement the team's analysis or search-based application :: Review a teammate's notebook and suggest improvements
3 | Team project: presentation :: Present the team's findings with visualisations :: Explain your contribution and the limitations of the results
""",
bp=LAB3,
exam="""
1S Write a function that returns the second most frequent word in a text.
1M Load the given CSV with pandas and report the mean, median and standard deviation of each numeric column.
1M Plot the distribution of the given column and describe its shape.
1M Clean the given dataset by handling missing values and duplicates, and explain your choices.
1S Create a 4x4 NumPy array of random integers and compute the row sums and column means.
1M Group the given sales data by region and month and plot the totals.
2M Implement BFS to find the shortest path between two given nodes of a graph.
2L Implement A* search on the given grid and display the path found.
2M Implement minimax for the given small game tree and report the chosen move.
2M Solve the given CSP with backtracking search and print the assignment.
2M Implement hill climbing for the given optimisation problem and report the result of five runs.
2M Implement DFS with a depth limit and show the order in which nodes are visited.
2S Write a heuristic for the 8-puzzle and show that it is admissible.
3M Present your team project notebook and explain the main finding.
3M Extend your team project with one additional analysis requested by the examiner.
3M Explain how your team divided the work and reviewed each other's code.
3L Discuss the limitations and possible biases in your team project's dataset and results.
3M Re-run your team's notebook from scratch and show that it reproduces the results.
3M Add one new visualisation to your team project that answers a follow-up question.
3S Explain how your team kept its notebooks in sync.
1M Read the given JSON file into a DataFrame and flatten the nested fields.
""",
viva="""
1 | What is the difference between a Python list and a NumPy array?
1 | How does broadcasting work in NumPy?
1 | Why should missing values be handled before analysis?
2 | Why is BFS guaranteed to find the shortest path in an unweighted graph?
2 | What makes a heuristic admissible?
2 | How does alpha-beta pruning reduce the search?
""",
oel="""
2 | Problem formulation: states, actions and goal defined clearly
2 | Choice of algorithm justified for the open-ended problem
2 | Correct, readable implementation in a notebook
2 | Experimental comparison with results shown in a table or plot
2 | Interpretation of results and limitations
2 | Explanation during evaluation
""",
proj="""
3 | Team organisation: clear roles and shared, versioned notebooks
3 | Data preparation: cleaning and exploration documented
3 | Technical work: correct implementation of the chosen method
3 | Results: clear visualisations that answer the team's question
3 | Presentation: every member explains their part
3 | Reflection on limitations, bias and ethical use of the data
""",
)

course('CMC241L',
clos="""
5 | Use the Linux shell, system utilities and the C compiler to explore processes, files and system resources. [P3 – Guided Response]
4 | Implement programs that use system calls for process creation, inter-process communication, threads and synchronisation. [P4 – Mechanism]
""",
weeks="""
1 | Linux shell basics :: Navigate the file system and create, copy and remove files and directories :: Use pipes and redirection to count the lines containing a word in a log file
1 | File permissions and users :: Change permissions with chmod using symbolic and octal modes :: Create a user and a group and test access to a shared directory
1 | Shell scripting :: Write a script that backs up a directory with a date-stamped name :: Write a script that reports the ten largest files in a directory
1 | Process monitoring :: Use ps, top and kill to inspect and terminate processes :: Run a job in the background and bring it to the foreground
1 | Compiling C programs and using make :: Compile a multi-file C program using a Makefile :: Use gdb to find a segmentation fault in the given program
2 | Process creation with fork and exec :: Create a child process with fork and print the PIDs of parent and child :: Use exec to run ls from a child process and wait for it in the parent
2 | Pipes :: Send a message from parent to child through a pipe :: Implement ls | wc -l using pipe, fork and dup2
2 | Signals :: Handle SIGINT with a custom handler :: Use alarm to stop a long-running loop after five seconds
2 | POSIX threads :: Create four threads that each print their ID :: Compute the sum of a large array with threads and compare with the serial time
2 | Race conditions and mutexes :: Demonstrate a race condition on a shared counter :: Fix the race with a mutex and verify the result
2 | Semaphores :: Solve the producer-consumer problem with semaphores :: Show what happens when the semaphores are initialised incorrectly
2 | CPU scheduling simulation :: Simulate FCFS and SJF scheduling and compute average waiting time :: Simulate round robin with two time quanta and compare
2 | Memory management :: Simulate first-fit and best-fit allocation :: Simulate FIFO and LRU page replacement and count page faults
2 | Deadlock :: Implement the Banker's algorithm safety check :: Create a deadlock with two mutexes and then prevent it by lock ordering
""",
bp="LP1:1 LP2:1 LP3:2 LP4:2 LP5:2 LP6:2 LR1:1 LR2:1 LR3:2 LR4:2 OEL1:2 P1:2 V1:1,2 M1:1,2 F1:1,2",
exam="""
1S Use shell commands to find all .c files modified in the last two days in your home directory.
1M Write a shell script that counts files of each extension in a directory.
1M Set permissions so that only the owner can modify a file and the group can only read it, and verify.
1M Use ps and kill to find and terminate the given runaway process.
1S Write a Makefile for the given three-file C program.
1M Use gdb to locate and fix the crash in the given C program.
1M Write a shell script that monitors a directory and reports files larger than 1 MB.
1S Use grep and sort to list the five most frequent IP addresses in the given log file.
1M Write a shell script that adds three users from a text file and sets their home directories.
1M Write a shell script that rotates log files larger than 5 MB and keeps the last three copies.
2M Write a program that creates three child processes and waits for all of them.
2L Write a program in which the parent sends numbers to the child through a pipe and the child returns their sum.
2M Write a multithreaded program that searches an array for a value using four threads.
2M Fix the race condition in the given multithreaded program using a mutex.
2M Implement the producer-consumer problem with a bounded buffer of size 5.
2M Simulate round robin scheduling for the given processes and print the Gantt chart.
2M Simulate LRU page replacement for the given reference string and three frames.
2M Apply the Banker's algorithm to the given state and report whether it is safe.
2S Write a program that ignores SIGINT for ten seconds and then restores the default action.
2M Implement first-fit memory allocation for the given requests and show the free list.
2M Write a program that runs a command given on its command line in a child process.
2M Demonstrate a deadlock between two threads and prevent it by ordering lock acquisition.
""",
viva="""
1 | What is the difference between a process and a program?
1 | What does the chmod 750 command mean?
1 | What is a zombie process?
2 | Why is a mutex needed when two threads update a shared variable?
2 | What does fork return in the parent and in the child?
2 | What are the four necessary conditions for deadlock?
""",
oel="""
2 | Problem analysis and choice of system calls
2 | Correct implementation of process or thread coordination
2 | Testing that shows the program behaves correctly under concurrency
2 | Error handling for failed system calls
2 | Measurement or comparison of results where relevant
2 | Explanation during evaluation
""",
proj="""
2 | Mini shell or simulator implemented to the project brief
2 | Correct use of fork, exec, pipes or threads
2 | Robustness: errors handled and resources released
2 | Testing evidence on several scenarios
2 | Demonstration and answers on the design
2 | Report describing the design and its limitations
""",
)
