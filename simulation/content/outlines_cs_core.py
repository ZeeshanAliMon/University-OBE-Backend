"""Core computing courses of semesters three to five."""
from ._dsl import course

T1 = "A1:1 A2:2 A3:3,4 Q1:1 Q2:2 Q3:3 CP1:3,4 M1:1,2 F1:1,2,3,4"
T1_3 = "A1:1 A2:2 A3:3 Q1:1 Q2:2 Q3:3 CP1:2,3 M1:1,2 F1:1,2,3"
T2 = "A1:1 A2:2 A3:3,4 Q1:1 Q2:2 Q3:3 Q4:4 M1:1,2 F1:1,2,3,4"
T5 = "A1:1,2 A2:3,4 Q1:1 Q2:2 Q3:3 PBL1:3,4 M1:1,2 F1:1,2,3,4"

course('CMC251',
clos="""
3 | Analyze the time and space complexity of iterative and recursive algorithms using asymptotic notation. [C4 – Analyze]
2 | Implement and apply linear data structures, including linked lists, stacks and queues, to solve given problems. [C3 – Apply]
2 | Apply trees, heaps and hash tables, including balanced search trees, to organise and retrieve data efficiently. [C3 – Apply]
4 | Design solutions to complex problems using graphs and justified choices of data structures. [C6 – Create]
""",
weeks="""
1 | Abstract data types and the role of data structures
1 | Asymptotic notation and complexity of iterative algorithms
1 | Recursion and complexity of recursive algorithms
2 | Arrays and dynamic arrays
2 | Singly, doubly and circular linked lists
2 | Stacks and their applications: expression evaluation and backtracking
2 | Queues, circular queues and deques
3 | Sorting: insertion, merge, quick and their complexity
3 | Trees, binary trees and traversals
3 | Binary search trees
3 | AVL trees and rotations
3 | Heaps and priority queues
3 | Hashing: hash functions, chaining and open addressing
4 | Graphs: representations, BFS and DFS
4 | Shortest paths and minimum spanning trees
4 | Choosing data structures for real problems
""",
bp=T5,
bank="""
1S Give the Big-O complexity of the given nested-loop code fragment and justify it.
1M Rank the functions n log n, n^2, 2^n, log n, n and n! in increasing order of growth.
1M Write the recurrence for the given recursive function and solve it.
1S Prove that 3n^2 + 5n + 2 is O(n^2) by finding suitable constants.
1M Compare the best, average and worst-case complexity of linear search and binary search.
1M Analyse the space complexity of recursive and iterative factorial functions.
1S Explain the difference between an abstract data type and a data structure.
1M Determine the complexity of the given function that halves its input in each iteration.
1M Analyse the amortised cost of append on a dynamic array that doubles its capacity.
1L Analyse the time complexity of the given recursive Fibonacci function and suggest a faster version.
1S State the meaning of Big-O, Big-Omega and Big-Theta.
1M Count the exact number of times the innermost statement runs in the given triple loop.
1M Explain why an O(n log n) algorithm may be slower than an O(n^2) one for small inputs.
2M Write a function that inserts a node into a sorted singly linked list.
2M Write a function that reverses a singly linked list in place and analyse its complexity.
2M Convert the infix expression (A + B) * (C - D / E) to postfix using a stack, showing each step.
2M Evaluate the postfix expression 6 2 3 + - 3 8 2 / + * using a stack.
2S Explain how a circular queue avoids the wasted space of a linear array queue.
2M Implement a queue using two stacks and analyse the cost of each operation.
2M Write a function that detects a cycle in a singly linked list.
2S Compare arrays and linked lists for insertion, deletion and random access.
2M Write a function that deletes a node from a doubly linked list given a pointer to it.
2M Use a stack to check whether the brackets in a given expression are balanced.
2L Implement a deque using a doubly linked list with all four insert and delete operations.
2M Write a function that merges two sorted linked lists into one sorted list.
2S Show the contents of a stack after the given sequence of push and pop operations.
3M Insert 50, 30, 70, 20, 40, 60, 80, 35 into a BST and show the inorder, preorder and postorder traversals.
3L Insert 50, 30, 70, 20, 40, 60, 80, 35 into an AVL tree, showing every rotation.
3M Delete the root from the given BST and show the tree after deletion.
3M Build a min-heap from the array 9, 4, 7, 1, 8, 2, 6 and show it after each step.
3M Insert the keys 23, 43, 13, 27, 33, 53 into a hash table of size 10 using linear probing.
3M Sort the array 38, 27, 43, 3, 9, 82, 10 using merge sort and show the recursion tree.
3M Show the partitions produced by quick sort on 5, 3, 8, 4, 2, 7, 1, 6 with the last element as pivot.
3S Explain the difference between a complete and a full binary tree.
3M Write a recursive function that counts the leaves of a binary tree.
3M Compare chaining and open addressing for handling collisions.
3S State the time complexity of search in a BST and in an AVL tree.
4M Show the BFS and DFS orders of the given graph starting from vertex A.
4M Apply Dijkstra's algorithm to the given weighted graph from vertex S.
4M Find the minimum spanning tree of the given graph using Prim's algorithm.
4L Design a data structure for a phone contact list that supports prefix search and justify your choice.
4L Design a solution for finding the shortest bus route between two stops in a city network and analyse it.
4M Choose a data structure for an emergency room queue and justify it.
4M Represent the given graph as an adjacency matrix and adjacency list and compare their space use.
4M Design a system that returns the k most frequent words in a document and analyse its complexity.
""",
proj="""
3 | Correct implementation of the tree, heap or hash table operations the problem requires
3 | Balanced tree or hashing used to keep lookups fast on large inputs
4 | Justified choice of data structures with complexity analysis
4 | Algorithm design: graph or search approach that solves the real problem
4 | Performance evaluation on inputs of increasing size
3 | Code quality: modular, tested and well documented
4 | Report and demonstration of the solution
""",
)

