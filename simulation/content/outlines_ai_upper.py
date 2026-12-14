"""BSAI courses of semesters six to eight."""
from ._dsl import course

T1 = "A1:1 A2:2 A3:3,4 Q1:1 Q2:2 Q3:3 CP1:3,4 M1:1,2 F1:1,2,3,4"

course('AIC364',
clos="""
2 | Explain the production, perception and digital representation of speech signals. [C2 – Understand]
3 | Analyze speech signals using spectral analysis and features such as MFCCs and pitch. [C4 – Analyze]
4 | Develop speech recognition systems using statistical and neural approaches. [C6 – Create]
5 | Use speech toolkits and pretrained models to build speech recognition and synthesis applications. [C3 – Apply]
""",
weeks="""
1 | Speech production and the vocal tract
1 | Phonetics and phonology, including Urdu phonemes
1 | Hearing and speech perception
1 | Digitising speech: sampling and quantisation
2 | Short-time analysis and windowing
2 | Fourier analysis and spectrograms
2 | Linear prediction and formants
2 | Pitch detection and MFCC features
3 | Speech recognition: the statistical framework
3 | HMM-GMM acoustic models
3 | Language models and decoding
3 | End-to-end ASR: CTC and attention
3 | Speaker recognition
4 | Speech toolkits and pretrained models
4 | Text-to-speech synthesis
4 | Applications and evaluation
""",
bp=T1,
bank="""
1S Describe the role of the vocal folds and vocal tract in producing speech.
1M Explain the difference between voiced and unvoiced sounds with examples.
1M Explain the source-filter model of speech production.
1M Explain why speech is usually sampled at 16 kHz.
1S What is a phoneme?
1M Classify the given Urdu consonants by place and manner of articulation.
1M Explain the frequency range and sensitivity of human hearing.
1M Explain the mel scale and why it is used.
1S What is quantisation noise?
1M Compute the storage needed for one minute of 16-bit speech at 16 kHz.
1L Explain how the physiology of speech production shapes the features used in speech recognition.
1S What is a formant?
1M Explain coarticulation and its effect on recognition.
1M Explain the difference between phonetics and phonology.
1M Explain the effect of the Nyquist rate on speech quality.
1M Explain prosody and its role in meaning.
2M Explain why speech is analysed in short overlapping frames.
2M Compare rectangular and Hamming windows.
2M Read the given spectrogram and identify voiced regions and formants.
2M Explain the steps of computing MFCC features.
2M Explain autocorrelation-based pitch detection.
2S What is a spectrogram?
2M Explain linear predictive coding of speech.
2M Explain zero-crossing rate and short-time energy for voice activity detection.
2M Explain delta and delta-delta features.
2L Analyse the given two spectrograms of the same word by different speakers and explain the differences.
2S What is pre-emphasis?
2M Compute the frame count for a 2-second signal with 25 ms frames and 10 ms shift.
2M Explain the cepstrum and its use in separating source and filter.
2M Explain how background noise affects MFCC features.
2M Explain spectral subtraction for noise reduction.
3M Explain the statistical formulation of speech recognition.
3M Explain the three problems of HMMs and their algorithms.
3M Explain how a GMM models acoustic features.
3M Explain how a language model helps decoding.
3M Explain the CTC loss for end-to-end ASR.
3S What is word error rate?
3L Develop the design of an Urdu digit recogniser, from data collection to decoding.
3M Compute the word error rate for the given reference and hypothesis.
3M Explain speaker verification and the equal error rate.
3M Explain how data augmentation with speed and noise perturbation improves ASR.
3S What is a pronunciation lexicon?
4M Use a pretrained model to transcribe the given audio and evaluate its accuracy.
4M Explain the components of a text-to-speech system.
4M Explain how to fine-tune a pretrained ASR model on a small Urdu dataset.
4L Use a speech toolkit to build and evaluate a voice command system for a smart home.
4M Compare concatenative and neural speech synthesis.
4M Explain how to evaluate synthesised speech using mean opinion scores.
""",
proj="""
3 | Recognition model trained and decoded for the chosen vocabulary
3 | Word error rate measured on held-out speakers
3 | Feature extraction pipeline implemented and justified
3 | Analysis of errors by speaker, noise and word
4 | Effective use of a speech toolkit or pretrained model
4 | Application integrates recognition or synthesis end to end
4 | Robustness tested with background noise
4 | Demonstration and report
""",
)

