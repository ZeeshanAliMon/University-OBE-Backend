"""BSAI courses of semesters three to six."""
from ._dsl import course

T1 = "A1:1 A2:2 A3:3,4 Q1:1 Q2:2 Q3:3 CP1:3,4 M1:1,2 F1:1,2,3,4"
T1_3 = "A1:1 A2:2 A3:3 Q1:1 Q2:2 Q3:3 CP1:2,3 M1:1,2 F1:1,2,3"
T5 = "A1:1,2 A2:3,4 Q1:1 Q2:2 Q3:3 PBL1:3,4 M1:1,2 F1:1,2,3,4"

course('AIC231',
clos="""
2 | Apply Python control structures, functions, collections and object-oriented features to solve computational problems. [C3 – Apply]
5 | Use NumPy, pandas and Matplotlib to manipulate, analyse and visualise data. [C3 – Apply]
4 | Develop Python programs that implement classical AI search and problem-solving techniques. [C6 – Create]
""",
weeks="""
1 | Python basics, types and control flow
1 | Functions, modules and exceptions
1 | Lists, tuples, dictionaries, sets and comprehensions
1 | Object-oriented Python: classes and inheritance
1 | Files, JSON and working with libraries
2 | NumPy arrays and vectorised computation
2 | pandas Series and DataFrames
2 | Data cleaning and transformation with pandas
2 | Grouping, merging and pivoting data
2 | Visualisation with Matplotlib and Seaborn
3 | Representing problems as state spaces in Python
3 | Implementing uninformed search
3 | Implementing heuristic search
3 | Local search and genetic algorithms
3 | Game playing with minimax
3 | Mini-project integration
""",
bp=T1_3,
bank="""
1S Write a list comprehension that returns the squares of the even numbers in a list.
1M Write a function that returns the frequency of each word in a sentence as a dictionary.
1M Write a class BankAccount with deposit, withdraw and a custom exception for overdrafts.
1M Write a function that reads a CSV file without pandas and returns the average of a column.
1S Explain the difference between a list and a tuple in Python.
1M Write a recursive function that flattens a nested list.
1M Write a program that validates email addresses using a regular expression.
1M Write a class hierarchy Shape, Circle and Rectangle with an area method.
1S What does the with statement do when opening a file?
1M Write a function that merges two dictionaries, summing values for common keys.
1L Write a program that reads student records from a JSON file and prints a ranked report.
1S Explain mutable and immutable types with examples.
1M Write a generator that yields the Fibonacci numbers below n.
1M Use a set to find the common and unique items in two lists.
1M Write a function with default and keyword arguments and show three ways to call it.
1M Handle the possible exceptions when converting user input to an integer.
2M Create a 5x5 NumPy array of random integers and compute row means and column maxima.
2M Use broadcasting to normalise each column of a matrix to the range 0 to 1.
2M Load the given CSV with pandas and report the missing values per column.
2M Group the given sales data by region and compute total and average sales.
2M Merge the students and enrolments DataFrames and find students with no enrolments.
2S Explain the difference between loc and iloc.
2M Plot a histogram and a box plot of the given marks and comment on the distribution.
2M Create a pivot table of average marks by program and semester.
2M Replace missing values in the given DataFrame with the column median.
2L Clean, analyse and visualise the given dataset of house prices and report three findings.
2S What is vectorisation and why is it faster than a Python loop?
2M Draw a scatter plot with a regression line using Seaborn.
2M Compute the correlation matrix of the given numeric columns and plot it as a heatmap.
2M Use apply to create a new column that categorises marks into grades.
2M Reshape the given wide table into long format using melt.
3M Represent the 8-puzzle state in Python and write the successor function.
3M Implement BFS that returns the path to the goal in a graph given as a dictionary.
3M Implement A* search for a grid with obstacles using a priority queue.
3M Implement hill climbing for the n-queens problem.
3M Implement minimax for tic-tac-toe.
3S Why is heapq useful for implementing best-first search?
3L Implement a genetic algorithm that maximises the given fitness function and plot the best fitness per generation.
3M Implement depth-limited search and iterative deepening.
3M Implement a heuristic for the 8-puzzle and compare nodes expanded with BFS.
3M Add alpha-beta pruning to the given minimax implementation.
3M Implement simulated annealing for the travelling salesperson problem.
3M Implement uniform-cost search on a weighted graph.
3M Write a class Problem with methods for actions, result and goal test.
3M Visualise the path found by A* on a grid using Matplotlib.
3M Implement backtracking search for the map-colouring problem.
""",
proj="""
2 | Data loading and cleaning with pandas documented in a notebook
2 | Visualisations that answer the project's questions
2 | Vectorised NumPy code instead of slow Python loops
2 | Analysis findings stated clearly with supporting figures
3 | Search or optimisation algorithm implemented correctly for the problem
3 | Experiments comparing algorithms with results shown
3 | Code organised into functions and classes with docstrings
3 | Demonstration and explanation of the program
""",
)