course('CMC222',
clos="""
2 | Describe the organisation of a computer: processor, registers, memory hierarchy, buses and the instruction cycle. [C2 – Understand]
2 | Apply the x86 instruction set, addressing modes and data representation to write assembly language programs. [C3 – Apply]
4 | Develop modular assembly programs using procedures, macros, the stack and interrupts for given tasks. [C6 – Create]
""",
weeks="""
1 | Introduction to computer organisation and the von Neumann model
1 | Data representation: integers, characters and floating point
1 | CPU registers, the ALU and the instruction cycle
1 | Memory organisation, segmentation and the memory hierarchy
1 | Buses, I/O and interrupts overview
2 | Assembly language basics and program structure
2 | Data movement and addressing modes
2 | Arithmetic and logic instructions and flags
2 | Conditional jumps and loops
2 | Arrays and string instructions
3 | The stack, procedures and parameter passing
3 | Macros and modular programming
3 | Software and hardware interrupts
3 | Input/output programming with BIOS and DOS services
3 | Interfacing assembly with high-level languages
3 | Case study: a modular assembly application
""",
bp=T1_3,
bank="""
1S Draw the block diagram of a von Neumann computer and label its main parts.
1M Explain the fetch-decode-execute cycle with the role of PC, IR and MAR.
1S Represent -25 in 8-bit 2's complement and 13.25 in IEEE 754 single precision.
1M Explain the memory hierarchy and why caches improve performance.
1M Compute the physical address for segment 2000h and offset 0345h in real mode.
1S List the general-purpose registers of the 8086 and one special use of each.
1M Explain the difference between memory-mapped and isolated I/O.
1M Explain the roles of the address, data and control buses.
1S What is the purpose of the flags register?
1M Explain how an interrupt is handled by the processor, step by step.
1L Explain how the 8086 uses segmentation to address 1 MB of memory with 16-bit registers.
1M Compare RISC and CISC architectures.
1S Convert the ASCII string "OK" into hexadecimal bytes.
1M Explain little-endian storage with the example of storing 12345678h at address 1000h.
1M Explain the difference between machine language and assembly language.
2M Write an assembly program that adds two 16-bit numbers stored in memory and stores the result.
2M Explain the addressing mode used in each of the five given instructions.
2M Write an assembly program that finds the largest number in an array of ten bytes.
2M Show the values of AX and the flags after each of the given instructions.
2M Write an assembly program that counts the vowels in a string.
2S Explain the difference between JA and JG.
2M Write an assembly program that converts a lowercase string to uppercase.
2M Write a loop that computes the sum 1 + 2 + ... + n for n in CX.
2S What does the instruction MOV AX, [BX + SI + 4] do?
2M Write an assembly program that multiplies two unsigned bytes and displays the result.
2L Write an assembly program that reverses an array in place using two pointers.
2M Write an assembly program that tests bit 3 of AL and jumps accordingly.
2M Write an assembly program that counts the 1 bits in a word.
2M Write an assembly program that copies a string using string instructions.
2S Explain the use of the CMP instruction with a conditional jump.
3M Write a procedure that displays a 16-bit number in decimal and explain how it uses the stack.
3M Explain how parameters are passed on the stack and draw the stack frame of a procedure call.
3M Write a recursive assembly procedure to compute the factorial of a number.
3M Write a macro that prints a string and use it in a program.
3S Compare macros and procedures.
3M Write a program that reads keystrokes using an interrupt until Enter is pressed.
3M Explain the steps to install a custom interrupt handler.
3L Design a modular assembly program for a simple calculator with separate procedures for input, operations and output.
3M Write an assembly function that is called from C to add two integers and return the result.
3M Write a program that displays a coloured character at a given screen position using video memory.
3S What happens to the stack when the RET instruction executes?
3M Write a procedure that sorts an array passed by address on the stack.
3M Explain how a C compiler translates a simple for loop into assembly.
3M Write a program that reads a string and displays it in reverse using the stack.
3M Explain how BIOS and DOS services are invoked and give two examples of each.
""",
proj="""
2 | Correct use of instructions, addressing modes and flags in the program
2 | Efficient register use and avoidance of unnecessary memory accesses
3 | Modular design with procedures and macros
3 | Correct use of the stack and interrupts
2 | Input handling and output formatting
3 | Testing evidence on several inputs
3 | Demonstration and explanation of the program flow
3 | Documentation of procedures and register usage
""",
)