course('AIC365',
clos="""
2 | Apply coordinate transformations and forward and inverse kinematics to robot manipulators and mobile robots. [C3 – Apply]
3 | Analyze robot sensing, localisation and mapping for given robot scenarios. [C4 – Analyze]
4 | Design path planning and control solutions for mobile robots. [C6 – Create]
5 | Use ROS and robot simulators to implement and test robot behaviours. [C3 – Apply]
""",
weeks="""
1 | Introduction to robotics and robot types
1 | Coordinate frames and rigid-body transformations
1 | Forward kinematics and DH parameters
1 | Inverse kinematics
2 | Mobile robot kinematics
2 | Robot sensors: encoders, IMUs, lidar and cameras
2 | Probabilistic localisation and the Kalman filter
2 | Particle filters and Monte Carlo localisation
3 | Mapping and SLAM
3 | Path planning: graph search and sampling-based planners
3 | Obstacle avoidance
3 | Feedback control and PID
4 | Introduction to ROS
4 | Simulation with Gazebo
4 | Robot applications in industry and agriculture
4 | Safety and ethics in robotics
""",
bp=T1,
bank="""
1S Classify robots by locomotion and application with examples.
1M Compute the homogeneous transformation for a rotation of 90 degrees about z followed by a translation of (2, 0, 1).
1M Compute the forward kinematics of the given two-link planar arm.
1M Write the DH parameters of the given three-joint manipulator.
1M Solve the inverse kinematics of a two-link planar arm for the given end-effector position.
1S What is a degree of freedom?
1M Explain the workspace of a manipulator.
1M Explain singularities in robot manipulators.
1S What is an end effector?
1M Compose the two given transformations and interpret the result.
1L Derive the forward kinematics of the given SCARA robot and compute its end-effector position.
1S What is a rotation matrix?
1M Explain the difference between joint space and task space.
1M Explain Euler angles and gimbal lock.
1M Compute the pose of a mobile robot after the given wheel motions.
1M Explain the Jacobian of a manipulator and what it relates.
2M Explain how wheel encoders estimate a robot's motion and their sources of error.
2M Compare lidar, sonar and cameras for obstacle detection.
2M Explain the prediction and update steps of the Kalman filter.
2M Explain Monte Carlo localisation with particles.
2M Explain the kinematics of a differential-drive robot.
2S What is odometry drift?
2M Explain how an IMU measures orientation.
2M Explain sensor fusion with an example.
2M Explain the kidnapped-robot problem.
2L Analyse how a warehouse robot can localise itself using lidar and a known map.
2S What is a belief in probabilistic robotics?
2M Explain occupancy grid mapping.
2M Explain the SLAM problem and why it is hard.
2M Explain loop closure in SLAM.
2M Explain the difference between global and local localisation.
3M Apply A* to find a path for a robot on the given occupancy grid.
3M Explain the RRT algorithm.
3M Explain the configuration space of a mobile robot.
3M Explain potential-field obstacle avoidance and its local-minimum problem.
3M Tune a PID controller for the given step response.
3S What is the derivative term in PID control?
3L Design a navigation system for a delivery robot in a hospital corridor.
3M Explain the dynamic window approach.
3M Compare PRM and RRT planners.
3M Design a coverage path for a robot mowing a rectangular field with one obstacle.
3M Explain cascaded PID control for a robot's heading and speed.
3S What is the integral term in PID control used for?
4M Explain ROS nodes, topics and services.
4M Write a ROS node that publishes velocity commands.
4M Explain how to simulate a robot in Gazebo with sensors.
4L Use ROS and a simulator to implement wall following for a mobile robot.
4M Explain how to record and replay sensor data with rosbag.
4M Explain the safety considerations for robots working near people.
""",
proj="""
3 | Robot localises and plans paths in the simulated environment
3 | Controller tuned to follow the planned path smoothly
3 | Obstacle avoidance tested with dynamic obstacles
3 | Analysis of failure cases and sensor noise
4 | ROS nodes structured with clear topics and services
4 | Simulation set up with realistic sensors in Gazebo
4 | Recorded experiments with logs and plots
4 | Demonstration and report
""",
)