course('AIC351',
clos="""
2 | Apply the mathematical foundations of learning, including linear models, gradient descent and maximum likelihood. [C3 – Apply]
3 | Apply classification algorithms such as logistic regression, decision trees, SVMs and ensembles to labelled data. [C3 – Apply]
3 | Evaluate models using validation, metrics and diagnostics of bias and variance. [C5 – Evaluate]
4 | Design unsupervised learning and end-to-end pipelines for real-world problems. [C6 – Create]
""",
weeks="""
1 | Learning from data and the learning problem
1 | Linear regression and the normal equation
1 | Gradient descent and its variants
1 | Maximum likelihood and probabilistic interpretation
2 | Logistic regression and softmax
2 | Decision trees and information gain
2 | Support vector machines
2 | Ensembles: bagging, random forests and boosting
3 | Model selection, cross-validation and learning curves
3 | Evaluation metrics for regression and classification
3 | Regularisation and feature selection
3 | Bias, variance and diagnosing models
4 | Clustering: k-means and Gaussian mixtures
4 | Dimensionality reduction: PCA
4 | Building pipelines and deploying models
4 | Responsible machine learning
""",
bp=T5,
bank="""
1M Derive the normal equation for linear regression.
1M Perform one step of batch gradient descent for the given data, initial weights and learning rate.
1S Explain the effect of a learning rate that is too large in gradient descent.
1M Show that minimising squared error is equivalent to maximum likelihood under Gaussian noise.
1M Compare batch, stochastic and mini-batch gradient descent.
1S What is a cost function?
1M Fit a line by the normal equation to the points (1, 2), (2, 3), (3, 5).
1M Explain feature scaling and why it speeds up gradient descent.
1M Derive the gradient of the mean squared error with respect to the weights.
1L Implement and compare the normal equation and gradient descent for the given dataset and discuss when each is preferable.
1S What is the hypothesis in linear regression?
1M Explain polynomial regression as linear regression on transformed features.
1M Compute the maximum likelihood estimate of p for a coin that gives 7 heads in 10 tosses.
2M Derive the cross-entropy loss for logistic regression.
2M Compute the softmax probabilities for the scores 2.0, 1.0 and 0.1.
2M Build a decision tree for the given data using the Gini index.
2M Explain the maximum-margin idea in SVMs and identify the support vectors in the given plot.
2M Explain how AdaBoost reweights training examples.
2S What is the role of the kernel in an SVM?
2M Compare bagging and boosting.
2M Train a random forest and explain how out-of-bag error is computed.
2M Explain how one-vs-rest extends a binary classifier to multiple classes.
2L Compare logistic regression, an SVM and a random forest on the given data and recommend one.
2S What is a decision boundary?
2M Explain gradient boosting with decision trees.
2M Explain the hinge loss used by SVMs.
3M Plot and interpret learning curves for an overfitting model.
3M Compute precision, recall, F1 and accuracy from the given confusion matrix.
3M Explain how k-fold cross-validation is used to tune a hyperparameter.
3M Explain the bias-variance decomposition of the expected error.
3M Explain why accuracy is misleading on imbalanced data and suggest better metrics.
3S What does an AUC of 0.5 mean?
3L Diagnose whether the given model suffers from high bias or high variance and propose remedies.
3M Compare L1 and L2 regularisation in terms of the solutions they produce.
3M Compute RMSE and MAE for the given predictions.
3M Explain nested cross-validation.
4M Apply k-means to the given points for two iterations.
4M Explain the EM algorithm for Gaussian mixture models.
4M Apply PCA to the given covariance matrix and find the explained variance ratio.
4L Design an end-to-end pipeline for detecting fraudulent card transactions.
4M Explain how a scikit-learn Pipeline prevents data leakage.
4M Discuss how to monitor a deployed model for data drift.
""",
proj="""
3 | Classification models implemented and tuned for the problem
3 | Model comparison with sound validation and metrics
3 | Error analysis and diagnosis of bias and variance
3 | Feature engineering justified by data exploration
4 | Unsupervised analysis such as clustering or PCA that informs the solution
4 | End-to-end pipeline that reproduces the results
4 | Discussion of deployment and monitoring of the model
4 | Report and presentation
""",
)