course('CSC252',
clos="""
1 | Describe formal languages, alphabets, strings and regular expressions. [C2 – Understand]
2 | Construct deterministic and non-deterministic finite automata and convert between automata and regular expressions. [C3 – Apply]
3 | Analyze languages using the pumping lemma and construct context-free grammars and pushdown automata. [C4 – Analyze]
2 | Design Turing machines for simple languages and explain decidability and the halting problem. [C3 – Apply]
""",
weeks="""
1 | Alphabets, strings and languages
1 | Regular expressions
1 | Recursive definitions of languages
2 | Deterministic finite automata
2 | Non-deterministic finite automata
2 | NFA to DFA conversion and minimisation
2 | Kleene's theorem: regular expressions and automata
2 | Mealy and Moore machines
3 | Non-regular languages and the pumping lemma
3 | Context-free grammars and derivations
3 | Ambiguity, normal forms (CNF)
3 | Pushdown automata
3 | Equivalence of CFGs and PDAs
4 | Turing machines
4 | Variants of Turing machines and the Church-Turing thesis
4 | Decidability and the halting problem
""",
bp=T2,
bank="""
1S List all strings of length at most 3 over the alphabet {a, b} that contain the substring ab.
1S Write a regular expression for all strings over {0, 1} that end in 01.
1M Write a regular expression for strings over {a, b} with an even number of a's.
1M Describe in English the language of the regular expression (a + b)*aa(a + b)*.
1S Find the Kleene star of the language {ab, b} up to strings of length 4.
1M Give a recursive definition of the language of palindromes over {a, b}.
1M Write regular expressions for valid identifiers and for signed integers.
1S Explain the difference between the empty string and the empty language.
1M Determine whether the strings abba, aab and bab belong to the language of (ab + b)*a*.
1M Simplify the regular expression (a* b*)* and justify your answer.
1L Write regular expressions for email addresses of the form user@domain.pk with the given constraints.
1S Define concatenation of two languages with an example.
1M Prove that the regular expressions (a + b)* and (a* b*)* describe the same language.
1M Write a regular expression for all strings over {0, 1} that do not contain 11.
1M Write the language of the given regular expression as a set of strings of length up to 4.
2M Construct a DFA that accepts strings over {0, 1} with an odd number of 1s.
2M Construct a DFA for strings over {a, b} that contain the substring aba.
2M Construct an NFA for (a + b)*abb and convert it to a DFA.
2M Minimise the given DFA using the partition method.
2M Construct a DFA that accepts binary numbers divisible by 3.
2S Explain the difference between a DFA and an NFA.
2M Convert the given NFA with epsilon moves to an equivalent DFA.
2M Convert the given finite automaton to a regular expression using state elimination.
2M Construct a Mealy machine that outputs 1 whenever the last two inputs are the same.
2M Convert the given Moore machine into an equivalent Mealy machine.
2L Construct the DFA for strings over {a, b} that start and end with the same symbol and trace it on three strings.
2M Construct a DFA for the union of the given two regular languages using the product construction.
2S Trace the given DFA on the input 10110 and state whether it is accepted.
2M Use Kleene's theorem to construct an automaton for (ab)* + b.
3M Use the pumping lemma to prove that {a^n b^n : n >= 0} is not regular.
3M Write a context-free grammar for the language {a^n b^n : n >= 1}.
3M Show that the given grammar is ambiguous using the string a + a * a.
3M Convert the given context-free grammar to Chomsky normal form.
3M Construct a PDA for the language of balanced parentheses.
3M Write a CFG for palindromes over {a, b} and derive abba.
3S Explain why every regular language is context-free.
3L Construct a PDA for {w c w^R : w in {a, b}*} and trace it on abcba.
3M Draw the leftmost derivation and parse tree for the given string.
3M Use the pumping lemma to show that {a^p : p is prime} is not regular.
3M Write a CFG for arithmetic expressions with +, * and parentheses that is unambiguous.
4M Design a Turing machine that accepts {a^n b^n : n >= 1} and trace it on aabb.
4M Design a Turing machine that adds 1 to a binary number.
4M Explain the halting problem and why it is undecidable.
4M Design a Turing machine that copies a string of a's.
4S State the Church-Turing thesis.
4M Explain the difference between decidable and recognisable languages.
4L Design a Turing machine for {a^n b^n c^n : n >= 1} and explain why no PDA can accept this language.
4M Explain how a multi-tape Turing machine can be simulated by a single-tape machine.
4M Give an example of an undecidable problem other than the halting problem and explain it.
4S Explain the components of a Turing machine's formal definition.
4M Trace the given Turing machine on the input 0110 and give its output.
""",
)