course('AIC471',
clos="""
2 | Apply Markov decision processes, value functions and Bellman equations to formulate sequential decision problems. [C3 – Apply]
3 | Analyze dynamic programming, Monte Carlo and temporal-difference methods for prediction and control. [C4 – Analyze]
4 | Develop deep reinforcement learning agents using value-based and policy-gradient methods. [C6 – Create]
9 | Evaluate the safety, reward-design and ethical risks of deploying reinforcement learning agents. [C5 – Evaluate]
""",
weeks="""
1 | The reinforcement learning problem
1 | Multi-armed bandits and exploration
1 | Markov decision processes
1 | Value functions and Bellman equations
2 | Dynamic programming: policy and value iteration
2 | Monte Carlo methods
2 | Temporal-difference learning: TD(0) and SARSA
2 | Q-learning and off-policy learning
3 | Function approximation
3 | Deep Q-networks
3 | Policy gradients and REINFORCE
3 | Actor-critic methods and PPO
3 | Model-based RL and planning
4 | Reward design and reward hacking
4 | Safe RL and RL from human feedback
4 | Applications and ethical issues
""",
bp=T1,
bank="""
1S Define state, action, reward and policy in reinforcement learning.
1M Formulate a robot vacuum cleaner task as an MDP.
1M Compute the discounted return for the given rewards with gamma = 0.9.
1M Explain the exploration-exploitation dilemma with the multi-armed bandit.
1M Apply epsilon-greedy action selection to the given value estimates.
1S What is the discount factor?
1M Write the Bellman expectation equation for the state-value function.
1M Write the Bellman optimality equation for the action-value function.
1S What is the Markov property?
1M Compute the value of a state for the given policy in a two-state MDP.
1L Formulate traffic-signal control at an intersection as an MDP, defining states, actions and rewards.
1S What is a policy?
1M Explain the upper confidence bound method for bandits.
1M Compare episodic and continuing tasks.
1M Explain why rewards must be designed carefully.
1M Explain the difference between state values and action values.
2M Perform two iterations of value iteration on the given grid world.
2M Explain policy iteration and why it converges.
2M Compare Monte Carlo and TD learning.
2M Apply the TD(0) update to the given transition.
2M Apply the Q-learning update to the given transition.
2S What is bootstrapping?
2M Compare SARSA and Q-learning on the cliff-walking problem.
2M Explain first-visit Monte Carlo prediction.
2M Explain eligibility traces.
2L Analyse why Q-learning learns the optimal path while SARSA learns a safer path on cliff walking.
2S What is on-policy learning?
2M Explain importance sampling in off-policy Monte Carlo.
2M Explain n-step TD methods.
2M Explain why dynamic programming needs a model of the environment.
2M Explain the convergence conditions of Q-learning.
3M Explain the role of experience replay and target networks in DQN.
3M Derive the REINFORCE policy-gradient update.
3M Explain the actor-critic architecture.
3M Explain the clipped objective of PPO.
3M Explain why function approximation is needed in large state spaces.
3S What is a baseline in policy gradients?
3L Develop a DQN agent for the CartPole task and describe the training setup.
3M Compare value-based and policy-based methods.
3M Explain Dyna-Q and model-based planning.
3M Explain the deadly triad in reinforcement learning.
4M Evaluate a case of reward hacking and how it could be prevented.
4M Explain reinforcement learning from human feedback.
4M Evaluate the risks of using RL to optimise social media engagement.
4L Evaluate the ethical and safety issues of deploying an RL agent to control a power grid.
4M Explain safe exploration and why it matters for robots.
4M Discuss who is accountable when an RL-based trading agent causes losses.
""",
proj="""
3 | Agent implemented with a suitable deep RL algorithm
3 | Training curves and hyperparameters documented
3 | Comparison with a baseline or simpler method
3 | Analysis of learned behaviour and failure modes
4 | Reward design justified and tested for unintended behaviour
4 | Safety constraints considered in the environment
4 | Discussion of ethical implications of the application
4 | Demonstration and report
""",
)

