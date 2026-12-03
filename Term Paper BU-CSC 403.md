# **BABCOCK UNIVERSITY, ILISHAN-REMO** 

# **SCHOOL OF COMPUTING** 

# **DEPARTMENT OF COMPUTER SCIENCE** 

**Course title:** Compiler construction 

**DATE** : 13<sup>th</sup> November, 2026 

**Course code BU-** CSC 403 

**Term paper title:** “Design and Implementation of a Mini Domain-Specific       Compiler for Machine Learning Using Python Code Generation” 

**Project type** : group practical term paper 

**Recommended length** : 20 pages (with references) 

**Programming language** : Python 3 

**Development environment:** Google Colab or Visual Studio Code 

**Expected outcome:** a functional mini compiler developed by the students 

**Submission date:** Mid-semester date 

**Lecturer Name:** Dr. Adekola F.F. 

# **1. Instructions to students** 

You are required to undertake a term paper project titled **"Design and Implementation of a Mini Domain-Specific Compiler for Machine Learning Using Python Code Generation."** 

The purpose of this assignment is to provide you with practical experience in compiler construction. You are expected to design and implement a simple domain-specific programming language that accepts machine-learning instructions and translates them into executable Python code. 

You must demonstrate your understanding of the major stages of compiler construction, including: 

1. Source code/source program 

2. Lexical analysis. 

3. Syntax analysis. 

4. Semantic analysis. 

5. Intermediate code generation. 

6. Code optimization. 

7. Target code generation. 

8. Program execution and error handling. 

**Note** :  Implement the compiler components as a team. Simply importing an existing compiler or parser and claiming it as your implementation will not satisfy the practical requirements. 

# 2. **Table of contents and page allocation** 

Your term paper must contain approximately 20 pages, following the structure below. 

|**Section**|**Content**|**Suggested pages**|
|---|---|---|
|Preliminary pages|Title page, abstract, contents|2|
|Chapter One|Introduction|3|
|Chapter Two|Literature Review|3|
|Chapter Three|System Analysis and Design|4|
|Chapter Four|Implementation and Testing|6|
|Chapter Five|Conclusion and Recommendations|2|
|Total||20|



The references are included in the 20 pages. 

**Note:** Review 3 Text books that are related to the term paper 

# **Preliminary pages** 

# **Title page** 

Include: 

- i. Name of university. 

- ii. School and department. 

- iii. Course title: 

- iv. Course code: 

- v. Term paper title. 

- vi. Group members names & matric No. 

- vii. Lecturer name. 

- viii. Date of submission. 

# **Abstract (approximately 150–200 words)** 

Summarise the project by addressing: 

- i. The problem you are solving. 

- ii. The purpose of the project. 

- iii. The programming language used. 

- iv. The compiler stages implemented. 

- v. The Python code generation approach. 

- vi. The outcome of the implementation. 

# **Table of contents** 

List all chapters, headings, subheadings, references and appendices with their corresponding page numbers. 

# **CHAPTER ONE: INTRODUCTION (3 pages)** 

# **1.1 Background to the Study** 

Explain the concept of programming languages and compilers. Discuss how compilers translate source programs into another form that computers can execute. 

Introduce modern compiler technology and explain how Python can serve as a target language for a domain-specific compiler. 

# **1.2 Statement of the Problem** 

Discuss the challenges of writing machine-learning programs, particularly when users must repeatedly write several Python instructions for loading datasets, selecting features, training models and evaluating results. 

Explain how a simple domain-specific language could simplify these operations. 

# **1.3 Aim and Objectives** 

Aim: to design and implement a mini domain-specific compiler that translates simple machinelearning instructions into executable Python code. 

Objectives: 

- i. to design a simple domain-specific language for expressing machine-learning instructions. 

- ii. to develop a lexical analyser for identifying language tokens. 

- iii. to implement a syntax analyser for validating program structures. 