course('CMC241',
clos="""
2 | Explain operating system structure, system calls, processes and threads. [C2 – Understand]
3 | Analyze CPU scheduling algorithms and solve process synchronisation problems. [C4 – Analyze]
3 | Apply deadlock handling and memory management techniques, including paging and virtual memory. [C3 – Apply]
4 | Evaluate file system, disk scheduling and protection designs for given workloads. [C5 – Evaluate]
""",
weeks="""
1 | Operating system functions and structures
1 | System calls and OS services
1 | Processes: states, PCB and context switching
1 | Threads and multithreading models
2 | CPU scheduling: FCFS, SJF, priority and round robin
2 | Multilevel queue and real-time scheduling
2 | The critical-section problem and Peterson's solution
2 | Semaphores, mutexes and monitors; classical synchronisation problems
3 | Deadlocks: characterisation, prevention and avoidance
3 | Banker's algorithm, detection and recovery
3 | Memory management: contiguous allocation and fragmentation
3 | Paging, segmentation and TLBs
3 | Virtual memory and page replacement
4 | File systems: allocation and directory structures
4 | Disk scheduling and RAID
4 | Protection and security in operating systems
""",
bp=T1,
bank="""
1S List five services that an operating system provides to programs.
1M Explain the difference between monolithic, layered and microkernel OS structures.
1M Draw the process state diagram and explain each transition.
1M Explain what happens during a context switch and why it is overhead.
1S What is a system call? Give two examples.
1M Compare user-level and kernel-level threads.
1M Explain the many-to-one, one-to-one and many-to-many threading models.
1S What information is stored in a process control block?
1M Predict how many processes the given program with three fork() calls creates and draw the process tree.
1M Explain the difference between a process and a thread with an example.
1L Explain how an OS boots and starts the first user process.
1S What is the difference between a program and a process?
1M Explain the dual-mode operation of a CPU and why it is needed.
1M Explain how a web browser could use multiple threads.
1M Explain the role of the shell in an operating system.
1M Explain inter-process communication by shared memory and by message passing.
2M Draw Gantt charts for FCFS, SJF and round robin (quantum 2) for the given processes and compare average waiting times.
2M Compute the average turnaround time for the given processes under preemptive priority scheduling.
2M Explain the critical-section problem and the three requirements of a solution.
2M Solve the bounded-buffer problem using semaphores.
2M Solve the readers-writers problem so that readers do not starve writers.
2S Explain starvation and how ageing prevents it.
2M Show how the given code produces a race condition on a shared counter and fix it with a mutex.
2M Explain how a monitor provides mutual exclusion.
2M Write pseudocode for a barrier that releases n threads only when all have arrived, using semaphores.
2M Solve the dining philosophers problem without deadlock.
2L Compare FCFS, SJF, priority and round robin scheduling for the given workload and recommend one for an interactive system.
2S What is the effect of a very large time quantum in round robin?
2M Explain multilevel feedback queue scheduling.
2M Explain busy waiting and how blocking semaphores avoid it.
2M Explain Peterson's solution and show that it satisfies mutual exclusion.
3M Determine whether the given system is in a safe state using the Banker's algorithm.
3M Explain the four necessary conditions for deadlock and how each can be prevented.
3M Compute the number of page faults for the given reference string with FIFO, LRU and optimal replacement using three frames.
3M Translate the given logical addresses to physical addresses using the page table.
3M Compare first-fit, best-fit and worst-fit allocation for the given requests.
3S Explain the difference between internal and external fragmentation.
3M Compute the effective access time with a TLB hit ratio of 90%.
3L Explain thrashing, its causes and how the working-set model prevents it.
3M Draw the resource-allocation graph for the given state and determine whether deadlock exists.
3M Explain how virtual memory allows a process larger than physical memory to run.
3S What is Belady's anomaly?
4M Compare contiguous, linked and indexed file allocation.
4M Compute the total head movement for FCFS, SSTF and SCAN for the given request queue.
4L Evaluate which RAID level best suits a university database server and justify your choice.
4M Evaluate the access-control-list and capability approaches to protection.
4M Recommend a disk scheduling algorithm for a heavily loaded server and justify it.
4M Evaluate the trade-offs of a journaling file system.
4M Compare single-level, two-level and tree-structured directories.
""",
proj="""
3 | Correct simulation of the scheduling, synchronisation or memory policy
3 | Data structures for process queues, page tables or free lists implemented correctly
4 | Evaluation: comparison of policies on several workloads with results
4 | Design: clear structure of the simulator and its data structures
3 | Correct handling of concurrency where threads are used
4 | Report with graphs and justified recommendations
4 | Demonstration and answers to questions
""",
)