course('AIC352',
clos="""
2 | Explain the syntax and semantics of propositional and first-order logic for representing knowledge. [C2 – Understand]
3 | Apply inference methods such as resolution, forward chaining and backward chaining to answer queries. [C3 – Apply]
4 | Design knowledge bases using ontologies, semantic networks, frames and description logics. [C6 – Create]
3 | Analyze reasoning under uncertainty and non-monotonic reasoning for given problems. [C4 – Analyze]
""",
weeks="""
1 | Knowledge representation and knowledge-based agents
1 | Propositional logic: syntax and semantics
1 | First-order logic: syntax and semantics
1 | Representing knowledge in first-order logic
2 | Inference in propositional logic
2 | Unification and lifting
2 | Forward and backward chaining
2 | Resolution in first-order logic
3 | Semantic networks and frames
3 | Ontologies and ontology engineering
3 | Description logics and OWL
3 | Rules and logic programming in Prolog
4 | Default reasoning and non-monotonic logic
4 | Reasoning under uncertainty: probability and Bayesian networks
4 | Certainty factors and Dempster-Shafer theory
4 | Knowledge graphs and modern applications
""",
bp=T1,
bank="""
1S Translate "Every student who studies passes" into first-order logic.
1M Translate the given five English sentences into first-order logic.
1M Explain the difference between syntax and semantics in logic.
1M Determine whether the given propositional sentence is valid, satisfiable or unsatisfiable.
1M Explain models and entailment with an example.
1S What is a well-formed formula?
1M Represent the given family relationships in first-order logic.
1M Explain the difference between universal and existential quantifiers with examples of common mistakes.
1S What is a knowledge-based agent?
1M Write the wumpus-world rule "a square is breezy if and only if an adjacent square has a pit" in logic.
1L Represent the knowledge of a university course-registration domain in first-order logic.
1S Explain the closed-world assumption.
1M Explain why first-order logic is more expressive than propositional logic.
1M Write the given sentences about prerequisites using predicates and functions.
1M Explain the difference between a constant, a variable and a function symbol.
1M Convert the given sentence to prenex normal form.
2M Convert the given sentences to conjunctive normal form.
2M Use resolution to prove the given query from the knowledge base.
2M Find the most general unifier of the given pairs of terms.
2M Apply forward chaining to the given Horn clauses and list the facts derived.
2M Apply backward chaining to answer the given query and draw the proof tree.
2S What is a Horn clause?
2M Skolemise the given sentence.
2M Explain the soundness and completeness of resolution.
2M Use resolution refutation to prove that Curiosity killed the cat from the given facts.
2L Prove the given theorem using resolution in first-order logic, showing every step.
2S What is modus ponens?
2M Compare forward chaining and backward chaining.
2M Explain the occurs check in unification.
2M Trace a DPLL solver on the given CNF formula.
2M Explain how a SAT solver can solve a scheduling problem.
3M Draw a semantic network for the given animal taxonomy.
3M Represent the given restaurant scenario using frames with slots and defaults.
3M Design a small ontology for university courses using classes, properties and individuals.
3M Write OWL axioms for the given class restrictions.
3M Write Prolog facts and rules for the given family tree and answer the queries.
3S What is an ontology?
3L Design an ontology for a hospital domain and show how it supports three queries.
3M Explain the difference between TBox and ABox in description logic.
3M Explain inheritance and exceptions in semantic networks.
3M Explain how Prolog uses backtracking to answer a query.
3M Write a SPARQL query over the given RDF triples.
4M Explain default reasoning with the example "birds fly".
4M Compute the probability of the query from the given Bayesian network.
4M Combine evidence using certainty factors for the given rules.
4M Explain Dempster's rule of combination with an example.
4L Analyse the given medical diagnosis scenario using a Bayesian network and interpret the result.
4M Explain the difference between monotonic and non-monotonic reasoning.
4M Explain how knowledge graphs are used in search engines.
""",
proj="""
3 | Ontology covers the domain's main concepts and relationships
3 | Knowledge base populated with realistic individuals and facts
3 | Queries answered correctly using a reasoner or SPARQL
3 | Rules or constraints expressed correctly
4 | Uncertain knowledge modelled with probabilities or certainty factors
4 | Evaluation of the reasoning results against expected answers
4 | Discussion of limitations of the representation
4 | Demonstration and report
""",
)

