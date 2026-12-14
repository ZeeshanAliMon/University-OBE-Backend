"""BSCS electives."""
from ._dsl import course

T1 = "A1:1 A2:2 A3:3,4 Q1:1 Q2:2 Q3:3 CP1:3,4 M1:1,2 F1:1,2,3,4"
T5 = "A1:1,2 A2:3,4 Q1:1 Q2:2 Q3:3 PBL1:3,4 M1:1,2 F1:1,2,3,4"

course('CSC435',
clos="""
2 | Explain mobile platforms, application architecture, the activity lifecycle and platform constraints. [C2 – Understand]
5 | Use a modern mobile toolkit to build responsive user interfaces with navigation and state management. [C3 – Apply]
4 | Develop mobile applications that use local storage, background work, sensors and REST APIs. [C6 – Create]
3 | Evaluate the performance, security and usability of mobile applications and improve them. [C5 – Evaluate]
""",
weeks="""
1 | Mobile platforms, ecosystems and app stores
1 | Kotlin fundamentals for Android
1 | App components and the activity lifecycle
1 | Resources, configuration changes and permissions
2 | Layouts and Jetpack Compose basics
2 | Lists, adapters and lazy layouts
2 | Navigation and passing data between screens
2 | State management and the MVVM architecture
3 | Local storage: preferences and Room database
3 | Networking with REST APIs and JSON
3 | Background work, notifications and services
3 | Location, camera and sensors
3 | Firebase authentication and cloud data
4 | Performance profiling and memory leaks
4 | Mobile security and secure storage
4 | Testing, accessibility and publishing to the store
""",
bp=T1,
bank="""
1S Compare native, cross-platform and hybrid approaches to mobile development.
1M Draw the Android activity lifecycle and explain when onPause and onStop are called.
1M Explain what happens to an activity when the screen is rotated and how state can be preserved.
1M Explain the four Android application components with an example of each.
1S What is an intent? Distinguish explicit and implicit intents.
1M Explain runtime permissions and how an app should request camera access.
1M Explain how resource qualifiers support different screen sizes and languages.
1S What is the purpose of the Android manifest file?
1M Write Kotlin code using a data class and a list to store and filter contacts by city.
1M Explain the constraints of mobile devices that affect app design.
1L Compare the Android and iOS ecosystems for a startup choosing its first platform.
1S What is a null-safe type in Kotlin?
1M Explain how the back stack works with three activities.
1M Write Kotlin extension and higher-order functions for formatting prices.
1M Explain the difference between a debug build and a release build.
1M Explain how the Android runtime differs from a desktop JVM.
2M Build a login screen in Jetpack Compose with validation messages.
2M Implement a lazy list that shows products with images and prices.
2M Implement navigation between a list screen and a detail screen, passing the selected item's ID.
2M Explain the MVVM architecture and the role of the ViewModel.
2M Explain recomposition in Jetpack Compose and how state hoisting works.
2S What is a composable function?
2M Implement a bottom navigation bar with three destinations.
2M Build a form with a dropdown, a date picker and a submit button.
2M Explain how LiveData or StateFlow updates the UI.
2L Design the screens and navigation graph of a campus events app and implement the main screen.
2S What is a modifier in Jetpack Compose?
2M Implement dark mode support in a Compose app.
2M Handle a configuration change without losing form input.
2M Explain how to build a responsive layout for phones and tablets.
2M Implement a search bar that filters a list as the user types.
2M Explain the difference between remember and rememberSaveable.
3M Store and retrieve user settings using DataStore preferences.
3M Design a Room database with an entity, a DAO and a database class for notes.
3M Fetch and display data from a REST API using Retrofit and coroutines.
3M Schedule a daily reminder notification using WorkManager.
3M Get the device's location and show it on a map.
3M Implement Firebase authentication with email and password.
3S Why must network calls not run on the main thread?
3L Develop an offline-first news reader that caches articles in Room and syncs when online.
3M Capture a photo with the camera and save it to app storage.
3M Read the accelerometer to detect when the phone is shaken.
3M Handle API errors and show a retry option to the user.
4M Explain how to detect and fix a memory leak in an Android app.
4M Evaluate the given app's startup time and suggest three improvements.
4M Explain how to store an API token securely on the device.
4M Evaluate the accessibility of the given screen and list improvements.
4L Evaluate the security weaknesses of the given app design and propose fixes.
4M Write unit and UI tests for the login screen.
4M Explain the steps to publish an app on the Google Play Store.
4M Evaluate the battery impact of frequent location updates and suggest alternatives.
""",
proj="""
3 | Features: core screens, storage and networking work on a real device
3 | Architecture: MVVM with a clear separation of UI and data layers
3 | Robustness: offline behaviour and error handling for network failures
3 | Use of device features such as camera, location or notifications
4 | Performance: smooth scrolling and fast start-up measured with the profiler
4 | Security: credentials and tokens stored securely
4 | Usability and accessibility checked with real users
4 | Testing: unit and UI tests for the main flows
""",
)