course('CMC253',
clos="""
3 | Analyze the time complexity of algorithms using asymptotic notation, recurrences and the master theorem. [C4 – Analyze]
2 | Apply divide-and-conquer and greedy strategies to solve computational problems. [C3 – Apply]
4 | Design dynamic programming algorithms for optimisation problems and justify their correctness. [C6 – Create]
3 | Analyze graph algorithms and classify problems using the theory of NP-completeness. [C4 – Analyze]
""",
weeks="""
1 | Algorithms, correctness and analysis
1 | Asymptotic notation and growth of functions
1 | Recurrences: substitution and recursion-tree methods
1 | The master theorem
2 | Divide and conquer: merge sort, quick sort and binary search
2 | Divide and conquer: Strassen and closest pair
2 | Greedy algorithms: activity selection and fractional knapsack
2 | Greedy algorithms: Huffman coding
3 | Dynamic programming: principles
3 | DP: rod cutting and 0/1 knapsack
3 | DP: longest common subsequence and edit distance
3 | DP: matrix-chain multiplication
4 | Graph algorithms: BFS, DFS and topological sort
4 | Shortest paths: Dijkstra and Bellman-Ford; MST: Kruskal and Prim
4 | NP, NP-complete and reductions
4 | Approximation and coping with hard problems
""",
bp=T5,
bank="""
1M Solve T(n) = 2T(n/2) + n using the recursion-tree method.
1M Use the master theorem to solve T(n) = 4T(n/2) + n, T(n) = 2T(n/2) + n log n and T(n) = 3T(n/4) + n^2.
1S Prove that n^2 + 10n is Theta(n^2).
1M Analyse the worst-case running time of insertion sort and give an input that causes it.
1M Solve T(n) = T(n - 1) + n by substitution.
1S Explain the difference between worst-case and average-case analysis.
1M Use a loop invariant to prove the correctness of insertion sort.
1M Determine the running time of the given nested loops where the inner loop doubles its counter.
1L Analyse the given recursive algorithm by writing and solving its recurrence.
1S State the three cases of the master theorem.
1M Show that log(n!) is Theta(n log n).
1M Compare the growth of 2^(log n), n^(1/2) and (log n)^2.
1M Solve T(n) = T(n/3) + T(2n/3) + n using a recursion tree.
2M Trace merge sort on 12, 4, 9, 1, 7, 3, 10, 5 and count the comparisons.
2M Show that quick sort runs in O(n^2) on sorted input with the last element as pivot and suggest a fix.
2M Solve the activity selection problem for the given activities using the greedy method.
2M Build the Huffman tree for the given character frequencies and give the codes.
2M Solve the fractional knapsack problem for the given items and capacity.
2S Explain why the greedy method fails for the 0/1 knapsack problem with an example.
2M Design a divide-and-conquer algorithm to find the maximum subarray sum and analyse it.
2M Use binary search to find the first occurrence of a value in a sorted array with duplicates.
2M Prove that the greedy choice is safe for activity selection.
2L Design a divide-and-conquer algorithm for counting inversions in an array and analyse its complexity.
2M Explain Strassen's method and its running time.
2M Find the minimum number of coins for amount 63 with denominations 25, 10, 5, 1 greedily, and show a system where greedy fails.
2S What is the difference between divide and conquer and dynamic programming?
3M Fill the DP table for the 0/1 knapsack problem with the given items and capacity 7.
3M Find the longest common subsequence of ABCBDAB and BDCABA using dynamic programming.
3M Find the optimal parenthesisation for the matrix chain with dimensions 10, 30, 5, 60.
3M Compute the edit distance between the strings kitten and sitting.
3L Design a dynamic programming algorithm for the rod-cutting problem, prove its optimal substructure and analyse it.
3M Design a DP algorithm to count the ways to climb n stairs taking 1 or 2 steps.
3M Explain memoisation and bottom-up tabulation with the Fibonacci example.
3S State the two properties a problem must have for dynamic programming to apply.
3M Design a DP algorithm for the longest increasing subsequence.
3M Reconstruct the optimal knapsack items from the filled table.
4M Perform a topological sort of the given DAG.
4M Run Bellman-Ford on the given graph and detect any negative cycle.
4M Find the MST of the given graph with Kruskal's algorithm, showing the union-find steps.
4M Explain the classes P, NP and NP-complete with an example of each.
4M Show that the vertex-cover problem is in NP.
4L Explain how a polynomial-time reduction from 3-SAT to clique shows that clique is NP-complete.
4M Describe a 2-approximation algorithm for vertex cover and explain the bound.
4M Explain why Dijkstra's algorithm fails with negative edge weights using an example.
""",
proj="""
3 | Algorithm design: dynamic programming formulation with a clear recurrence
3 | Correctness argument for the designed algorithm
4 | Graph modelling of the real-world problem and choice of algorithm
4 | Complexity analysis matched by experimental timing
3 | Implementation tested on the given instances
4 | Report and presentation of the solution and its limits
""",
)