course('AIC481',
clos="""
2 | Explain big data characteristics, distributed storage and the Hadoop ecosystem. [C2 – Understand]
5 | Use Apache Spark to process, query and analyse large datasets. [C3 – Apply]
4 | Design batch and streaming data pipelines for large-scale analytics. [C6 – Create]
8 | Evaluate the privacy, governance and societal implications of big data analytics. [C5 – Evaluate]
""",
weeks="""
1 | Big data: volume, velocity, variety and veracity
1 | Distributed file systems and HDFS
1 | MapReduce programming model
1 | The Hadoop ecosystem
2 | Apache Spark architecture and RDDs
2 | Spark DataFrames and Spark SQL
2 | Machine learning at scale with Spark MLlib
2 | Graph processing at scale
3 | Data lakes and lakehouses
3 | Data ingestion and ETL at scale
3 | Stream processing with Kafka and Spark Streaming
3 | NoSQL stores for big data
3 | Workflow orchestration
4 | Data governance and quality
4 | Privacy, anonymisation and regulation
4 | Big data for social good and its risks
""",
bp=T1,
bank="""
1S Explain the four Vs of big data with examples.
1M Explain how HDFS stores a large file across a cluster.
1M Explain replication and fault tolerance in HDFS.
1M Write map and reduce functions to count word frequencies.
1M Explain the shuffle and sort phase of MapReduce.
1S What is a NameNode?
1M Explain the role of YARN in Hadoop.
1M Explain why moving computation to data is efficient.
1S What is data locality?
1M Explain the components of the Hadoop ecosystem: Hive, HBase and Sqoop.
1L Explain how MapReduce computes the average rating per product from a large ratings file.
1S Explain the difference between structured and unstructured data.
1M Explain the limitations of MapReduce for iterative algorithms.
1M Explain the CAP theorem in the context of big data stores.
1M Explain horizontal scaling versus vertical scaling.
1M Write a MapReduce job that finds the maximum temperature per year.
2M Explain transformations and actions in Spark with examples.
2M Explain lazy evaluation in Spark.
2M Write Spark DataFrame code to compute the top ten products by revenue.
2M Write a Spark SQL query for the given analytical question.
2M Explain caching and persistence in Spark.
2S What is an RDD?
2M Train a logistic regression model with Spark MLlib on the given data.
2M Explain narrow and wide dependencies.
2M Explain how partitioning affects Spark performance.
2L Write a Spark job that joins sales and customer data and computes monthly revenue by city.
2S What is a DAG in Spark?
2M Compute PageRank on the given small graph with GraphX concepts.
2M Explain broadcast variables and accumulators.
2M Explain skewed joins and how to handle them in Spark.
2M Explain the Catalyst optimiser in Spark SQL.
3M Compare a data lake and a data warehouse.
3M Design an ingestion pipeline for clickstream data.
3M Explain Kafka topics, partitions and consumer groups.
3M Explain windowed aggregation in stream processing.
3M Compare batch and stream processing.
3S What is a lakehouse?
3L Design a pipeline that processes ride-hailing trip data in real time and produces hourly demand forecasts.
3M Explain exactly-once processing.
3M Design a workflow that runs daily ETL with retries and alerts.
3M Explain schema evolution in a data lake and how table formats handle it.
3S What is a consumer offset in Kafka?
4M Evaluate the privacy risks of analysing mobile phone location data.
4M Explain k-anonymity and its limitations.
4M Explain data governance and the role of a data catalogue.
4L Evaluate the use of big data analytics by a government to target welfare programmes.
4M Discuss bias in big data and its effect on decisions.
4M Explain data quality dimensions and how to monitor them.
""",
proj="""
3 | Pipeline processes the full dataset at scale
3 | Spark jobs tuned for performance with evidence
3 | Streaming or batch design suited to the use case
3 | Analytical results correct and well presented
4 | Data quality checks built into the pipeline
4 | Privacy protection applied to personal data
4 | Governance: lineage and documentation of datasets
4 | Demonstration and report
""",
)