course('CSC321',
clos="""
2 | Explain the architecture of embedded systems, microcontrollers and their memory and peripherals. [C2 – Understand]
3 | Analyze the interfacing of GPIO, timers, interrupts and analog-to-digital converters for given tasks. [C4 – Analyze]
4 | Develop embedded firmware that uses serial communication protocols, sensors and actuators. [C3 – Apply]
4 | Design real-time embedded systems that meet timing and power constraints using an RTOS. [C6 – Create]
""",
weeks="""
1 | Embedded systems: characteristics and applications
1 | Microcontroller architecture: ARM Cortex-M and AVR
1 | Memory map, registers and the toolchain
1 | Embedded C: bit manipulation and volatile variables
2 | GPIO: digital input and output, debouncing
2 | Timers, counters and PWM
2 | Interrupts and interrupt service routines
2 | ADC and DAC
3 | UART serial communication
3 | I2C and SPI protocols
3 | Interfacing sensors and actuators
3 | Motor control
4 | Real-time systems and scheduling
4 | Introduction to an RTOS: tasks, queues and semaphores
4 | Low-power design
4 | Embedded system design case study
""",
bp=T1,
bank="""
1S List four characteristics that distinguish an embedded system from a general-purpose computer.
1M Compare microprocessors and microcontrollers.
1M Explain the memory map of a typical ARM Cortex-M microcontroller.
1M Explain the use of the volatile keyword in embedded C with an example.
1M Write C macros to set, clear and toggle bit 5 of a register.
1S What is a cross-compiler?
1M Explain the Harvard and von Neumann architectures and which is used in AVR.
1M Explain the build process from C source to a flashed binary.
1S What is a watchdog timer?
1M Explain the role of the clock system and prescalers in a microcontroller.
1L Explain the design constraints of an embedded system for a wearable heart-rate monitor.
1S What is firmware?
1M Explain little-endian and big-endian storage in embedded systems.
1M Explain the use of a debugger probe and breakpoints in embedded development.
1M Explain how memory-mapped peripherals are accessed in C.
1M Write a function that extracts bits 4 to 7 of a register value.
2M Write code to read a push button with software debouncing and toggle an LED.
2M Calculate the timer prescaler and compare value for a 1 ms interrupt with a 16 MHz clock.
2M Generate a PWM signal with 25% duty cycle at 1 kHz and explain the register settings.
2M Write an ISR that counts external pulses and explain why it should be short.
2M Compute the ADC reading for 1.8 V with a 3.3 V reference and 12-bit resolution.
2S What is interrupt latency?
2M Explain polling versus interrupts for reading a sensor.
2M Analyse the given ISR for a race condition with the main loop and fix it.
2M Explain the nested vectored interrupt controller and interrupt priorities.
2L Analyse the timing of a system that samples an ADC at 1 kHz and transmits results over UART at 115200 baud.
2S What is switch bounce?
2M Explain how a DAC can generate a sine wave.
2M Configure a timer in input-capture mode to measure the frequency of a signal.
2M Explain the sampling theorem and choose an ADC sample rate for audio.
2M Explain how pull-up and pull-down resistors are used with GPIO inputs.
2M Analyse the power consumed by polling a button every 1 ms compared with using an interrupt.
3M Compute the UART bit time and frame time for 9600 baud with 8N1 framing.
3M Compare UART, I2C and SPI.
3M Write code to read a temperature sensor over I2C and print the value over UART.
3M Explain how SPI is used to write data to an SD card.
3M Control a servo motor's angle with PWM.
3M Drive a DC motor in both directions with an H-bridge and explain the circuit.
3S What is the role of the I2C address?
3L Develop firmware that reads a distance sensor and displays the value on an I2C LCD.
3M Interface a keypad and display the pressed key on a seven-segment display.
3M Explain how a stepper motor is driven in full-step mode.
3M Implement a ring buffer for UART reception.
4M Explain rate-monotonic scheduling and check schedulability of the given task set.
4M Create two RTOS tasks that communicate through a queue.
4M Explain priority inversion and how priority inheritance solves it.
4M Design a low-power strategy for a battery-powered sensor node.
4L Design a real-time embedded system for a traffic-light controller with pedestrian buttons.
4M Explain the difference between hard and soft real-time systems.
4M Protect a shared resource between two RTOS tasks with a mutex.
4M Estimate the battery life of the given sensor node with its duty cycle.
""",
proj="""
3 | Firmware reads sensors and drives actuators correctly
3 | Communication over UART, I2C or SPI implemented and tested
3 | Hardware wiring and schematic consistent with the firmware
3 | Use of interrupts and timers instead of busy waiting
4 | Timing requirements met and measured
4 | Power consumption measured and reduced
4 | RTOS tasks and synchronisation designed for the application
4 | Demonstration and documentation
""",
)

