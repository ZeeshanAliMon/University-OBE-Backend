"""First-semester theory courses (common to BSCS, BSAI and BSSE)."""
from ._dsl import course

course('CMC111',
clos="""
2 | Explain the structure of a C++ program, primitive data types, operators and the edit-compile-execute cycle, and express algorithms as pseudocode and flowcharts. [C2 – Understand]
3 | Apply selection and repetition structures to solve computational problems in C++. [C3 – Apply]
3 | Apply functions, recursion, arrays and pointers to write modular C++ programs for given problems. [C3 – Apply]
4 | Design and implement a menu-driven C++ application that stores records in structures and text files. [C6 – Create]
""",
weeks="""
1 | Computers and problem solving: algorithms, pseudocode and flowcharts
1 | Structure of a C++ program, compiling, linking and using the IDE
1 | Variables, data types, constants, operators and expressions
1 | Console input/output, type casting and operator precedence
2 | Selection: if, if-else, nested if and the switch statement
2 | Logical operators, short-circuit evaluation and common selection patterns
2 | Repetition with while and do-while: counter and sentinel control
2 | for loops, nested loops, break and continue
3 | Functions: prototypes, parameters and return values
3 | Scope, pass by value, pass by reference and default arguments
3 | Recursion and recursive problem solving
3 | One-dimensional arrays: linear search and bubble sort
3 | Two-dimensional arrays and C-strings
3 | Pointers, pointer arithmetic and dynamic memory allocation
4 | Structures and arrays of structures
4 | Text file input/output and building a menu-driven application
""",
bp="A1:1 A2:2 A3:3,4 Q1:1 Q2:2 Q3:3 CP1:3,4 M1:1,2 F1:1,2,3,4",
bank="""
1S Draw a flowchart that reads a temperature in Celsius and prints its Fahrenheit equivalent.
1S Write pseudocode to find the largest of three numbers entered by the user.
1S List the C++ primitive data types and state the typical size and range of each.
1S Evaluate 7 + 3 * 2 % 4 - 10 / 4 in C++ step by step, showing the value of every sub-expression.
1M Explain the edit, preprocess, compile, link and execute stages of building a C++ program with a labelled diagram.
1S Identify and correct the syntax errors in the given eight-line C++ program.
1M Write a C++ program that reads the radius of a circle and prints its area and circumference to two decimal places.
1S Differentiate between implicit and explicit type casting with one example of each.
1M Write a program that reads a number of seconds and prints it as hours, minutes and seconds.
1S Predict the output of the given program that mixes integer and floating-point division.
1M Convert the given flowchart for computing a student's grade into equivalent C++ code.
1S Explain the purpose of #include, using namespace std and main() in a C++ program.
1M Write a program that reads the marks of three quizzes and prints their total and average to one decimal place.
1M Write a program that swaps two integers with and without a third variable and prints both results.
1L Design an algorithm, as a flowchart and as pseudocode, that computes an electricity bill from the given slab rates.
2S Write a C++ loop that prints every even number between two integers entered by the user.
2S Rewrite the given nested if-else block as an equivalent switch statement.
2M Write a program that reads marks out of 100 and prints the grade using the university's grading bands.
2M Write a program that reads integers until the user enters 0 and prints their sum, count and average.
2M Use nested loops to print a right-angled triangle of asterisks with n rows, where n is entered by the user.
2S Trace the given while loop and state how many times its body runs and the final value of count.
2M Write a program that checks whether a number entered by the user is prime.
2M Write a program that prints the multiplication table of a number from 1 to 12 using a for loop.
2S Explain the difference between while and do-while loops with an example where their results differ.
2M Write a program that reads a positive integer and prints the sum of its digits and its reverse.
2L Write a menu-driven calculator that repeats until the user chooses Exit, using switch inside a do-while loop.
2M Write a program that prints all Armstrong numbers between 100 and 999.
2M Write a program that reads ten numbers and counts how many are positive, negative and zero.
2S Find the logical error in the given loop that is meant to sum 1 to n, and correct it.
2L Dry-run the given nested-loop program and show the value of i, j and sum after each iteration.
3M Write a recursive function that returns the nth Fibonacci number and trace the calls for n = 5.
3M Write a function that takes an array of n integers and returns the index of its largest element.
3M Write a function swapValues that exchanges two integers using pass by reference, and call it from main().
3L Implement bubble sort on an array of 10 integers and show the array after each pass.
3M Store marks of 5 students in 3 subjects in a 2D array and print each student's total and the class average.
3M Write a function that counts the vowels in a C-string passed to it.
3S Explain the difference between pass by value and pass by reference with a short code example.
3M Using pointer notation only, write a function that reverses an array in place.
3L Dynamically allocate an array of size n, read n values, print their average and release the memory correctly.
3M Write a recursive function to compute x raised to the power n and state its base case.
3S Predict the output of the given program that passes an array to a function which modifies it.
4L Define a struct Book with title, author, price and quantity, and write a function that lists books above a given price.
4L Design a menu-driven program that adds, searches and lists student records stored in an array of structures.
4M Read student names and marks from a text file and write the names of those who passed to a second file.
4L Extend the given contact-book program so that it saves records to a file on exit and loads them on start-up.
4M Write a function that sorts an array of Employee structures by salary in descending order.
4M Explain how ifstream and ofstream read and write text files, including how to check that a file opened.
4L Design the structures and function prototypes for a library issue-and-return system and justify your decomposition.
""",
proj="""
3 | Modular design: program split into well-named functions with clear parameters and return values
3 | Correct use of arrays and loops to process records without hard-coded limits
4 | Data kept in structures and saved to and loaded from a text file between runs
4 | Menu-driven interface with input validation and meaningful error messages
4 | Working demonstration: all required features run correctly on the instructor's test data
3 | Code readability: consistent indentation, meaningful identifiers and useful comments
""",
)