course('AIC482',
clos="""
2 | Explain probabilistic generative modelling and variational autoencoders. [C2 – Understand]
3 | Analyze generative adversarial networks and diffusion models, including their training dynamics. [C4 – Analyze]
4 | Develop applications with large language models using prompting, fine-tuning and retrieval augmentation. [C6 – Create]
9 | Evaluate the ethical, legal and societal issues of generative AI such as deepfakes, copyright and misuse. [C5 – Evaluate]
""",
weeks="""
1 | Generative versus discriminative models
1 | Probability review and maximum likelihood
1 | Autoencoders and variational autoencoders
1 | Autoregressive models
2 | Generative adversarial networks
2 | GAN training problems and improvements
2 | Diffusion models
2 | Evaluating generative models
3 | Transformers and large language models
3 | Prompt engineering
3 | Fine-tuning and parameter-efficient methods
3 | Retrieval-augmented generation
3 | Building LLM applications and agents
4 | Deepfakes and misinformation
4 | Copyright, licensing and data consent
4 | Responsible deployment of generative AI
""",
bp=T1,
bank="""
1S Distinguish between generative and discriminative models.
1M Explain the encoder, decoder and latent space of an autoencoder.
1M Explain the reparameterisation trick in VAEs.
1M Explain the two terms of the VAE loss.
1M Explain how autoregressive models generate data one element at a time.
1S What is a latent variable?
1M Explain why maximising likelihood is a natural objective for generative models.
1M Explain how a VAE can interpolate between two images.
1S What is posterior collapse?
1M Compare autoencoders and VAEs.
1L Explain how a VAE could be used to generate new handwritten digits and what limits its sample quality.
1S What is KL divergence?
1M Explain sampling temperature in autoregressive generation.
1M Explain the difference between explicit and implicit density models.
1M Explain why autoregressive models are slow at generation time.
1M Explain the evidence lower bound.
2M Explain the minimax objective of a GAN.
2M Explain mode collapse and two remedies.
2M Explain the forward and reverse processes of diffusion models.
2M Compare GANs, VAEs and diffusion models.
2M Explain the Frechet Inception Distance.
2S What is the discriminator in a GAN?
2M Explain conditional GANs.
2M Explain classifier-free guidance in diffusion models.
2M Explain the Wasserstein GAN and why it stabilises training.
2L Analyse the given GAN training curves and identify the problems.
2S What is a noise schedule?
2M Explain how text conditioning works in text-to-image models.
2M Explain why diffusion sampling needs many steps and how it can be accelerated.
2M Explain how CycleGAN translates images without paired data.
2M Explain the limitations of the Inception Score.
3M Write a few-shot prompt that extracts invoice fields from text.
3M Explain chain-of-thought prompting.
3M Explain LoRA fine-tuning.
3M Design a retrieval-augmented system for answering questions on university regulations.
3M Explain how embeddings are used for retrieval.
3S What is a context window?
3L Develop an LLM-based assistant for a customer support team, including retrieval, prompting and evaluation.
3M Explain hallucination and how to reduce it.
3M Explain how to evaluate an LLM application.
3M Explain tool use and function calling in LLM agents.
4M Evaluate the risks of deepfake videos in elections.
4M Discuss copyright issues in training generative models on web data.
4M Evaluate the misuse risks of a text generator and propose safeguards.
4L Evaluate the ethical issues of using generative AI in university assessments.
4M Explain watermarking of AI-generated content.
4M Discuss the impact of generative AI on creative professions.
""",
proj="""
3 | Generative application built with a suitable model or API
3 | Prompting, fine-tuning or retrieval designed for the task
3 | Evaluation of output quality with defined criteria
3 | Comparison of design alternatives with results
4 | Safeguards against misuse and harmful outputs
4 | Licensing and consent of data and models respected
4 | Ethical analysis of the application's impact
4 | Demonstration and report
""",
)