course('CSC479',
clos="""
2 | Explain machine learning concepts, including generalisation, the bias-variance trade-off and evaluation methodology. [C2 – Understand]
3 | Apply supervised learning algorithms for regression and classification to given datasets. [C3 – Apply]
2 | Apply unsupervised learning and dimensionality reduction techniques to discover structure in data. [C3 – Apply]
4 | Design an end-to-end machine learning solution and evaluate it with appropriate metrics. [C6 – Create]
""",
weeks="""
1 | What is machine learning: types and applications
1 | Data, features and the learning problem
1 | Generalisation, overfitting and the bias-variance trade-off
2 | Linear regression and gradient descent
2 | Logistic regression and regularisation
2 | k-nearest neighbours and naive Bayes
2 | Decision trees and ensembles
3 | Support vector machines and kernels
3 | Model evaluation and cross-validation
3 | Clustering: k-means and hierarchical
3 | Dimensionality reduction: PCA
3 | Introduction to neural networks
4 | Feature engineering and pipelines
4 | Handling imbalance and missing data
4 | Fairness, interpretability and deployment
4 | Project presentations
""",
bp=T5,
bank="""
1S Distinguish supervised, unsupervised and reinforcement learning with examples.
1M Explain the bias-variance trade-off with a diagram of error against model complexity.
1M Explain why a model must be evaluated on data it was not trained on.
1M Explain overfitting and underfitting with examples of polynomial regression.
1S What is a feature?
1M Explain k-fold cross-validation and when it is preferred to a single split.
1M Explain data leakage with an example and how to prevent it.
1S What is generalisation?
1M Explain the difference between a parameter and a hyperparameter.
1L Discuss how you would set up the training, validation and testing of a model that predicts student dropout.
1M Explain the curse of dimensionality.
1S What is a loss function?
1M Explain the no-free-lunch theorem in simple terms.
2M Derive the gradient descent update for linear regression with mean squared error.
2M Train a logistic regression model by hand for one gradient step on the given data.
2M Compute the entropy and information gain for the given split.
2M Classify the given point with k-NN for k = 3 using Euclidean distance.
2M Apply naive Bayes to classify the given email as spam or not.
2S Explain L1 and L2 regularisation.
2M Explain how random forests reduce variance compared with a single tree.
2M Explain boosting and how it differs from bagging.
2L Compare logistic regression, decision trees and k-NN for a credit-scoring problem.
2M Explain the sigmoid function and why logistic regression uses it.
2M Explain how a decision tree decides when to stop splitting.
2M Fit a simple linear regression to the given five points by least squares and predict y for x = 6.
2M Explain the soft-margin SVM and the role of the parameter C.
3M Apply k-means to the given points with k = 2 for two iterations.
3M Explain how to choose k using the elbow method and the silhouette score.
3M Apply PCA to the given 2D data and find the first principal component.
3M Compare k-means and hierarchical clustering.
3M Explain the kernel trick in support vector machines.
3S What is explained variance in PCA?
3L Apply hierarchical clustering to the given distance matrix and draw the dendrogram.
3M Explain how DBSCAN finds clusters of arbitrary shape.
3M Explain how a perceptron learns a linear decision boundary.
3M Explain how t-SNE differs from PCA for visualising high-dimensional data.
3S What is a centroid in k-means?
4M Compute precision, recall and F1 from the given confusion matrix.
4M Explain ROC curves and AUC.
4L Design an ML pipeline for predicting house prices, from data cleaning to deployment.
4M Explain techniques for handling class imbalance.
4M Discuss how bias in training data can make a model unfair, with an example.
4M Explain how SHAP values help explain a model's prediction.
""",
proj="""
3 | Data preparation: cleaning and feature engineering without leakage
3 | Supervised models trained and tuned with cross-validation
3 | Unsupervised analysis that reveals structure in the data
3 | Correct use of evaluation metrics for the problem
4 | End-to-end pipeline that can be rerun on new data
4 | Model comparison and justified choice of final model
4 | Fairness and interpretability analysis of the final model
4 | Presentation of results and limitations
""",
)