course('GER111',
clos="""
1 | Describe the components of a computer system, system and application software, networks and the Internet. [C2 – Understand]
5 | Use word processing, spreadsheet, presentation and online collaboration tools to produce documents and analyse data. [C3 – Apply]
8 | Explain cyber safety, privacy, intellectual property and the social impact of ICT in Pakistan and globally. [C2 – Understand]
""",
weeks="""
1 | Introduction to ICT: history, generations and types of computers
1 | Hardware: processor, memory, storage and input/output devices
1 | Number representation, data units and how data is stored
1 | Software: operating systems, utilities and application software
1 | Computer networks: LAN, WAN, topologies and network devices
1 | The Internet, the web, browsers, search engines and email
2 | Word processing: styles, tables, references and mail merge
2 | Spreadsheets: formulas, relative and absolute references
2 | Spreadsheet functions: IF, VLOOKUP, COUNTIF and SUMIF
2 | Charts, sorting, filtering and basic data analysis in spreadsheets
2 | Presentation design: layouts, visuals and delivery tips
2 | Cloud storage and online collaboration tools
3 | Information security basics: malware, phishing and passwords
3 | Privacy, intellectual property, copyright and plagiarism
3 | Digital citizenship, e-commerce and e-governance in Pakistan
3 | Social and environmental impact of ICT, e-waste and the digital divide
""",
bp="A1:1 A2:2 A3:3 Q1:1 Q2:2 Q3:3 CP1:2,3 M1:1,2 F1:1,2,3",
bank="""
1S List four input devices and four output devices and state one use of each.
1S Differentiate between RAM and ROM in terms of volatility, purpose and typical size.
1M Explain the fetch-decode-execute cycle of the processor with a labelled diagram.
1S Convert 45 (decimal) to binary and 10110110 (binary) to decimal, showing your working.
1M Compare system software and application software, giving two examples of each.
1S State the functions of an operating system.
1M Compare LAN, MAN and WAN in terms of coverage, speed, ownership and examples.
1M Draw star, bus and ring topologies and state one advantage and one disadvantage of each.
1S Explain the roles of a router, a switch and a modem in a home network.
1M Describe how a search engine finds and ranks web pages, and write three advanced search queries using operators.
1S Expand URL, HTTP, DNS and ISP and state the purpose of each.
1M Explain how an email travels from sender to receiver, naming the protocols involved.
1M Compare HDD, SSD and USB flash storage in terms of speed, cost per GB and durability.
1S Arrange bit, byte, KB, MB, GB and TB in order and state how many bytes are in 2 GB.
1L Describe the generations of computers with the key technology and one example of each generation.
2S Write a spreadsheet formula that awards "Pass" if the value in B2 is at least 50 and "Fail" otherwise.
2M Given a marks sheet, write formulas for each student's total, percentage and class rank.
2S Explain the difference between relative and absolute cell references with an example of copying a formula.
2M Use VLOOKUP to fetch a product's price from a price table given its code, and explain each argument.
2M Write COUNTIF and SUMIF formulas to count students above 60 and total the fees of a given program.
2M Describe the steps to create a mail merge that sends personalised letters to 50 applicants.
2S State three rules of good slide design and one common mistake to avoid.
2M Describe how to insert an automatic table of contents and captions in a long report.
2M Recommend a suitable chart type for each of the three given data sets and justify your choice.
2L From the given monthly sales data, describe how you would sort, filter and chart the data to identify the best month.
2S Name three cloud storage services and two ways of sharing a document securely.
2M Explain how version history and comments support collaborative editing of a shared document.
2L Plan a ten-slide presentation on a given topic, stating the content and visual of each slide.
2S Write the spreadsheet formula to compute the average of C2:C40 excluding blank cells and explain it.
2M Describe conditional formatting and give two examples where it helps a reader understand data.
3S Define phishing and list four signs that an email may be a phishing attempt.
3M Explain the difference between a virus, a worm and a Trojan horse with an example of each.
3M Discuss five habits that protect a student's online accounts and personal data.
3M Explain copyright and fair use, and discuss whether copying images from the web into a report is acceptable.
3M Define plagiarism and explain how proper citation avoids it.
3L Discuss the benefits and risks of e-governance services such as online tax filing and NADRA services in Pakistan.
3M Explain the digital divide and suggest two measures to reduce it in rural Pakistan.
3S What is two-factor authentication and why is it more secure than a password alone?
3M Discuss the environmental impact of e-waste and how individuals can dispose of old devices responsibly.
3L Case study: a classmate shares exam answers in a WhatsApp group. Discuss the ethical and academic issues involved.
3M Explain how social media platforms collect personal data and what privacy settings a user should review.
3M Discuss two positive and two negative effects of ICT on employment in Pakistan.
3S Explain what a software licence is and the difference between proprietary and open-source software.
3M Discuss how fake news spreads on social media and three ways a reader can verify a story before sharing it.
3S State two provisions of Pakistan's Prevention of Electronic Crimes Act (PECA) 2016 that affect ordinary users.
3M Explain the risks of using public Wi-Fi for online banking and how a VPN or HTTPS reduces them.
""",
proj="""
2 | Spreadsheet model with correct formulas, references and functions for the given data set
2 | Charts and conditional formatting that make the findings easy to read
2 | Report formatted with styles, captions, a table of contents and references
3 | Discussion of privacy and ethical issues in collecting and sharing the survey data
3 | Proper citation of every source with no copied text
2 | Short slide deck summarising the findings with clear visuals
3 | Informed-consent statement and anonymisation of respondents in the survey form
""",
)