course('AIC355',
clos="""
2 | Explain the principles of visual perception, data types and visual encoding used in data visualisation. [C2 – Understand]
5 | Use visualisation libraries and tools to create static and interactive charts from real datasets. [C3 – Apply]
4 | Design interactive dashboards and visual analytics solutions for given analytical questions. [C6 – Create]
7 | Evaluate visualisations for honesty and clarity and communicate findings as data stories. [C5 – Evaluate]
""",
weeks="""
1 | Why visualise: exploration and explanation
1 | Data types and the data-ink ratio
1 | Visual perception and pre-attentive attributes
1 | Visual encoding: marks and channels
2 | Visualising distributions
2 | Visualising relationships and correlations
2 | Visualising time series
2 | Visualising categories, parts of a whole and geography
3 | Colour, layout and annotation
3 | Interactive visualisation with Plotly
3 | Dashboard design principles
3 | Business intelligence tools
3 | Visualising high-dimensional and network data
4 | Misleading visualisations and visualisation ethics
4 | Data storytelling
4 | Presenting visual analyses
""",
bp=T1,
bank="""
1S Explain the difference between exploratory and explanatory visualisation.
1M Classify the given variables as nominal, ordinal, interval or ratio and suggest an encoding for each.
1M Explain the data-ink ratio and redesign the given chart to improve it.
1M Rank position, length, angle, area and colour by how accurately people judge them.
1M Explain pre-attentive attributes with examples.
1S What is chart junk?
1M Explain marks and channels with an example of a scatter plot.
1M Explain the Gestalt principles that matter in chart design.
1S Why are pie charts often discouraged?
1M Explain why a bar chart's axis should usually start at zero.
1L Critique the given infographic using perception principles and suggest a redesign.
1S What is a channel in visual encoding?
1M Explain Anscombe's quartet and its lesson for analysts.
1M Explain the difference between sequential, diverging and categorical colour schemes.
1M Explain small multiples and when they help.
1M Choose encodings for a dataset with region, month, sales and profit.
2M Write code to plot the distribution of the given variable as a histogram and a density plot.
2M Create a scatter plot matrix for the given four variables.
2M Plot a time series with a rolling average and annotate the peak.
2M Create a grouped bar chart comparing sales by region and year.
2M Create a choropleth map of literacy rates by district.
2S Which chart would you use to show the composition of a budget over time?
2M Create a box plot comparing marks across programs.
2M Create a heatmap of the correlation matrix of the given dataset.
2M Plot a stacked area chart of traffic sources over months.
2L Create a set of four charts that together describe the given dataset and explain your choices.
2S What is overplotting and how can it be reduced?
2M Create a violin plot and compare it with a box plot.
2M Visualise the given two variables with very different ranges using a dual-axis chart and discuss its risks.
2M Create a slope chart comparing two years.
2M Use faceting to show the given relationship for each program.
3M Design a dashboard layout for monitoring a call centre's performance.
3M Build an interactive Plotly chart with hover information and a dropdown filter.
3M Explain the visual information-seeking mantra.
3M Design linked views in which selecting a region filters the other charts.
3M Visualise the given social network as a node-link diagram.
3S What is brushing and linking?
3L Design an interactive dashboard to help a hospital manager track patient flow.
3M Use parallel coordinates to explore the given high-dimensional data.
3M Create a treemap of the given hierarchical budget data.
3M Explain how to choose KPIs and visual elements for an executive dashboard.
4M Identify the ways in which the given chart misleads its readers.
4M Write a data story with a headline and three annotated charts on the given topic.
4M Evaluate the given dashboard for clarity and accessibility.
4L Evaluate the ethical issues in visualising sensitive health data and propose safeguards.
4M Explain how to present a visualisation to a non-technical audience.
4M Evaluate whether the given chart's colour scheme is accessible to colour-blind readers.
4M Rewrite the title and annotations of the given chart to state its main finding.
""",
proj="""
3 | Dashboard answers the stated analytical questions
3 | Interactivity: filters, linked views and details on demand work correctly
3 | Appropriate chart types and encodings for each question
3 | Layout follows dashboard design principles
4 | Honest visual design with no misleading scales or encodings
4 | Data story with clear narrative and annotations
4 | Accessibility: colour choices and labelling suit all readers
4 | Presentation of findings to the class
""",
)