course('CMC261',
clos="""
2 | Explain layered network architectures and the services of the physical and data link layers. [C2 – Understand]
3 | Analyze error detection, medium access, IP addressing and subnetting for given network scenarios. [C4 – Analyze]
2 | Apply routing algorithms and transport-layer mechanisms such as flow and congestion control. [C3 – Apply]
4 | Design a small network with an addressing plan, application services and basic security for a given requirement. [C6 – Create]
""",
weeks="""
1 | Networks, the Internet and protocol layering
1 | OSI and TCP/IP models
1 | Physical layer: media, signals and transmission impairments
1 | Data link layer: framing and flow control
2 | Error detection: parity, checksum and CRC
2 | Medium access: ALOHA, CSMA/CD and Ethernet switching
2 | IPv4 addressing and subnetting
2 | CIDR, VLSM, NAT and IPv6
3 | Routing: distance vector and link state
3 | Routing protocols: RIP, OSPF and BGP
3 | Transport layer: UDP and TCP
3 | TCP flow control, congestion control and reliability
4 | Application layer: DNS, HTTP and email
4 | Network design for an organisation
4 | Network security: firewalls, VPNs and TLS
4 | Wireless networks and emerging trends
""",
bp=T1,
bank="""
1S Name the layers of the TCP/IP model and one protocol at each.
1M Explain encapsulation as a message moves down the protocol stack.
1M Compare circuit switching and packet switching.
1M Compute the transmission and propagation delay for a 1 MB file over a 10 Mbps link 2000 km long.
1S Explain the difference between bandwidth and throughput.
1M Compare guided and unguided transmission media.
1M Explain stop-and-wait and sliding window flow control.
1S What is attenuation?
1M Explain byte stuffing and bit stuffing in framing.
1M Explain the functions of each layer of the OSI model.
1L Compute the efficiency of stop-and-wait and of a sliding window of size 7 for the given link.
1S What is the difference between a hub and a switch?
1M Explain the difference between connection-oriented and connectionless services.
1M Compare the OSI and TCP/IP reference models.
1M Explain how a switch learns MAC addresses and forwards frames.
1M Explain why protocols are layered and give two benefits.
2M Compute the CRC for the message 1101011011 with generator 10011.
2M Explain CSMA/CD and the binary exponential backoff algorithm.
2M Subnet 192.168.10.0/24 into six subnets and list the network, broadcast and host range of each.
2M Design a VLSM addressing scheme for departments needing 100, 50, 25 and 10 hosts.
2M Find the network address and broadcast address for 172.16.45.14/20.
2S Explain the purpose of NAT.
2M Compare the efficiency of pure and slotted ALOHA.
2M Explain how ARP resolves an IP address to a MAC address.
2M Explain the main differences between IPv4 and IPv6 headers.
2L A company has 10.0.0.0/16. Design subnets for 12 branches with up to 500 hosts each and justify the mask.
2S How many usable hosts are in a /27 subnet?
2M Detect the error in the given received codeword using the Internet checksum.
2M Aggregate the given four /24 networks into a single CIDR block.
2M Explain how a switch uses VLAN tags and why VLANs reduce broadcast traffic.
3M Apply the distance-vector algorithm to the given network and show the tables after two exchanges.
3M Apply Dijkstra's algorithm to compute the routing table of router A in the given network.
3M Explain the TCP three-way handshake and connection termination.
3M Show the evolution of the TCP congestion window over the given RTTs with slow start and congestion avoidance.
3M Compare RIP and OSPF.
3S Why does DNS use UDP for most queries?
3M Explain how TCP achieves reliable delivery over an unreliable network.
3L Explain the count-to-infinity problem and how split horizon and poisoned reverse address it.
3M Explain how BGP differs from interior routing protocols.
3M Compute the TCP throughput for the given window size and round-trip time.
3S What is the role of port numbers in the transport layer?
4M Explain the steps of DNS resolution for www.example.com.pk.
4M Explain persistent and non-persistent HTTP connections.
4L Design the network for a three-floor office with 120 users, including topology, addressing plan and servers.
4M Explain how a firewall and a VPN protect an organisation's network.
4M Design an addressing and VLAN plan for a school with labs, offices and a guest Wi-Fi.
4M Explain how TLS secures an HTTP connection.
4M Recommend wired or wireless connectivity for a hospital ward and justify it.
""",
proj="""
3 | Requirement analysis and network scenario correctly interpreted
3 | Routing between subnets configured and verified with traceroute
4 | Topology design suited to the users, locations and growth
4 | Addressing plan with subnets and VLANs correctly computed
4 | Services and security: DNS, DHCP and firewall rules specified
3 | Simulation of the design showing end-to-end connectivity
4 | Report and presentation justifying the design
""",
)