course('GER121',
clos="""
7 | Apply the rules of grammar, sentence structure and punctuation to write clear and correct sentences. [C3 – Apply]
10 | Read and summarise academic and general texts independently, identifying main ideas and supporting details. [C2 – Understand]
7 | Write coherent paragraphs, formal emails, letters and short reports suited to purpose and audience. [C3 – Apply]
7 | Deliver a short, well-organised oral presentation using appropriate language and delivery skills. [A2 – Respond]
""",
weeks="""
1 | Parts of speech and their functions in a sentence
1 | Tenses and subject-verb agreement
1 | Sentence types: simple, compound, complex and compound-complex
1 | Punctuation, capitalisation and common errors
1 | Active and passive voice, direct and indirect speech
2 | Reading strategies: skimming, scanning and close reading
2 | Vocabulary building: context clues, prefixes, suffixes and dictionary use
2 | Identifying main ideas, supporting details and the writer's purpose
2 | Summarising and paraphrasing texts
3 | Paragraph structure: topic sentence, unity and coherence
3 | Formal and informal emails and letters
3 | Writing applications, CVs and cover letters
3 | Short reports and memos
4 | Planning and structuring an oral presentation
4 | Delivery skills: voice, body language and visual aids
4 | Student presentations and peer feedback
""",
bp="A1:1 A2:2,3 Q1:1 Q2:2 Q3:3 PR1:4 CPt1:4 M1:1,2 F1:1,2,3,4",
bank="""
1S Correct the subject-verb agreement errors in the given ten sentences.
1S Fill in the blanks with the correct tense of the verbs given in brackets.
1S Punctuate the given paragraph, adding capital letters, commas, apostrophes and full stops where needed.
1M Combine the given pairs of simple sentences into compound or complex sentences using suitable conjunctions.
1S Change the given five sentences from active to passive voice.
1M Convert the given dialogue into indirect speech.
1S Identify the part of speech of each underlined word in the given passage.
1M Rewrite the given paragraph to remove sentence fragments and run-on sentences.
1S Correct the misuse of its/it's, their/there/they're and your/you're in the given sentences.
1M Identify and classify each of the given sentences as simple, compound, complex or compound-complex.
1S Use each of the following words in a sentence that shows its meaning: affect, effect, accept, except.
1M Edit the given 120-word email for grammar, punctuation and tense consistency.
1S Write five sentences in the present perfect tense describing your first week at university.
1M Rewrite the given instructions in the passive voice suitable for a laboratory manual.
2M Read the given passage and answer the comprehension questions in your own words.
2M Summarise the given 400-word article in about 100 words.
2S Find the meaning of the five underlined words from context and write a synonym for each.
2M Paraphrase the given paragraph without changing its meaning or copying phrases.
2S Identify the topic sentence and two supporting details in the given paragraph.
2M Read the given opinion piece and state the writer's purpose, main argument and tone.
2S Form new words from the given roots using appropriate prefixes and suffixes.
2M Scan the given timetable and answer the five questions as quickly as possible.
2M Distinguish facts from opinions in the given newspaper extract.
2L Read the given passage on climate change in Pakistan and write a summary followed by your response.
2S Explain the difference between skimming and scanning with an example of when to use each.
2M Make notes from the given lecture transcript using a clear outline format.
3M Write a paragraph of 150 words on the importance of time management for university students.
3M Write a formal email to the course coordinator requesting a change of section, giving reasons.
3L Write a cover letter applying for a summer internship at a software house.
3M Write a complaint letter to the hostel warden about frequent power outages.
3M Write a memo informing students about the new library timings.
3L Write a short report on a campus event you attended, with headings.
3M Draft a one-page CV for a first-year computing student.
3S Rewrite the given informal message in a formal tone.
3M Write a paragraph comparing online and classroom learning, using suitable transitions.
3M Write an email to a lecturer apologising for a missed deadline and requesting an extension, in a polite formal tone.
3L Write a 200-word report to the student affairs office recommending improvements to the campus cafeteria.
4L Prepare the outline of a five-minute presentation on a social issue, with an introduction, three points and a conclusion.
4M Explain how a speaker can use voice, eye contact and visual aids to keep an audience engaged.
4M Write the opening and closing of a presentation on digital literacy, showing how you would engage the audience.
4M Describe how you would prepare for audience questions after a presentation and handle one you cannot answer.
4M Write the script of a two-minute self-introduction for a job interview panel.
""",
pres="""
4 | Content: relevance, accuracy and depth of the points presented
4 | Organisation: clear introduction, logical sequence and a memorable conclusion
4 | Delivery: clarity, pace, eye contact and use of visual aids
4 | Language: correct grammar, appropriate vocabulary and fluency
4 | Handling questions: clear and confident answers to audience questions
""",
part="""
4 | Class participation: contribution to discussions, reading circles and peer-feedback activities
4 | Class participation: regular, prepared and constructive participation in speaking activities
4 | Class participation: active involvement in group reading, role plays and discussions
""",
)