course('AIC356',
clos="""
2 | Apply fuzzy set theory, membership functions and fuzzy operations to represent imprecise knowledge. [C3 – Apply]
3 | Analyze fuzzy inference systems such as Mamdani and Sugeno models for control and decision problems. [C4 – Analyze]
3 | Apply evolutionary algorithms such as genetic algorithms and particle swarm optimisation to optimisation problems. [C3 – Apply]
4 | Design hybrid soft computing solutions such as neuro-fuzzy systems for real-world problems. [C6 – Create]
""",
weeks="""
1 | Soft computing versus hard computing
1 | Fuzzy sets and membership functions
1 | Operations on fuzzy sets and fuzzy relations
1 | Linguistic variables and hedges
2 | Fuzzy rules and approximate reasoning
2 | Mamdani fuzzy inference
2 | Sugeno fuzzy inference
2 | Defuzzification methods and fuzzy control
3 | Genetic algorithms: encoding and fitness
3 | Selection, crossover and mutation
3 | Multi-objective optimisation
3 | Particle swarm and ant colony optimisation
4 | Neural networks review
4 | Neuro-fuzzy systems: ANFIS
4 | Hybrid systems and applications
4 | Case study: soft computing in agriculture and energy
""",
bp=T1,
bank="""
1S Explain the difference between a crisp set and a fuzzy set.
1M Define triangular and trapezoidal membership functions for "warm" temperature.
1M Compute the union, intersection and complement of the given fuzzy sets.
1M Compute the alpha-cut of the given fuzzy set at alpha = 0.5.
1M Compute the max-min composition of the two given fuzzy relations.
1S What is a linguistic variable?
1M Apply the hedges "very" and "somewhat" to the fuzzy set "tall".
1M Explain the support, core and height of a fuzzy set.
1S What is the membership degree of an element?
1M Compare Gaussian and triangular membership functions.
1L Design fuzzy sets for "low", "medium" and "high" traffic density and justify their shapes.
1S Explain why soft computing tolerates imprecision.
1M Compute the Cartesian product of two fuzzy sets.
1M Explain fuzzy equivalence relations.
1M Compute the cardinality of the given fuzzy set.
1M Explain the extension principle with an example.
2M Build a Mamdani inference system for a fan speed controller with two inputs.
2M Compute the output of the given Sugeno system for the given inputs.
2M Defuzzify the given aggregated output using the centroid and mean-of-maximum methods.
2M Compare Mamdani and Sugeno inference.
2M Write a fuzzy rule base for washing-machine time based on dirt and load.
2S What is defuzzification?
2M Explain the steps of fuzzy inference: fuzzification, rule evaluation, aggregation and defuzzification.
2M Analyse the effect of adding a rule to the given fuzzy controller.
2M Explain how a fuzzy controller keeps an air conditioner's temperature stable.
2L Analyse the given fuzzy controller for an inverted pendulum and explain how its rules achieve balance.
2S What is rule firing strength?
2M Compute the firing strengths of the given rules using min and product operators.
2M Explain the advantages of fuzzy control over PID control for some systems.
2M Design a fuzzy decision system for loan approval with three inputs.
2M Explain the curse of rule explosion and how it is managed.
3M Encode the given optimisation problem for a genetic algorithm and define its fitness.
3M Perform roulette-wheel selection for the given population.
3M Apply single-point and uniform crossover to the given parents.
3M Explain the role of mutation and the effect of its rate.
3M Explain particle swarm optimisation and its velocity update.
3S What is elitism in a genetic algorithm?
3L Apply a genetic algorithm to the given knapsack instance for two generations.
3M Explain Pareto optimality in multi-objective optimisation.
3M Explain ant colony optimisation for the travelling salesperson problem.
3M Compare tournament and roulette-wheel selection.
3M Explain premature convergence and how to prevent it.
4M Explain the architecture of ANFIS and its five layers.
4M Design a neuro-fuzzy system for predicting electricity demand.
4M Explain how a genetic algorithm can tune a fuzzy controller.
4L Design a hybrid soft computing system for crop-yield prediction and justify its components.
4M Compare neuro-fuzzy systems with pure neural networks.
4M Explain how soft computing can optimise irrigation scheduling.
4M Explain how neural networks can learn fuzzy membership functions.
""",
proj="""
3 | Fuzzy or evolutionary component implemented correctly
3 | Parameters tuned and their effect analysed
3 | Comparison with a conventional approach on the same problem
3 | Results visualised and interpreted
4 | Hybrid design combining at least two soft computing techniques
4 | Evaluation on realistic data or simulation
4 | Discussion of limitations and practical deployment
4 | Demonstration and report
""",
)