course('CSC436',
clos="""
2 | Explain data warehousing concepts, architectures and OLAP operations. [C2 – Understand]
4 | Design dimensional models and ETL processes for a data warehouse. [C6 – Create]
3 | Apply association rule mining, classification and clustering algorithms to data. [C3 – Apply]
5 | Use data mining tools to analyse real datasets and interpret the discovered patterns. [C4 – Analyze]
""",
weeks="""
1 | Data warehousing concepts and the need for decision support
1 | Data warehouse architectures and data marts
1 | OLAP operations and multidimensional data
2 | Dimensional modelling: star and snowflake schemas
2 | Fact tables, dimensions and slowly changing dimensions
2 | ETL: extraction, transformation and loading
2 | Data quality and data preprocessing
3 | Introduction to data mining and the KDD process
3 | Frequent pattern mining: Apriori
3 | FP-growth and association rules
3 | Classification: decision trees and naive Bayes
3 | Classification evaluation
3 | Clustering: k-means and DBSCAN
4 | Data mining tools and workflows
4 | Outlier detection
4 | Applications in retail, banking and telecom
""",
bp=T1,
bank="""
1S Compare OLTP and OLAP systems.
1M Explain the characteristics of a data warehouse according to Inmon.
1M Compare the Inmon and Kimball approaches to building a data warehouse.
1M Explain roll-up, drill-down, slice, dice and pivot with examples on a sales cube.
1S What is a data mart?
1M Explain the three-tier data warehouse architecture.
1M Explain MOLAP, ROLAP and HOLAP.
1S What is metadata in a data warehouse?
1M Explain why operational databases are unsuitable for complex analysis.
1M Compute the number of cuboids in a data cube with four dimensions and no hierarchies.
1L Explain how a telecom company could use a data warehouse for decision support.
1S What is a data cube?
1M Explain the role of a staging area in a data warehouse.
1M Explain how indexing with bitmap indexes speeds up OLAP queries.
1M Explain the difference between a data lake and a data warehouse.
1M Explain materialised views and cube pre-computation.
2M Design a star schema for a retail store's sales with four dimensions.
2M Convert the given star schema into a snowflake schema and compare them.
2M Explain type 1, 2 and 3 slowly changing dimensions with an example.
2M Design the ETL steps for loading daily sales from three branch databases.
2M Identify the grain, facts and dimensions for a university enrolment warehouse.
2S What is a surrogate key?
2M Explain how to handle missing values and outliers during preprocessing.
2M Design a fact constellation schema for sales and shipments.
2M Normalise the given data using min-max and z-score normalisation.
2L Design a complete dimensional model and ETL plan for a hospital's patient-visit warehouse.
2S What is a factless fact table?
2M Explain data quality dimensions and how ETL can enforce them.
2M Write a SQL query using CUBE to summarise sales by region and quarter.
2M Explain incremental loading and change data capture.
2M Discretise the given ages into bins using equal-width and equal-frequency binning.
3M Apply the Apriori algorithm to the given transactions with minimum support 50%.
3M Compute support, confidence and lift for the given rules.
3M Build the FP-tree for the given transactions.
3M Build a decision tree from the given training data using information gain.
3M Classify the given record using naive Bayes.
3S What is the difference between support and confidence?
3L Apply k-means to the given customer data with k = 3 for two iterations and interpret the clusters.
3M Explain how DBSCAN handles noise points.
3M Compute accuracy, precision and recall from the given confusion matrix.
3M Explain why lift is a better measure than confidence for some rules.
3M Explain the steps of the KDD process.
4M Interpret the association rules produced by the tool for the given supermarket data.
4M Explain how you would use a mining tool to segment bank customers.
4M Interpret the given decision tree output and explain two rules it reveals.
4L Analyse the given telecom churn data with a mining tool and report the main patterns.
4M Explain how to detect fraudulent transactions using outlier detection.
4M Evaluate the given clustering result using the silhouette coefficient.
4M Discuss the privacy concerns of mining customer purchase data.
""",
proj="""
3 | Mining algorithms applied correctly to the warehouse data
3 | Association rules, classifiers or clusters interpreted in business terms
3 | Evaluation of the discovered patterns with appropriate measures
3 | Comparison of at least two mining techniques on the same data
4 | Effective use of a mining tool with a documented workflow
4 | Visualisations that communicate the patterns clearly
4 | Recommendations to the business based on the analysis
4 | Report and presentation
""",
)