course('GER131',
clos="""
1 | Describe functions, limits and continuity, and evaluate limits using algebraic techniques. [C2 – Understand]
2 | Apply differentiation rules to compute derivatives of algebraic, trigonometric, exponential and logarithmic functions. [C3 – Apply]
3 | Analyze the behaviour of functions and solve optimisation and related-rates problems using derivatives. [C4 – Analyze]
2 | Apply techniques of integration to evaluate integrals and to find areas and volumes. [C3 – Apply]
""",
weeks="""
1 | Real numbers, functions, domain, range and graphs
1 | Limits: definition, limit laws and one-sided limits
1 | Limits at infinity and continuity
2 | The derivative as a rate of change and as the slope of a tangent
2 | Differentiation rules: product, quotient and chain rule
2 | Derivatives of trigonometric, exponential and logarithmic functions
2 | Implicit differentiation and higher-order derivatives
3 | Increasing and decreasing functions, first and second derivative tests
3 | Concavity, inflection points and curve sketching
3 | Optimisation problems
3 | Related rates and L'Hopital's rule
4 | Antiderivatives and the indefinite integral
4 | Definite integral and the Fundamental Theorem of Calculus
4 | Integration by substitution and by parts
4 | Area between curves
4 | Volumes of solids of revolution: disc and shell methods
""",
bp="A1:1 A2:2 A3:3,4 Q1:1 Q2:2 Q3:3 Q4:4 M1:1,2 F1:1,2,3,4",
bank="""
1S Find the domain and range of f(x) = sqrt(9 - x^2).
1S Evaluate the limit of (x^2 - 9)/(x - 3) as x approaches 3.
1M Evaluate the limit of (sqrt(x + 4) - 2)/x as x approaches 0 by rationalising.
1S Evaluate the limit of (3x^2 - 5x + 1)/(2x^2 + 7) as x approaches infinity.
1M Determine whether the given piecewise function is continuous at x = 2, justifying each step.
1S Find the left-hand and right-hand limits of |x - 1|/(x - 1) at x = 1 and state whether the limit exists.
1M For f(x) = 2x + 3 and g(x) = x^2 - 1, find f(g(x)), g(f(x)) and the domain of each.
1S Evaluate the limit of sin(5x)/x as x approaches 0.
1M Find the value of k that makes the given piecewise function continuous everywhere.
1S Sketch the graph of y = |x - 2| + 1 and state its domain and range.
1M Use the Intermediate Value Theorem to show that x^3 - 4x + 1 = 0 has a root between 0 and 1.
1S Find the vertical and horizontal asymptotes of f(x) = (2x + 1)/(x - 3).
1M Determine whether f(x) = x^3 - x is even, odd or neither, and sketch it.
1L Evaluate three given limits, one requiring factorisation, one rationalisation and one a trigonometric identity.
2S Differentiate y = 4x^5 - 3x^2 + 7x - 9.
2S Differentiate y = (x^2 + 1)(3x - 2) using the product rule.
2M Differentiate y = (2x + 1)/(x^2 - 4) using the quotient rule and simplify.
2M Differentiate y = sin^3(2x) using the chain rule.
2M Find dy/dx for x^2 + xy + y^2 = 7 using implicit differentiation.
2S Differentiate y = e^(3x) ln(x).
2M Find the equation of the tangent line to y = x^3 - 2x at x = 1.
2S Find the second derivative of y = x^4 - 3x^3 + 2x.
2M Use the limit definition to find the derivative of f(x) = x^2 + 3x.
2M Differentiate y = ln(x^2 + 1) and y = tan(3x).
2S A particle moves along s(t) = t^3 - 6t^2 + 9t. Find its velocity and acceleration at t = 2.
2M Find dy/dx if y = x^x using logarithmic differentiation.
2M Find the points where the tangent to y = x^3 - 3x is horizontal.
2L Differentiate y = e^(-x) cos(2x) and show that it satisfies the given second-order equation.
3M Find the intervals where f(x) = x^3 - 6x^2 + 9x + 1 is increasing or decreasing and locate its local extrema.
3M Find the inflection points and intervals of concavity of f(x) = x^4 - 4x^3.
3L Sketch y = x/(x^2 + 1), showing intercepts, asymptotes, extrema and inflection points.
3M A farmer has 400 m of fencing to enclose a rectangular field beside a river. Find the dimensions that maximise the area.
3M An open box is made from a 30 cm square sheet by cutting equal squares from the corners. Find the maximum volume.
3M A 5 m ladder slides down a wall. If the base moves away at 0.5 m/s, how fast is the top falling when the base is 3 m out?
3S Evaluate the limit of (1 - cos x)/x^2 as x approaches 0 using L'Hopital's rule.
3M Air is pumped into a spherical balloon at 100 cm^3/s. How fast is the radius increasing when the radius is 5 cm?
3L Find the point on the curve y = sqrt(x) closest to the point (3, 0) and justify that it is a minimum.
3M Use the second derivative test to classify the critical points of f(x) = 2x^3 - 3x^2 - 12x.
4S Evaluate the integral of (3x^2 - 4x + 5) dx.
4M Evaluate the integral of x e^(x^2) dx using substitution.
4M Evaluate the integral of x cos x dx using integration by parts.
4S Evaluate the definite integral of (2x + 1) dx from 0 to 3.
4M Find the area enclosed between y = x^2 and y = 2x.
4L Find the volume of the solid generated by revolving y = sqrt(x), 0 <= x <= 4, about the x-axis.
4M Use the Fundamental Theorem of Calculus to find the derivative of the integral of sin(t^2) from 0 to x.
4M Evaluate the integral of ln x dx from 1 to e.
4L Use the shell method to find the volume when the region under y = x - x^2 is rotated about the y-axis.
4S Evaluate the integral of sec^2(3x) dx.
""",
)