course('AIC361',
clos="""
2 | Apply the perceptron, multilayer networks and backpropagation to learn from data. [C3 – Apply]
3 | Analyze optimisation and regularisation techniques for training deep networks. [C4 – Analyze]
4 | Design convolutional neural networks for image recognition tasks. [C6 – Create]
3 | Analyze recurrent networks, attention and transformers for sequence modelling tasks. [C4 – Analyze]
""",
weeks="""
1 | From biological neurons to the perceptron
1 | Multilayer perceptrons and activation functions
1 | Backpropagation and computational graphs
1 | Loss functions and output layers
2 | Optimisation: SGD, momentum and Adam
2 | Initialisation and batch normalisation
2 | Regularisation: dropout, weight decay and early stopping
2 | Hyperparameter tuning
3 | Convolution and pooling layers
3 | CNN architectures: LeNet, VGG and ResNet
3 | Transfer learning and fine-tuning
3 | Visualising and interpreting CNNs
4 | Recurrent neural networks and backpropagation through time
4 | LSTM and GRU
4 | Attention and sequence-to-sequence models
4 | Transformers
""",
bp=T1,
bank="""
1S Explain how a perceptron computes its output.
1M Train a perceptron for one epoch on the AND function with learning rate 0.1.
1M Explain why a single perceptron cannot learn XOR.
1M Compute the forward pass of the given two-layer network for the given input.
1M Compute the backpropagation gradients for the given small network.
1S What is an activation function?
1M Compare sigmoid, tanh and ReLU activations.
1M Explain the universal approximation theorem.
1S What is an epoch?
1M Explain why cross-entropy is used with softmax outputs.
1L Derive the backpropagation equations for a two-layer network with sigmoid hidden units and softmax output.
1S What is a computational graph?
1M Count the parameters of the given MLP.
1M Explain the vanishing gradient problem.
1M Explain the dying ReLU problem.
1M Compute the softmax output for the given logits.
2M Compare SGD, SGD with momentum and Adam.
2M Explain batch normalisation and its effect on training.
2M Explain dropout and why it acts as regularisation.
2M Explain Xavier and He initialisation.
2M Interpret the given training and validation loss curves.
2S What is early stopping?
2M Explain learning-rate schedules.
2M Explain the effect of batch size on training.
2M Compare grid search and random search for hyperparameters.
2L Analyse the given training logs and recommend changes to improve generalisation.
2S What is weight decay?
2M Explain gradient clipping.
2M Explain data augmentation as a regulariser.
2M Explain how to detect exploding gradients during training.
2M Explain label smoothing.
3M Compute the output dimensions of the given convolution and pooling layers.
3M Explain parameter sharing in convolutional layers.
3M Explain the residual connection in ResNet.
3M Design a CNN for classifying 32x32 colour images into ten classes.
3M Explain transfer learning and fine-tuning.
3S What is the receptive field?
3L Design a CNN for detecting plant diseases from leaf images and justify each layer.
3M Explain the 1x1 convolution and its use.
3M Explain how saliency maps help interpret CNNs.
3M Compare VGG and ResNet architectures.
4M Explain backpropagation through time.
4M Explain the gates of an LSTM.
4M Compare LSTM and GRU.
4M Explain the attention mechanism in sequence-to-sequence models.
4L Analyse why transformers replaced RNNs for many sequence tasks.
4M Explain self-attention and positional encoding.
4M Explain teacher forcing in sequence models.
""",
proj="""
3 | CNN designed and trained for the chosen image task
3 | Transfer learning compared with training from scratch
3 | Training curves and tuning decisions documented
3 | Evaluation with a held-out test set and confusion matrix
4 | Sequence model built for a text or time-series task
4 | Comparison of recurrent and attention-based models
4 | Analysis of errors and model behaviour
4 | Report and demonstration
""",
)