course('AIC483',
clos="""
2 | Explain the need for interpretability and the main types of explanations in machine learning. [C2 – Understand]
3 | Analyze model behaviour using post-hoc explanation methods such as LIME, SHAP and saliency maps. [C4 – Analyze]
4 | Design interpretable models and explanation interfaces suited to their users. [C6 – Create]
9 | Evaluate fairness, accountability and regulatory requirements for explainable AI systems. [C5 – Evaluate]
""",
weeks="""
1 | Why explainability matters
1 | Interpretability: definitions and taxonomy
1 | Intrinsically interpretable models
2 | Feature importance and partial dependence
2 | LIME
2 | SHAP values
2 | Explaining deep networks: saliency and integrated gradients
3 | Counterfactual explanations
3 | Concept-based explanations
3 | Designing explanation interfaces for users
3 | Evaluating explanations
3 | Interpretable models for tabular data in practice
4 | Fairness definitions and metrics
4 | Accountability and auditing of AI systems
4 | Regulation and the right to explanation
4 | Case studies in healthcare and finance
""",
bp=T1,
bank="""
1S Explain the difference between interpretability and explainability.
1M Explain why a bank needs explanations for its credit-scoring model.
1M Distinguish between global and local explanations with examples.
1M Distinguish between model-specific and model-agnostic explanation methods.
1M Explain why decision trees and linear models are considered interpretable.
1S What is a black-box model?
1M Explain the accuracy-interpretability trade-off.
1M Interpret the coefficients of the given logistic regression model.
1S What is a surrogate model?
1M Explain generalised additive models.
1L Explain why explainability is critical in medical diagnosis systems, with an example.
1S What is a rule list?
1M Explain how a decision tree can be read as rules.
1M Explain the risks of relying on explanations that seem plausible but are wrong.
1M Explain the difference between transparency and post-hoc explanation.
1M Compare explaining a model with explaining a single prediction.
2M Explain permutation feature importance.
2M Interpret the given partial dependence plot.
2M Explain how LIME produces a local explanation.
2M Explain Shapley values and their properties.
2M Interpret the given SHAP summary plot.
2S What is a saliency map?
2M Explain integrated gradients.
2M Explain the instability of LIME explanations.
2M Compare LIME and SHAP.
2L Analyse the given SHAP explanations of a loan model and identify a possible problem with the model.
2S What is a baseline in integrated gradients?
2M Explain individual conditional expectation plots.
2M Explain how Grad-CAM highlights image regions.
2M Explain why correlated features make importance scores misleading.
2M Explain anchors as explanations.
3M Design a counterfactual explanation for a rejected loan applicant.
3M Explain concept activation vectors.
3M Design an explanation interface for doctors using a diagnosis model.
3M Explain how to evaluate explanations with users.
3M Design an interpretable scoring model for student dropout risk.
3S What is a counterfactual explanation?
3L Design an explainable AI system for screening job applications, including the model and explanation interface.
3M Explain fidelity and plausibility of explanations.
3M Explain how to choose the level of detail for explanations to non-experts.
3M Design a rule-based model with a points system for hospital readmission risk.
3S What is actionability in counterfactual explanations?
4M Compute demographic parity and equal opportunity for the given confusion matrices.
4M Explain the impossibility results among fairness criteria.
4M Explain the right to explanation in data-protection law.
4L Evaluate the accountability of an AI system that denies welfare benefits.
4M Explain how an algorithmic audit is carried out.
4M Evaluate the given model's fairness across gender and region.
""",
proj="""
3 | Explanation methods applied correctly to the chosen model
3 | Global and local explanations compared and interpreted
3 | Explanation interface designed for a defined user group
3 | User evaluation of the explanations
4 | Fairness metrics computed and discussed
4 | Accountability: documentation such as a model card
4 | Regulatory requirements considered for the application
4 | Demonstration and report
""",
)