course('CSC467',
clos="""
2 | Explain IoT architectures, devices, communication protocols and platforms. [C2 – Understand]
5 | Use microcontroller boards, sensors and IoT cloud platforms to collect and visualise data. [C3 – Apply]
4 | Develop IoT applications that use MQTT or HTTP, edge processing and data analytics. [C6 – Create]
8 | Evaluate the security, privacy and societal implications of IoT deployments. [C5 – Evaluate]
""",
weeks="""
1 | Introduction to IoT and its applications
1 | IoT reference architectures
1 | Sensors, actuators and IoT devices
1 | Wireless technologies: Wi-Fi, BLE, Zigbee and LoRaWAN
2 | Programming ESP32 and Arduino boards
2 | Reading sensors and controlling actuators
2 | IoT cloud platforms and dashboards
2 | Data formats: JSON and CBOR
3 | Messaging protocols: MQTT and CoAP
3 | REST APIs for IoT
3 | Edge and fog computing
3 | IoT data analytics
3 | Smart agriculture and smart city case studies
4 | IoT security threats and defences
4 | Privacy and data governance
4 | Societal and environmental impact of IoT
""",
bp=T1,
bank="""
1S Define the Internet of Things and give three applications in Pakistan.
1M Explain the layers of a typical IoT architecture.
1M Compare Wi-Fi, BLE, Zigbee and LoRaWAN for range, power and data rate.
1M Explain the difference between a sensor and an actuator with examples.
1S What is a gateway in an IoT system?
1M Explain the characteristics of IoT devices that constrain software design.
1M Choose a wireless technology for soil-moisture sensors spread across a 10 km farm and justify it.
1S What is LPWAN?
1M Explain the role of IoT platforms in device management.
1M Compare analog and digital sensors.
1L Explain the architecture of a smart parking system from sensors to the mobile app.
1S What does M2M mean?
1M Explain how IoT differs from traditional embedded systems.
1M Explain the concept of a digital twin.
1M Explain why IPv6 matters for IoT.
1M Explain how energy harvesting can power IoT nodes.
2M Write code for an ESP32 that reads a DHT22 sensor and prints temperature and humidity.
2M Write code that turns on a fan through a relay when the temperature exceeds 30 degrees.
2M Send sensor readings to a cloud dashboard and describe the configuration steps.
2M Format the given sensor readings as JSON with timestamps.
2M Connect an ESP32 to Wi-Fi and handle reconnection after a dropped connection.
2S What is the purpose of a pull-up resistor on a sensor line?
2M Calibrate an analog light sensor and convert its readings to lux.
2M Configure an alert on the cloud dashboard when soil moisture drops below a threshold.
2M Read a PIR motion sensor and log events with timestamps.
2L Build and describe a weather station that sends readings every minute to a cloud dashboard.
2S Why does an ESP32 use deep sleep?
2M Compare JSON and CBOR for constrained devices.
2M Explain how to use a real-time clock module for timestamping.
2M Explain over-the-air firmware updates.
2M Read a soil-moisture sensor and smooth the readings with a moving average.
3M Explain the MQTT publish-subscribe model with topics and QoS levels.
3M Write code that publishes sensor data to an MQTT broker and subscribes to a control topic.
3M Compare MQTT and CoAP.
3M Explain how edge computing reduces latency and bandwidth.
3M Design a REST API for controlling smart lights.
3S What is a retained message in MQTT?
3L Develop a smart irrigation system that uses soil moisture and weather forecasts to control a pump.
3M Explain how to detect anomalies in sensor data streams.
3M Design a fog node that aggregates data from twenty sensors before sending to the cloud.
3M Explain how to store time-series sensor data efficiently.
4M Evaluate the security risks of default passwords on IoT cameras.
4M Explain how TLS and device certificates secure MQTT communication.
4M Evaluate the privacy issues of smart home devices that record audio.
4L Evaluate the benefits and risks of deploying smart meters across Lahore.
4M Explain how the Mirai botnet exploited IoT devices.
4M Discuss the environmental impact of billions of IoT devices and e-waste.
4M Evaluate who should own the data collected by a smart city's sensors.
""",
proj="""
3 | Working IoT prototype with sensors, actuators and connectivity
3 | Messaging over MQTT or HTTP with reliable reconnection
3 | Edge processing or analytics that adds value to raw readings
3 | Dashboard that shows live and historical data
4 | Security: authentication and encryption of device communication
4 | Privacy: data minimisation and consent for collected data
4 | Assessment of the system's societal and environmental impact
4 | Demonstration and report
""",
)