course('AIC362',
clos="""
2 | Apply image processing operations such as filtering, enhancement and morphology to digital images. [C3 – Apply]
3 | Analyze feature extraction, matching and geometric transformations for vision tasks. [C4 – Analyze]
4 | Develop deep learning solutions for image classification, object detection and segmentation. [C6 – Create]
""",
weeks="""
1 | Digital images, sampling and quantisation
1 | Intensity transformations and histograms
1 | Spatial filtering: smoothing and sharpening
1 | Frequency-domain filtering
1 | Morphological image processing
2 | Edge and corner detection
2 | Feature descriptors and matching
2 | Geometric transformations and homographies
2 | Image segmentation: thresholding and region growing
2 | Motion and optical flow
3 | CNNs for image classification
3 | Object detection: two-stage and one-stage detectors
3 | Semantic and instance segmentation
3 | Training vision models with limited data
3 | Deploying vision models on edge devices
3 | Vision applications in agriculture and medicine
""",
bp=T1_3,
bank="""
1S Explain sampling and quantisation of a digital image.
1M Apply contrast stretching to the given 3x3 image with the given limits.
1M Equalise the histogram of the given 8-level image.
1M Apply a 3x3 median filter to the given image patch.
1M Apply the Laplacian sharpening filter to the given patch.
1S What is a structuring element?
1M Apply erosion and dilation to the given binary image.
1M Explain opening and closing and give a use of each.
1M Explain the 2D Fourier transform of an image.
1M Explain low-pass and high-pass filtering in the frequency domain.
1L Design an enhancement pipeline for low-contrast medical X-ray images.
1S What is gamma correction?
1M Explain the effect of bit depth on image quality.
1M Apply thresholding with Otsu's method to the given histogram.
1M Explain the boundary extraction algorithm using morphology.
1M Explain the difference between convolution and correlation for images.
2M Compute the gradient magnitude and direction at the given pixel using Sobel.
2M Explain non-maximum suppression in the Canny detector.
2M Explain the Harris corner response and its eigenvalue interpretation.
2M Explain how ORB features are computed.
2M Explain feature matching with the ratio test.
2S What is a descriptor?
2M Apply the given affine transformation to the given points.
2M Explain how a homography maps between two views of a plane.
2M Explain region growing segmentation.
2L Analyse how to stitch two overlapping photographs into a panorama.
2S What is optical flow?
2M Explain the Lucas-Kanade optical flow method.
2M Explain RANSAC with an example of line fitting.
2M Explain the watershed segmentation algorithm.
2M Explain the Hough transform for line detection.
3M Compute the number of parameters in the given convolution layer.
3M Explain the architecture of a two-stage detector such as Faster R-CNN.
3M Explain how YOLO divides an image into a grid.
3M Explain the U-Net architecture for segmentation.
3M Compute the IoU of the given predicted and ground-truth boxes.
3S What is an anchor box?
3L Develop a solution for counting vehicles in traffic camera images.
3M Explain how to train a classifier with only 200 labelled images.
3M Explain model quantisation for edge deployment.
3M Compute precision and recall at the given IoU threshold for the given detections.
3M Explain mean average precision for object detection.
3M Design a vision system to detect weeds in crop fields.
3M Explain the difference between semantic and instance segmentation.
3M Explain how mixed precision training speeds up vision models.
3M Explain how to choose image resolution for a mobile vision app.
""",
proj="""
2 | Classical processing pipeline built and tuned for the task
2 | Feature-based method compared with a learning-based method
2 | Preprocessing choices justified with examples
2 | Results visualised with sample outputs
3 | Deep model trained for classification, detection or segmentation
3 | Evaluation with appropriate metrics on a test set
3 | Failure cases analysed and discussed
3 | Demonstration and report
""",
)