course('GER141',
clos="""
8 | Describe the basic beliefs of Islam (Tawheed, Risalat and Akhirah) and their role in shaping an individual's worldview. [C2 – Understand]
9 | Explain the ethical teachings of the Quran and Sunnah on honesty, justice, trust and the rights of others. [C2 – Understand]
8 | Relate Islamic principles of social, economic and family life to contemporary issues in Pakistani society. [C4 – Analyze]
9 | Present a reasoned view on a contemporary ethical issue in the light of Islamic teachings. [A3 – Value]
""",
weeks="""
1 | Introduction to Islam and the sources of Islamic knowledge
1 | Tawheed: meaning, types and its effect on human life
1 | Risalat and the finality of Prophethood
1 | Belief in Akhirah and accountability
2 | The Quran: revelation, compilation and themes
2 | Sunnah and Hadith: status and authenticity
2 | Islamic ethics: honesty, truthfulness and fulfilling promises
2 | Justice, trust (amanah) and the rights of others (huquq ul ibad)
3 | Social system of Islam: family, neighbours and community
3 | Economic system of Islam: lawful earning, zakat and prohibition of riba
3 | Political system and the concept of shura
3 | Islam and human rights: Khutbah Hajjatul Wida
3 | Islam and modern challenges: science, technology and the media
4 | Islamic perspective on professional ethics and integrity at work
4 | Seerah of the Prophet (PBUH) as a model for character
4 | Student presentations on contemporary ethical issues
""",
bp="A1:1 A2:2,3 Q1:1 Q2:2 Q3:3 PR1:4 CPt1:4 M1:1,2 F1:1,2,3,4",
bank="""
1S Define Tawheed and state its three categories.
1M Explain how belief in Tawheed shapes a believer's attitude towards hardship and success.
1S What is meant by the finality of Prophethood (Khatm-e-Nabuwwat)?
1M Explain the concept of Akhirah and how belief in accountability influences daily conduct.
1S Name the primary and secondary sources of Islamic law.
1M Describe the role of the Prophets in guiding humanity, with reference to the Quran.
1S Define Shirk and explain why it is considered the gravest sin.
1M Explain the relationship between Iman and Amal with examples.
1M Describe the articles of faith (Iman-e-Mufassal).
1L Discuss how the three basic beliefs of Islam together form a complete worldview for a Muslim.
1S What is meant by Risalat? State two qualities of a Prophet.
1M Explain the significance of the Day of Judgement as described in Surah Al-Zalzalah.
1M Explain the impact of belief in Akhirah on honesty in public life.
1S Define Iman and Islam and state one difference between them.
1M Explain the purpose of the creation of human beings in the light of Surah Adh-Dhariyat, verse 56.
2M Explain the Islamic teaching on truthfulness, with reference to a Hadith.
2M Discuss the concept of amanah (trust) and give three examples of it in a student's life.
2S List four rights of neighbours in Islam.
2M Explain the importance of justice (adl) in Islam with reference to Surah An-Nisa, verse 135.
2M Explain the difference between huquq Allah and huquq ul ibad with examples.
2S What does Islam teach about keeping promises? Quote one relevant verse or Hadith.
2M Discuss the Islamic teachings on backbiting and spreading rumours, including on social media.
2M Explain the status of the Sunnah as a source of guidance and give two examples of its practical role.
2L Discuss how the Quran's ethical teachings on honesty and justice apply to a computing professional.
2S Explain the meaning of ihsan.
2M Explain the Islamic view of the rights of parents and elders.
2M Describe the stages of compilation of the Quran.
2M Explain the Islamic teachings on fair dealing in weights, measures and trade.
3M Explain the Islamic concept of lawful earning (rizq-e-halal) and its relevance to business today.
3M Discuss the purpose of zakat and its potential to reduce poverty in Pakistan.
3M Analyse the reasons for the prohibition of riba and its implications for modern banking.
3M Explain the concept of shura and its relevance to governance in an Islamic state.
3L Analyse the main human-rights principles of the Farewell Sermon and their relevance to Pakistani society.
3M Discuss the rights and responsibilities of family members in Islam.
3M Discuss Islam's position on the use of science and technology for human welfare.
3M Analyse how social media can be used responsibly in the light of Islamic teachings.
3S State two rights of women in Islam with references.
3M Discuss the Islamic teachings on the protection of the environment and the responsible use of resources.
3M Analyse the role of the mosque and community institutions in social welfare in Pakistan.
4L Write an essay on how Islamic ethics guide a software engineer who is asked to hide a known defect from a client.
4M Discuss, in the light of Islamic teachings, whether copying another student's assignment can ever be justified.
4M Write a reasoned argument on the Islamic view of honesty in online business and advertising.
4M Present your view, with references, on the ethics of sharing other people's private information on social media.
4M Discuss the Islamic position on bribery (rishwat) and how a young professional should respond when offered one.
""",
pres="""
4 | Content: accurate use of Quranic verses and Ahadith relevant to the chosen issue
4 | Reasoning: balanced, well-supported argument linking teachings to the contemporary issue
4 | Delivery: clarity, confidence and appropriate use of time
4 | Response to questions: respectful and well-reasoned answers
4 | Organisation: clear structure with introduction, main points and conclusion
""",
part="""
4 | Class participation: thoughtful contributions to discussions on ethical case studies
4 | Class participation: regular attendance, preparation and respectful engagement in discussions
4 | Class participation: active involvement in group discussions on contemporary issues
""",
)