course('CSC478',
clos="""
2 | Explain switching concepts, including VLANs, trunking, spanning tree and link aggregation. [C2 – Understand]
3 | Analyze the operation and path selection of routing protocols such as OSPF, EIGRP and BGP. [C4 – Analyze]
5 | Configure routers and switches using the command-line interface and network simulators. [C3 – Apply]
4 | Design an enterprise network with redundancy, security and scalable addressing. [C6 – Create]
""",
weeks="""
1 | Switching fundamentals and MAC learning
1 | VLANs and trunking with 802.1Q
1 | Spanning Tree Protocol and Rapid STP
1 | EtherChannel and link aggregation
2 | Routing fundamentals and the routing table
2 | Static routing and floating static routes
2 | OSPF: areas, LSAs and DR election
2 | EIGRP: DUAL and metrics
3 | Router and switch configuration with the CLI
3 | Inter-VLAN routing and layer-3 switches
3 | First-hop redundancy: HSRP and VRRP
3 | DHCP, NAT and ACL configuration
3 | BGP basics
4 | Hierarchical network design
4 | Network security: port security and DHCP snooping
4 | Enterprise network design case study
""",
bp=T1,
bank="""
1S Explain how a switch builds its MAC address table.
1M Explain the purpose of VLANs and their benefits in a campus network.
1M Explain 802.1Q tagging and the native VLAN.
1M Explain how STP elects the root bridge and blocks redundant links.
1M Compare STP and Rapid STP convergence.
1S What is a broadcast storm?
1M Explain EtherChannel and the role of LACP.
1M Determine the root bridge and port roles in the given switched topology.
1S What is an access port?
1M Explain the problems that VLAN hopping attacks exploit.
1L Analyse the given switched network with redundant links and explain how STP prevents loops.
1S What is a collision domain?
1M Explain PortFast and BPDU guard.
1M Explain how a layer-2 loop affects the network.
1M Compare access and trunk ports.
1M Explain the voice VLAN and why it is used.
2M Explain how a router chooses a route using administrative distance and metric.
2M Explain the OSPF neighbour states and adjacency formation.
2M Explain DR and BDR election in OSPF.
2M Explain the EIGRP DUAL algorithm with successor and feasible successor.
2M Compare OSPF and EIGRP.
2S What is a floating static route?
2M Explain the OSPF LSA types in a multi-area network.
2M Compute the OSPF cost of the given path.
2M Explain route summarisation and its benefits.
2L Analyse the routing tables of the given multi-area OSPF network and trace a packet's path.
2S What is a default route?
2M Explain why BGP is used between autonomous systems.
2M Explain the BGP path-selection attributes.
2M Explain split horizon and route poisoning.
2M Explain how a routing loop can form with static routes.
3M Write the commands to create VLANs 10 and 20 and assign ports on a switch.
3M Write the commands to configure a trunk and allow only VLANs 10 and 20.
3M Configure inter-VLAN routing on a layer-3 switch.
3M Write the commands to configure single-area OSPF on a router.
3M Configure HSRP for two routers providing a default gateway.
3S Which command shows the routing table?
3L Configure the given three-router network with OSPF, DHCP and NAT and verify connectivity.
3M Configure an extended ACL that permits only web traffic to the server subnet.
3M Configure port security to allow two MAC addresses on an access port.
3M Configure a DHCP pool on a router for VLAN 10.
3M Write the commands to back up and restore a router configuration.
4M Design a three-tier hierarchical network for a university campus.
4M Design an addressing scheme for an enterprise with five sites.
4L Design a redundant enterprise network for a hospital and justify the protocols used.
4M Explain how DHCP snooping protects the network.
4M Design first-hop redundancy for a branch office.
4M Explain how to secure the management plane of network devices.
4M Recommend between OSPF and EIGRP for a multi-vendor enterprise network.
""",
proj="""
3 | Switching and routing configured correctly in the simulator
3 | Verification output showing convergence and connectivity
3 | Troubleshooting of injected faults documented
3 | Configuration files neat and commented
4 | Hierarchical design with redundancy at core and distribution
4 | Scalable addressing and summarisation plan
4 | Security controls at access and management layers
4 | Design report and demonstration
""",
)