- iv. to develop a semantic analyser for checking variable declarations and instructions. 

- v. to construct an intermediate representation of the source program. 

- vi. to implement basic code optimization techniques. 

- vii. to generate executable Python code from the intermediate representation. 

- viii. to test the compiler using sample machine-learning programs. 

# **1.4 Significance of the Study** 

Explain the educational value of the project and its relevance to compiler construction, programming language development and machine-learning automation. 

# **1.5 Scope of the Study** 

Limit the compiler to: 

- i. CSV dataset loading. 

- ii. Feature selection. 

- iii. Target variable declaration. 

- iv. Decision Tree and Logistic Regression. 

- v. Model training. 

- vi. Prediction. 

- vii. Accuracy evaluation. 

- viii. Python source-code generation. 

# **1.6 Definition of Key Terms** 

Define: 

- i. Compiler. 

- ii. Domain-Specific Language (DSL). 

- iii. Lexical Analysis. 

- iv. Syntax Analysis. 

- v. Semantic Analysis. 

- vi. Abstract Syntax Tree. 

- vii. Intermediate Representation. 

- viii. Code Optimization. 

- ix. Code Generation. 

# **CHAPTER TWO: LITERATURE REVIEW (3 pages)** 

# **2.1 Introduction to Compiler Construction** 

Discuss the purpose and importance of compiler construction. 

# **2.2 Overview of Compiler Architecture** 

Explain the different phases of a compiler and how they work together. 

# **2.3 Traditional and Modern Compilers** 

Discuss the differences between traditional compilers and modern compilation approaches, including source-to-source compilation. 

# **2.4 Domain-Specific Programming Languages** 

Explain the concept of DSLs and provide examples of their applications. 

# **2.5 Python as a Target Language** 

Discuss Python's role in software development and machine learning. 

# **2.6 Review of Related Systems and Technologies** 

Discuss relevant tools and technologies, such as: 

- i. Python compiler architecture. 

- ii. Scikit-learn. 

- iii. Pandas. 

- iv. NumPy. 

- v. Existing parsing tools. 

# **2.7 Identified Research Gap** 

The gap the project is filling/ bridging 

# **CHAPTER THREE: SYSTEM ANALYSIS AND DESIGN (4 pages)** 

This chapter must explain how your proposed compiler will work before you begin implementation. 

# **3.1 Analysis of the Existing Approach** 

Explain how machine-learning programs are conventionally written directly in Python and identify the repetitive instructions involved. 

# **3.2 Proposed System** 

Describe the proposed MiniML compiler and how it translates instructions from the student's own programming language into Python. 

# **3.3 System Architecture** 

Draw a structural diagram showing: 

- i. Source program. 

- ii. Lexical analyser. 

- iii. Syntax analyser. 

- iv. Semantic analyser. 

- v. Symbol table. 

- vi. Intermediate code generator. 

- vii. Code optimizer. 

- viii. Python code generator. 

- ix. Generated Python program. 

- x. Execution and output. 

# **3.4 Design of the MiniML Programming Language** 

Define your own simple language. 

For example: 

START 

DATA "students.csv" 

FEATURES attendance, reading_hours 

TARGET performance 

MODEL DECISION_TREE 

TRAIN 

PREDICT 

EVALUATE 

END 

Explain the meaning of each command. 

# **3.5 Language Grammar Specification** 

Provide grammar rules using a simple notation such as EBNF. 

For example: 

<program> ::= START <statements> END <statements> ::= <data_statement> <feature_statement> <target_statement> <model_statement> <train_statement> <predict_statement> <evaluate_statement> 

<data_statement> ::= DATA STRING 

<feature_statement> ::= FEATURES <identifier_list> 

<target_statement> ::= TARGET IDENTIFIER 

<model_statement> ::= MODEL MODEL_NAME 

<train_statement> ::= TRAIN 

<predict_statement> ::= PREDICT 