course('GER151',
clos="""
1 | Describe vectors, motion and Newton's laws of motion and their application to physical systems. [C2 – Understand]
2 | Apply the concepts of electric charge, field, potential and capacitance to solve physical problems. [C3 – Apply]
3 | Analyze direct-current circuits using Ohm's law, Kirchhoff's laws and network reduction. [C4 – Analyze]
2 | Explain magnetism and the behaviour of semiconductors, diodes and transistors as the physical basis of electronics. [C2 – Understand]
""",
weeks="""
1 | Physical quantities, units and dimensional analysis
1 | Vectors: addition, components, dot and cross products
1 | Kinematics in one and two dimensions
1 | Newton's laws of motion and friction
2 | Electric charge and Coulomb's law
2 | Electric field and Gauss's law
2 | Electric potential and potential energy
2 | Capacitors, dielectrics and energy storage
3 | Current, resistance, resistivity and Ohm's law
3 | Series and parallel resistors and power dissipation
3 | Kirchhoff's laws and analysis of multi-loop circuits
3 | RC circuits: charging and discharging
4 | Magnetic field, magnetic force and electromagnetic induction
4 | Semiconductors: intrinsic and extrinsic, energy bands
4 | p-n junction diode, rectifiers and Zener diodes
4 | Bipolar junction transistor as a switch and amplifier
""",
bp="A1:1 A2:2 A3:3,4 Q1:1 Q2:2 Q3:3 Q4:4 M1:1,2 F1:1,2,3,4",
bank="""
1S Check the dimensional consistency of the equation s = ut + (1/2)at^2.
1S Find the resultant of the vectors A = 3i + 4j and B = -i + 2j, and its magnitude.
1M Find the dot product and the angle between A = 2i + 3j - k and B = i - j + 2k.
1M Find the cross product of A = i + 2j + 3k and B = 2i - j + k and interpret its magnitude.
1S A car accelerates uniformly from rest to 20 m/s in 8 s. Find its acceleration and distance travelled.
1M A ball is thrown horizontally at 15 m/s from a 45 m cliff. Find the time of flight and horizontal range.
1S State Newton's three laws of motion with one everyday example of each.
1M A 10 kg block is pulled by 50 N on a floor with coefficient of friction 0.3. Find its acceleration.
1M Two blocks of 4 kg and 6 kg are connected over a frictionless pulley. Find the acceleration and tension.
1S Convert 72 km/h to m/s and 5 g/cm^3 to kg/m^3.
1M A projectile is launched at 30 m/s at 40 degrees. Find its maximum height and range.
1S Explain the difference between scalar and vector quantities with two examples of each.
1M A stone is dropped from a 80 m tower. Find the time to reach the ground and its speed on impact.
1L Resolve the forces acting on a block on a 30-degree incline and find its acceleration with friction coefficient 0.2.
1M Explain static and kinetic friction and why the force needed to start motion is larger.
2S State Coulomb's law and find the force between two 2 microcoulomb charges 0.3 m apart.
2M Three charges are placed at the corners of a triangle. Find the net force on the charge at the top vertex.
2M Find the electric field at the midpoint between charges of +4 nC and -4 nC that are 10 cm apart.
2M Use Gauss's law to find the electric field of a long uniformly charged wire.
2S Define electric potential and find the potential 0.5 m from a 3 nC point charge.
2M Find the work done in moving a 2 microcoulomb charge between two points at 100 V and 40 V.
2S Find the capacitance of a parallel-plate capacitor with area 0.02 m^2 and plate separation 1 mm.
2M Find the equivalent capacitance of the given series-parallel combination and the charge on each capacitor.
2M Explain how a dielectric increases capacitance and find the new capacitance when k = 4.
2S Find the energy stored in a 10 microfarad capacitor charged to 12 V.
2M Sketch the electric field lines of two equal positive charges and explain the pattern.
2L Derive the electric field inside and outside a uniformly charged spherical shell using Gauss's law.
2S Explain why the electric field inside a conductor in electrostatic equilibrium is zero.
2M Two capacitors of 3 and 6 microfarad are connected in series across 9 V. Find the voltage on each.
3S A 12 V battery drives 2 A through a resistor. Find the resistance and the power dissipated.
3M Find the equivalent resistance of the given network of five resistors between points A and B.
3M Apply Kirchhoff's laws to find the current in each branch of the given two-loop circuit.
3M Find the resistance of a 2 m copper wire of cross-section 1 mm^2 given the resistivity of copper.
3M A 10 kilo-ohm resistor and a 100 microfarad capacitor are charged from 9 V. Find the time constant and the voltage after 2 s.
3S Explain why household appliances are connected in parallel rather than in series.
3L Use mesh analysis to find all branch currents in the given three-loop circuit and verify with a power balance.
3M Find the internal resistance of a cell whose terminal voltage drops from 1.5 V to 1.2 V when it supplies 0.5 A.
3M Design a voltage divider that gives 3.3 V from a 5 V supply and state its limitation under load.
3S Explain the effect of temperature on the resistance of a metal and of a semiconductor.
4S Explain the difference between intrinsic and extrinsic semiconductors.
4M Explain the formation of the depletion region in a p-n junction and its behaviour under forward and reverse bias.
4M Draw a full-wave bridge rectifier and explain its operation with waveforms.
4M Explain how a BJT works as a switch and draw a circuit that switches an LED from a logic signal.
4S State Faraday's and Lenz's laws of electromagnetic induction.
4M Find the force on a 0.5 m wire carrying 3 A at right angles to a 0.2 T magnetic field.
4M Explain how a Zener diode is used as a voltage regulator.
4L Explain the energy-band model of conductors, insulators and semiconductors and relate it to doping.
4M Explain how the transistor as a switch forms the basis of digital logic gates.
4S Distinguish between n-type and p-type semiconductors and name a dopant for each.
4M Explain how a current-carrying coil produces a magnetic field and how this is used in a relay.
""",
)