course('CSC437',
clos="""
2 | Explain the building blocks of blockchains: hash functions, Merkle trees, digital signatures and distributed ledgers. [C2 – Understand]
3 | Analyze consensus mechanisms, their security properties and common attacks on blockchain systems. [C4 – Analyze]
4 | Develop and test smart contracts and decentralised applications on a blockchain platform. [C6 – Create]
8 | Evaluate the legal, regulatory and societal implications of blockchain and cryptocurrencies, including in Pakistan. [C5 – Evaluate]
""",
weeks="""
1 | Introduction to distributed ledgers and blockchain
1 | Cryptographic hash functions and Merkle trees
1 | Digital signatures and wallets
1 | Bitcoin: transactions, blocks and UTXOs
2 | Proof of work and mining
2 | Proof of stake and other consensus protocols
2 | Byzantine fault tolerance and permissioned blockchains
2 | Attacks: double spending, 51% and selfish mining
3 | Ethereum and the EVM
3 | Smart contracts in Solidity
3 | Testing and security of smart contracts
3 | Decentralised applications and tokens
3 | Layer-2 solutions and scalability
4 | Blockchain in finance, supply chains and land records
4 | Regulation of cryptocurrencies
4 | Societal and environmental issues
""",
bp=T1,
bank="""
1S List three properties of a cryptographic hash function.
1M Build the Merkle tree for four given transactions and explain how inclusion is proved.
1M Explain how digital signatures authorise a transaction.
1M Explain the structure of a block header.
1M Explain the UTXO model with an example of a payment with change.
1S What is a nonce in a block?
1M Explain why changing an old block invalidates all later blocks.
1M Compare public, private and consortium blockchains.
1S What is a wallet?
1M Explain how a node verifies a new transaction.
1L Explain how Bitcoin achieves a tamper-evident ledger without a central authority.
1S What is a distributed ledger?
1M Explain the difference between the account model and the UTXO model.
1M Explain how public and private keys generate an address.
1M Explain the role of timestamps in a blockchain.
1M Explain the difference between a hot wallet and a cold wallet.
2M Explain how proof of work makes it expensive to rewrite history.
2M Compare proof of work and proof of stake.
2M Explain the 51% attack and its consequences.
2M Explain practical Byzantine fault tolerance and why it suits permissioned blockchains.
2M Explain selfish mining.
2S What is a fork? Distinguish soft and hard forks.
2M Analyse the energy cost of proof of work.
2M Explain how the difficulty adjustment works in Bitcoin.
2M Explain finality in proof-of-stake systems.
2L Analyse the security of the given consensus protocol against double spending.
2S What is a Sybil attack?
2M Explain the blockchain trilemma.
2M Explain slashing in proof of stake.
2M Explain how a double-spend attempt is detected and resolved.
2M Explain why permissioned blockchains need fewer resources for consensus.
3M Write a Solidity contract for a simple voting system.
3M Write a Solidity contract for an ERC-20 style token with transfer and balance functions.
3M Explain gas and why infinite loops are prevented in the EVM.
3M Explain the reentrancy attack and how to prevent it.
3M Write tests for the given smart contract.
3S What is a decentralised application?
3L Develop a smart contract for an escrow service and explain its security considerations.
3M Explain how an oracle brings external data into a smart contract.
3M Explain how layer-2 rollups improve scalability.
3M Explain the difference between storage and memory in Solidity.
3M Write a Solidity function with access control so that only the owner can withdraw funds.
4M Evaluate the use of blockchain for land records in Pakistan.
4M Discuss the State Bank of Pakistan's position on cryptocurrencies.
4M Evaluate the environmental impact of cryptocurrency mining.
4L Evaluate whether blockchain is suitable for tracking the cotton supply chain in Pakistan.
4M Discuss the risks of cryptocurrencies for ordinary investors.
4M Evaluate the privacy implications of public blockchains.
4M Discuss how blockchain could reduce corruption in government procurement.
""",
proj="""
3 | Smart contracts implement the required business logic correctly
3 | Automated tests cover normal and attack scenarios
3 | Front end interacts with the contracts through a wallet
3 | Gas usage measured and optimised
4 | Security review of the contracts against known vulnerabilities
4 | Analysis of legal and regulatory issues for the application
4 | Discussion of societal impact and suitability of blockchain for the problem
4 | Demonstration and report
""",
)