course('CMC331',
clos="""
2 | Explain database concepts, the relational model and relational algebra. [C2 – Understand]
2 | Apply SQL to define, manipulate and query relational databases for given requirements. [C3 – Apply]
4 | Design relational databases using ER modelling and normalisation. [C6 – Create]
3 | Analyze transaction processing, concurrency control, recovery and indexing in database systems. [C4 – Analyze]
""",
weeks="""
1 | Database systems: concepts and architecture
1 | The relational model and keys
1 | Relational algebra
2 | SQL: data definition and constraints
2 | SQL: queries, joins and set operations
2 | SQL: aggregation, grouping and subqueries
2 | SQL: views, stored procedures and triggers
3 | Entity-relationship modelling
3 | Enhanced ER and mapping ER to tables
3 | Functional dependencies and normal forms
3 | Normalisation to BCNF and decomposition
4 | Storage and indexing: B+ trees and hashing
4 | Query processing and optimisation basics
4 | Transactions and ACID properties
4 | Concurrency control: locking and timestamps
4 | Recovery: logging and checkpoints
""",
bp=T1,
bank="""
1S Explain three disadvantages of file-based systems compared with a DBMS.
1M Explain the three-schema architecture and data independence.
1M Define super key, candidate key, primary key and foreign key with examples.
1M Write relational algebra expressions for the given three queries on the university schema.
1S What is the difference between a relation schema and a relation instance?
1M Explain the difference between natural join, theta join and outer join with examples.
1M Explain entity integrity and referential integrity constraints.
1S List the roles of a database administrator.
1M Evaluate the given relational algebra expression on the given tables and show the result.
1M Explain the difference between DDL, DML and DCL with examples.
1L Express the given five English queries in relational algebra on the library schema.
1S What is a null value and why does it complicate queries?
1M Explain the division operator in relational algebra with an example.
1M Compare the hierarchical, network and relational data models.
1M Draw the result of the Cartesian product of the two given small relations.
1M Explain the role of the query processor and the storage manager in a DBMS.
2M Write SQL to create the Student and Enrolment tables with primary keys, foreign keys and check constraints.
2M Write SQL to list students with CGPA above 3.5 in BSCS, sorted by name.
2M Write SQL to find the number of students in each course, showing only courses with more than 30.
2M Write a query to list students who have not enrolled in any course.
2M Write a query using a subquery to find the employee with the highest salary in each department.
2M Write SQL to create a view of students' transcripts and query it.
2S Explain the difference between WHERE and HAVING.
2M Write a trigger that logs every update of a student's marks.
2M Write a stored procedure that enrols a student in a course after checking prerequisites.
2M Write SQL using UNION and INTERSECT for the given queries.
2L Write SQL for the five given queries on the hospital schema, using joins, grouping and subqueries.
2S What does the DISTINCT keyword do?
2M Write SQL to update the salaries of employees in a department by 10%.
2M Write a correlated subquery to find students who scored above their course average.
3M Draw an ER diagram for the given online bookstore scenario.
3M Map the given ER diagram with a many-to-many relationship to relational tables.
3M Normalise the given table to 3NF, showing each step.
3M Find the candidate keys of R(A, B, C, D, E) with the given functional dependencies.
3M Decompose the given relation into BCNF and check whether the decomposition is lossless.
3S Explain the difference between 3NF and BCNF.
3L Design a normalised database for a hospital appointment system, with ER diagram and tables.
3M Draw an EER diagram with specialisation for employees who are engineers or managers.
3M Compute the closure of the attribute set {A, B} under the given dependencies.
3M Identify the update, insertion and deletion anomalies in the given table.
3M Map a weak entity and its identifying relationship to tables.
4M Explain the ACID properties with an example of a bank transfer.
4M Determine whether the given schedule is conflict serialisable using a precedence graph.
4M Explain two-phase locking and how it ensures serialisability.
4M Explain how the log is used to recover after a crash with checkpoints.
4M Insert the given keys into a B+ tree of order 3 and show the tree.
4L Analyse the given concurrent schedule for lost update, dirty read and unrepeatable read problems and propose fixes.
4M Compare clustered and non-clustered indexes.
4M Explain how a query optimiser chooses between a nested-loop join and a hash join.
""",
proj="""
3 | Normalised schema (3NF) with an ER diagram that matches the requirements
3 | Integrity: keys, constraints and referential actions defined correctly
4 | Transactions used for multi-step operations with correct rollback
4 | Indexes chosen for the frequent queries with evidence of their effect
3 | Required reports implemented with correct SQL
4 | Demonstration and documentation of the database application
""",
)