<evaluate_statement> ::= EVALUATE 

You should extend and refine these rules to support the chosen features. 

# **3.6 Design of the Symbol Table** 

Explain how the compiler stores information about declared identifiers, features, target variables and model types. 

# **3.7 Design of the Intermediate Representation** 

Show how MiniML instructions will be transformed into structured intermediate instructions before Python code generation. 

# **3.8 System Flowchart** 

Draw a flowchart showing the complete compilation process, including error checking. 

# **CHAPTER FOUR: SYSTEM IMPLEMENTATION AND TESTING (6 pages)** 

Provide evidence that you constructed and tested a working compiler. 

# **4.1 Development Environment** 

State the tools and technologies used. 

|**Component**|**Technology**|
|---|---|
|Implementation language|Python 3|
|IDE|Google Colab / VS Code|
|Lexical analyser|Python regular expressions|
|Syntax analyser|Recursive-descent parser|
|Intermediate representation|Python data structures|
|ML library|Scikit-learn|
|Data processing|Pandas|
|Numerical processing|NumPy|



# **4.2 Implementation of the Lexical Analyser** 

Explain how the compiler identifies: 

- i. Keywords. 

- ii. Identifiers. 

- iii. Strings. 

- iv. Operators. 

- v. Separators. 

- vi. Numeric values. 

Provide a sample source code and screenshot of the token output. 

# **4.3 Implementation of the Syntax Analyser** 

Explain how the parser checks whether the MiniML program follows the defined grammar. 

Show the resulting Abstract Syntax Tree (AST). 

# **4.4 Implementation of Semantic Analysis** 

Demonstrate how the compiler checks: 

- i. Whether the dataset has been declared. 

- ii. Whether the target variable is specified. 

- iii. Whether selected features are valid. 

- iv. Whether the model name is supported. 

- v. Whether commands appear in a valid sequence. 

# **4.5 Symbol Table Implementation** 

Show how declared variables and their attributes are stored and accessed. 

# **4.6 Intermediate Code Generation** 

Demonstrate how the AST is translated into intermediate instructions. 

# **4.7 Code Optimization** 

Implement at least one simple optimization technique, such as constant folding or elimination of redundant instructions. Explain why the selected technique is appropriate. 

# **4.8 Python Code Generation** 

Demonstrate how the intermediate representation is converted into executable Python code. 

Include a sample generated .py file. 

# **4.9 System Execution** 

Execute the generated Python program and demonstrate: 

- i. Dataset loading. 

- ii. Feature selection. 

- iii. Model training. 

- iv. Prediction. 

- v. Accuracy evaluation. 

# **4.10 System Testing and Results** 

Provide test cases showing successful and unsuccessful compilation. 

For example: 

|**Test**|**Input condition**|**Expected result**|
|---|---|---|
|1|Valid MiniMLprogram|Successful compilation|
|2|MissingSTART keyword|Syntax error|
|3|Undeclared target variable|Semantic error|
|4|Unsupported model|Semantic error|
|5|Valid dataset and features|Successful execution|
|6|MissingCSV file|Runtime error|



Include screenshots and explain the observed results. 

# **CHAPTER FIVE: CONCLUSION AND RECOMMENDATIONS (2 pages)** 

# **5.1 Summary** 

Summarise the design, development and implementation of the MiniML compiler. 

# **5.2 Conclusion** 

Explain how the project achieved its aim and demonstrate the importance of the different stages of compiler construction. 

# **5.3 Recommendations** 

Suggest possible improvements, such as: 

- i. Supporting additional machine-learning algorithms. 

- ii. Introducing conditional statements and loops. 

- iii. Supporting more complex mathematical expressions. 

- iv. Adding a graphical programming interface. 

- v. Generating other target languages. 

- vi. Introducing more advanced compiler optimization techniques. 

# **References** 

Use APA 7th edition referencing style consistently. 