course('AIC363',
clos="""
2 | Apply text processing techniques such as tokenisation, normalisation, regular expressions and n-gram models. [C3 – Apply]
3 | Analyze text classification and sequence labelling methods such as naive Bayes, HMMs and CRFs. [C4 – Analyze]
4 | Develop NLP applications using word embeddings and transformer-based models. [C6 – Create]
8 | Evaluate bias, fairness and resource issues in NLP systems, including for Urdu and other low-resource languages. [C5 – Evaluate]
""",
weeks="""
1 | Introduction to NLP and its applications
1 | Regular expressions and text normalisation
1 | Tokenisation, stemming and lemmatisation
1 | N-gram language models and smoothing
2 | Text classification with naive Bayes and logistic regression
2 | Evaluation of classifiers
2 | Part-of-speech tagging and HMMs
2 | Named entity recognition and CRFs
3 | Vector semantics and word embeddings
3 | Neural networks for NLP
3 | Sequence-to-sequence models and attention
3 | Transformers and pretrained language models
3 | Fine-tuning for downstream tasks
4 | Question answering and information extraction
4 | NLP for Urdu and low-resource languages
4 | Bias, fairness and ethics in NLP
""",
bp=T1,
bank="""
1S Write a regular expression that matches Pakistani mobile numbers such as 0300-1234567.
1M Tokenise the given sentence and explain the problems with punctuation and contractions.
1M Compare stemming and lemmatisation with examples.
1M Compute bigram probabilities from the given small corpus.
1M Compute the probability of the given sentence with a bigram model.
1S What is perplexity?
1M Apply add-one smoothing to the given bigram counts.
1M Explain the Markov assumption in n-gram models.
1S What is a stop word?
1M Explain byte-pair encoding tokenisation.
1L Build a bigram language model from the given corpus and use it to generate a sentence.
1S What is text normalisation?
1M Explain why n-gram models struggle with long-range dependencies.
1M Write a regular expression to extract dates in the form dd/mm/yyyy.
1M Explain the challenges of tokenising Urdu text.
1M Explain interpolation and backoff in language models.
2M Train a naive Bayes classifier on the given labelled sentences and classify a new sentence.
2M Compute precision, recall and F1 for the given sentiment classifier.
2M Explain the Viterbi algorithm for POS tagging.
2M Compute the most likely tag sequence for the given HMM and sentence.
2M Explain BIO tagging for named entity recognition.
2S What is a part-of-speech tag?
2M Compare generative and discriminative classifiers for text.
2M Explain why CRFs outperform HMMs for NER.
2M Explain macro and micro averaging of F1.
2L Analyse the errors of the given NER system and propose improvements.
2S What is a feature in text classification?
2M Explain TF-IDF weighting.
2M Explain the forward algorithm for HMMs.
2M Design features for detecting spam in Urdu SMS messages.
2M Explain cross-validation for text classifiers with small datasets.
3M Explain the skip-gram model of word2vec.
3M Compute the cosine similarity of the given word vectors.
3M Explain the attention mechanism in neural machine translation.
3M Explain the architecture of BERT and its pretraining objectives.
3M Explain how to fine-tune a pretrained model for sentiment analysis.
3S What is a contextual embedding?
3L Develop a question-answering system for university FAQs using a pretrained transformer.
3M Explain how analogies are solved with word embeddings.
3M Explain beam search decoding.
3M Explain the difference between encoder-only and decoder-only transformers.
3M Explain how retrieval can improve a question-answering system.
4M Evaluate gender bias in the given word embeddings.
4M Explain the challenges of building NLP tools for Urdu.
4M Evaluate the risks of deploying a toxic-comment classifier.
4L Evaluate the fairness and privacy concerns of using a language model to screen job applications.
4M Explain how data scarcity affects low-resource languages and possible solutions.
4M Evaluate the environmental cost of training large language models.
4M Discuss how annotation guidelines can introduce bias into NLP datasets.
""",
proj="""
3 | Text preprocessing pipeline suited to the language and task
3 | Baseline classical model trained and evaluated
3 | Neural or transformer model fine-tuned and compared with the baseline
3 | Error analysis with examples of failures
4 | Bias or fairness analysis of the system's outputs
4 | Consideration of Urdu or code-mixed text where relevant
4 | Discussion of limitations and responsible deployment
4 | Demonstration and report
""",
)