course('CSC439',
clos="""
2 | Explain image formation, colour spaces and image filtering operations. [C2 – Understand]
3 | Analyze feature detection, matching and multi-view geometry for given vision problems. [C4 – Analyze]
4 | Develop image classification and object detection solutions using convolutional neural networks. [C3 – Apply]
8 | Evaluate the societal impact of vision systems, including privacy, bias and surveillance concerns. [C5 – Evaluate]
""",
weeks="""
1 | Image formation and the pinhole camera
1 | Colour spaces and image representation
1 | Linear filtering and convolution
1 | Edge detection
2 | Corner and blob detection
2 | Feature descriptors: SIFT and ORB
2 | Feature matching and RANSAC
2 | Homographies and image stitching
3 | Camera calibration and stereo vision
3 | Image classification with CNNs
3 | Transfer learning for vision
3 | Object detection: R-CNN family and YOLO
3 | Semantic segmentation
4 | Evaluating vision systems
4 | Bias and fairness in face analysis
4 | Privacy and surveillance
""",
bp=T1,
bank="""
1S Explain the pinhole camera model.
1M Convert the given RGB pixel to grayscale and to HSV.
1M Apply a 3x3 mean filter to the given image patch.
1M Explain convolution and correlation and their difference.
1M Compute the Sobel gradients at the centre of the given patch.
1S What is aliasing?
1M Explain Gaussian smoothing and the effect of sigma.
1M Explain the steps of the Canny edge detector.
1S What is a kernel in image filtering?
1M Explain histogram equalisation.
1L Design a filtering pipeline to remove noise and detect edges in X-ray images and justify each step.
1S Explain the difference between RGB and HSV colour spaces.
1M Explain image pyramids and their use.
1M Explain the effect of image resolution on recognition.
1M Explain median filtering for salt-and-pepper noise.
1M Explain the focal length and its effect on the field of view.
2M Explain the Harris corner detector.
2M Explain how SIFT achieves scale and rotation invariance.
2M Explain RANSAC for fitting a homography.
2M Compute the homography given four point correspondences.
2M Explain how image stitching works.
2S What is a feature descriptor?
2M Explain epipolar geometry.
2M Explain how stereo disparity gives depth.
2M Explain camera calibration and intrinsic parameters.
2L Analyse why feature matching fails on the given image pair and propose a fix.
2S What is the ratio test in feature matching?
2M Compare ORB and SIFT.
2M Explain how optical flow estimates motion.
2M Explain the difference between affine and projective transformations.
2M Explain how blob detection with the Laplacian of Gaussian works.
3M Explain the layers of a convolutional neural network.
3M Compute the output size of a convolution layer with the given input and parameters.
3M Explain transfer learning for a small image dataset.
3M Explain how YOLO performs object detection.
3M Explain intersection over union and mean average precision.
3S What is pooling?
3L Develop a solution to detect helmets on motorcyclists from traffic camera images.
3M Explain semantic and instance segmentation.
3M Explain data augmentation for vision tasks.
3M Explain non-maximum suppression in object detection.
3M Explain how a fully convolutional network produces segmentation maps.
4M Evaluate the privacy concerns of facial recognition in public spaces.
4M Discuss bias in face analysis systems and its causes.
4M Evaluate the use of vision systems for traffic enforcement in Pakistan.
4L Evaluate the societal impact of mass video surveillance with automated recognition.
4M Discuss how vision datasets should be collected ethically.
4M Explain how to test a vision system for fairness across groups.
4M Evaluate the consent issues of using CCTV footage to train models.
""",
proj="""
3 | Classification or detection model trained on a relevant dataset
3 | Evaluation with appropriate metrics such as accuracy, IoU or mAP
3 | Data augmentation and transfer learning applied sensibly
3 | Error analysis of failure cases
4 | Bias assessment across lighting, skin tone or other relevant groups
4 | Privacy safeguards in data collection and use
4 | Discussion of societal impact of deploying the system
4 | Demonstration and report
""",
)
