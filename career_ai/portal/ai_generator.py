import random

# For HR questions we can import from views if we want or just keep the technical bank here.
# Let's define the technical question bank

TECHNICAL_QUESTION_BANK = {
    'Python': [
        {
            'prompt': 'What is a decorator in Python?',
            'options': [
                {'key': 'A', 'text': 'A design pattern that allows behavior to be added to an individual object.'},
                {'key': 'B', 'text': 'A built-in module for formatting text.'},
                {'key': 'C', 'text': 'A function that takes another function and extends its behavior without explicitly modifying it.'},
                {'key': 'D', 'text': 'A syntax error handling mechanism.'},
            ],
            'answer': 'C'
        },
        {
            'prompt': 'How is memory managed in Python?',
            'options': [
                {'key': 'A', 'text': 'Manual allocation by the programmer.'},
                {'key': 'B', 'text': 'Python private heap space and garbage collection.'},
                {'key': 'C', 'text': 'Only stack memory is used.'},
                {'key': 'D', 'text': 'By the operating system directly.'},
            ],
            'answer': 'B'
        },
        {
            'prompt': 'What is the difference between list and tuple?',
            'options': [
                {'key': 'A', 'text': 'Lists are immutable, tuples are mutable.'},
                {'key': 'B', 'text': 'Lists are mutable, tuples are immutable.'},
                {'key': 'C', 'text': 'Lists can contain different data types, tuples cannot.'},
                {'key': 'D', 'text': 'There is no difference.'},
            ],
            'answer': 'B'
        },
        {
            'prompt': 'What does the "yield" keyword do?',
            'options': [
                {'key': 'A', 'text': 'Halts the program execution.'},
                {'key': 'B', 'text': 'Returns a value and terminates the function.'},
                {'key': 'C', 'text': 'Turns a function into a generator, pausing execution and saving state.'},
                {'key': 'D', 'text': 'Yields execution to another thread.'},
            ],
            'answer': 'C'
        },
        {
            'prompt': 'What is the Global Interpreter Lock (GIL)?',
            'options': [
                {'key': 'A', 'text': 'A security feature.'},
                {'key': 'B', 'text': 'A mutex that protects access to Python objects, preventing multiple threads from executing Python bytecodes at once.'},
                {'key': 'C', 'text': 'A database locking mechanism.'},
                {'key': 'D', 'text': 'A tool for encrypting Python code.'},
            ],
            'answer': 'B'
        },
        {
            'prompt': 'What is the purpose of __init__?',
            'options': [
                {'key': 'A', 'text': 'To import a module.'},
                {'key': 'B', 'text': 'To initialize a newly created object (constructor).'},
                {'key': 'C', 'text': 'To delete an object.'},
                {'key': 'D', 'text': 'To define a class.'},
            ],
            'answer': 'B'
        },
        {
            'prompt': 'Which of the following is true about Python dictionaries?',
            'options': [
                {'key': 'A', 'text': 'Keys must be immutable types.'},
                {'key': 'B', 'text': 'They are ordered sequentially by index.'},
                {'key': 'C', 'text': 'Values must be unique.'},
                {'key': 'D', 'text': 'They cannot contain lists.'},
            ],
            'answer': 'A'
        },
        {
            'prompt': 'How do you perform string formatting in Python 3.6+?',
            'options': [
                {'key': 'A', 'text': 'Using f-strings (e.g., f"Hello {name}").'},
                {'key': 'B', 'text': 'Only using the % operator.'},
                {'key': 'C', 'text': 'Using string.format_map().'},
                {'key': 'D', 'text': 'String formatting is not supported.'},
            ],
            'answer': 'A'
        },
        {
            'prompt': 'What is a lambda function?',
            'options': [
                {'key': 'A', 'text': 'A function that runs in AWS.'},
                {'key': 'B', 'text': 'A small anonymous function defined with the lambda keyword.'},
                {'key': 'C', 'text': 'A built-in sorting algorithm.'},
                {'key': 'D', 'text': 'A function with no arguments.'},
            ],
            'answer': 'B'
        },
        {
            'prompt': 'What is pep8?',
            'options': [
                {'key': 'A', 'text': 'A python framework.'},
                {'key': 'B', 'text': 'A style guide for Python code.'},
                {'key': 'C', 'text': 'A packaging tool.'},
                {'key': 'D', 'text': 'A built-in debugger.'},
            ],
            'answer': 'B'
        }
    ],
    'Java': [
        {
            'prompt': 'What is the JVM?',
            'options': [
                {'key': 'A', 'text': 'Java Virtual Machine, an engine that provides a runtime environment to drive Java code or applications.'},
                {'key': 'B', 'text': 'Java Variable Method.'},
                {'key': 'C', 'text': 'A type of Java compiler.'},
                {'key': 'D', 'text': 'Java Visual Model.'},
            ],
            'answer': 'A'
        },
        {
            'prompt': 'What is the difference between JDK and JRE?',
            'options': [
                {'key': 'A', 'text': 'JRE is for development, JDK is for execution.'},
                {'key': 'B', 'text': 'JDK contains JRE and development tools; JRE is only for running Java programs.'},
                {'key': 'C', 'text': 'They are the exact same thing.'},
                {'key': 'D', 'text': 'JDK is an older version of JRE.'},
            ],
            'answer': 'B'
        },
        {
            'prompt': 'Is Java 100% Object-Oriented?',
            'options': [
                {'key': 'A', 'text': 'Yes, everything is an object.'},
                {'key': 'B', 'text': 'No, because it uses eight primitive data types (boolean, byte, char, int, float, double, long, short) which are not objects.'},
                {'key': 'C', 'text': 'Yes, primitive types inherit from Object.'},
                {'key': 'D', 'text': 'No, because it supports functional programming.'},
            ],
            'answer': 'B'
        },
        {
            'prompt': 'What are the main principles of OOP?',
            'options': [
                {'key': 'A', 'text': 'Compilation, Execution, Debugging, Testing.'},
                {'key': 'B', 'text': 'Encapsulation, Inheritance, Polymorphism, Abstraction.'},
                {'key': 'C', 'text': 'Variables, Methods, Classes, Interfaces.'},
                {'key': 'D', 'text': 'Public, Private, Protected, Default.'},
            ],
            'answer': 'B'
        },
        {
            'prompt': 'What is a constructor in Java?',
            'options': [
                {'key': 'A', 'text': 'A method that destroys an object.'},
                {'key': 'B', 'text': 'A special method used to initialize objects.'},
                {'key': 'C', 'text': 'A tool used to build Java applications.'},
                {'key': 'D', 'text': 'A keyword used to define classes.'},
            ],
            'answer': 'B'
        },
        {
            'prompt': 'What does the "static" keyword mean?',
            'options': [
                {'key': 'A', 'text': 'The variable or method belongs to the class, rather than instances of the class.'},
                {'key': 'B', 'text': 'The variable cannot be changed.'},
                {'key': 'C', 'text': 'The method executes faster.'},
                {'key': 'D', 'text': 'The object is stored in static memory.'},
            ],
            'answer': 'A'
        },
        {
            'prompt': 'What is the difference between final, finally, and finalize?',
            'options': [
                {'key': 'A', 'text': 'They are synonymous.'},
                {'key': 'B', 'text': 'final is a keyword, finally is a block in exception handling, finalize is a method called by garbage collector.'},
                {'key': 'C', 'text': 'final is for classes, finally is for methods, finalize is for variables.'},
                {'key': 'D', 'text': 'finally is an access modifier.'},
            ],
            'answer': 'B'
        },
        {
            'prompt': 'What is method overloading?',
            'options': [
                {'key': 'A', 'text': 'Replacing a parent class method in a child class.'},
                {'key': 'B', 'text': 'Having multiple methods with the same name but different parameters within the same class.'},
                {'key': 'C', 'text': 'Calling a method too many times.'},
                {'key': 'D', 'text': 'Writing a method with more than 10 arguments.'},
            ],
            'answer': 'B'
        },
        {
            'prompt': 'What is the purpose of garbage collection in Java?',
            'options': [
                {'key': 'A', 'text': 'To format the code automatically.'},
                {'key': 'B', 'text': 'To identify and discard objects that are no longer needed by a program to free resources.'},
                {'key': 'C', 'text': 'To delete old source files.'},
                {'key': 'D', 'text': 'To prevent syntax errors.'},
            ],
            'answer': 'B'
        },
        {
            'prompt': 'Which of these cannot be used for a variable name in Java?',
            'options': [
                {'key': 'A', 'text': 'identifier'},
                {'key': 'B', 'text': 'keyword'},
                {'key': 'C', 'text': 'identifier with numbers'},
                {'key': 'D', 'text': 'identifier with underscores'},
            ],
            'answer': 'B'
        }
    ],
    'JavaScript': [
        {
            'prompt': 'What is a closure in JavaScript?',
            'options': [
                {'key': 'A', 'text': 'A function bundled with its lexical environment.'},
                {'key': 'B', 'text': 'The end of a code block.'},
                {'key': 'C', 'text': 'A method to close a browser window.'},
                {'key': 'D', 'text': 'A syntax error.'},
            ],
            'answer': 'A'
        },
        {
            'prompt': 'What does "hoisting" refer to?',
            'options': [
                {'key': 'A', 'text': 'Moving HTML elements up in the DOM.'},
                {'key': 'B', 'text': 'JavaScript default behavior of moving declarations to the top of the current scope.'},
                {'key': 'C', 'text': 'Uploading a file to the server.'},
                {'key': 'D', 'text': 'Increasing variable scope.'},
            ],
            'answer': 'B'
        },
        {
            'prompt': 'Difference between == and ===?',
            'options': [
                {'key': 'A', 'text': '== checks value and type, === checks only value.'},
                {'key': 'B', 'text': '== checks only value (with type coercion), === checks value and type (strict equality).'},
                {'key': 'C', 'text': 'Both are identical.'},
                {'key': 'D', 'text': '=== is an assignment operator.'},
            ],
            'answer': 'B'
        },
        {
            'prompt': 'What is an IIFE?',
            'options': [
                {'key': 'A', 'text': 'Internal Interface For Execution.'},
                {'key': 'B', 'text': 'Immediately Invoked Function Expression.'},
                {'key': 'C', 'text': 'Iterative Instance of Function Elements.'},
                {'key': 'D', 'text': 'Inline Internet Format Execution.'},
            ],
            'answer': 'B'
        },
        {
            'prompt': 'What is the DOM?',
            'options': [
                {'key': 'A', 'text': 'Document Object Model, an API for HTML and XML documents.'},
                {'key': 'B', 'text': 'Data Object Method.'},
                {'key': 'C', 'text': 'Dynamic Ordered Module.'},
                {'key': 'D', 'text': 'Database Object Manager.'},
            ],
            'answer': 'A'
        }
    ],
    'SQL Database': [
        {
            'prompt': 'What is a Primary Key?',
            'options': [
                {'key': 'A', 'text': 'A constraint that uniquely identifies each record in a table.'},
                {'key': 'B', 'text': 'The most frequently used column in a table.'},
                {'key': 'C', 'text': 'A key used for encryption.'},
                {'key': 'D', 'text': 'A foreign key from another table.'},
            ],
            'answer': 'A'
        },
        {
            'prompt': 'What is normalization?',
            'options': [
                {'key': 'A', 'text': 'Converting all text to lowercase.'},
                {'key': 'B', 'text': 'The process of organizing data in a database to reduce redundancy and improve data integrity.'},
                {'key': 'C', 'text': 'Deleting old records.'},
                {'key': 'D', 'text': 'Adding more indexes to a table.'},
            ],
            'answer': 'B'
        },
        {
            'prompt': 'What does SQL stand for?',
            'options': [
                {'key': 'A', 'text': 'Structured Question Language'},
                {'key': 'B', 'text': 'System Query Language'},
                {'key': 'C', 'text': 'Structured Query Language'},
                {'key': 'D', 'text': 'Standard Query Logic'},
            ],
            'answer': 'C'
        },
        {
            'prompt': 'Which join returns all rows from the left table, and matching records from the right?',
            'options': [
                {'key': 'A', 'text': 'INNER JOIN'},
                {'key': 'B', 'text': 'RIGHT JOIN'},
                {'key': 'C', 'text': 'LEFT JOIN'},
                {'key': 'D', 'text': 'FULL OUTER JOIN'},
            ],
            'answer': 'C'
        },
        {
            'prompt': 'What is an index in SQL?',
            'options': [
                {'key': 'A', 'text': 'A performance optimization feature that allows data to be retrieved faster.'},
                {'key': 'B', 'text': 'The first row in a table.'},
                {'key': 'C', 'text': 'A list of tables in the database.'},
                {'key': 'D', 'text': 'A primary key.'},
            ],
            'answer': 'A'
        }
    ],
    'Machine Learning': [
        {
            'prompt': 'What is Supervised Learning?',
            'options': [
                {'key': 'A', 'text': 'Learning from unlabelled data.'},
                {'key': 'B', 'text': 'Learning where the model is trained on a labeled dataset.'},
                {'key': 'C', 'text': 'Learning through trial and error without data.'},
                {'key': 'D', 'text': 'Learning where the algorithm supervises itself.'},
            ],
            'answer': 'B'
        },
        {
            'prompt': 'What is overfitting?',
            'options': [
                {'key': 'A', 'text': 'When a model learns the training data too well, capturing noise and performing poorly on new data.'},
                {'key': 'B', 'text': 'When a model is too simple and cannot capture the underlying trend.'},
                {'key': 'C', 'text': 'When the dataset is too large.'},
                {'key': 'D', 'text': 'When the training process takes too long.'},
            ],
            'answer': 'A'
        },
        {
            'prompt': 'Which algorithm is used for classification problems?',
            'options': [
                {'key': 'A', 'text': 'Linear Regression'},
                {'key': 'B', 'text': 'K-Means Clustering'},
                {'key': 'C', 'text': 'Logistic Regression'},
                {'key': 'D', 'text': 'Principal Component Analysis'},
            ],
            'answer': 'C'
        },
        {
            'prompt': 'What is a confusion matrix?',
            'options': [
                {'key': 'A', 'text': 'A matrix that causes errors in code.'},
                {'key': 'B', 'text': 'A table used to describe the performance of a classification model.'},
                {'key': 'C', 'text': 'A type of neural network layer.'},
                {'key': 'D', 'text': 'A dataset with missing values.'},
            ],
            'answer': 'B'
        },
        {
            'prompt': 'What is the purpose of a loss function?',
            'options': [
                {'key': 'A', 'text': 'To calculate the memory usage of the model.'},
                {'key': 'B', 'text': 'To measure how well the algorithm models the given data.'},
                {'key': 'C', 'text': 'To reduce the dataset size.'},
                {'key': 'D', 'text': 'To increase the speed of training.'},
            ],
            'answer': 'B'
        }
    ],
    'Web Design': [
        {
            'prompt': 'What does CSS stand for?',
            'options': [
                {'key': 'A', 'text': 'Computer Style Sheets'},
                {'key': 'B', 'text': 'Cascading Style Sheets'},
                {'key': 'C', 'text': 'Creative Style System'},
                {'key': 'D', 'text': 'Colorful Style Sheets'},
            ],
            'answer': 'B'
        },
        {
            'prompt': 'What is responsive web design?',
            'options': [
                {'key': 'A', 'text': 'A design that loads very fast.'},
                {'key': 'B', 'text': 'A design that adapts smoothly to different screen sizes and devices.'},
                {'key': 'C', 'text': 'A design that responds to voice commands.'},
                {'key': 'D', 'text': 'A server-side rendering technique.'},
            ],
            'answer': 'B'
        },
        {
            'prompt': 'Which CSS property controls text size?',
            'options': [
                {'key': 'A', 'text': 'font-style'},
                {'key': 'B', 'text': 'text-size'},
                {'key': 'C', 'text': 'font-size'},
                {'key': 'D', 'text': 'text-style'},
            ],
            'answer': 'C'
        },
        {
            'prompt': 'What is the Box Model in CSS?',
            'options': [
                {'key': 'A', 'text': 'A design layout using 3D boxes.'},
                {'key': 'B', 'text': 'A box that wraps around every HTML element, consisting of margins, borders, padding, and the actual content.'},
                {'key': 'C', 'text': 'A JavaScript framework for UI.'},
                {'key': 'D', 'text': 'A specific HTML element <box>.'},
            ],
            'answer': 'B'
        },
        {
            'prompt': 'What is accessibility (a11y) in web design?',
            'options': [
                {'key': 'A', 'text': 'Ensuring websites are usable by people with disabilities.'},
                {'key': 'B', 'text': 'Making sure the site is accessible from anywhere in the world.'},
                {'key': 'C', 'text': 'Allowing search engines to crawl the site easily.'},
                {'key': 'D', 'text': 'Ensuring the code is open source.'},
            ],
            'answer': 'A'
        }
    ]
}

# Add default fallback bank for general technical concepts
DEFAULT_TECH_QUESTIONS = [
    {
        'prompt': 'What is an API?',
        'options': [
            {'key': 'A', 'text': 'Application Programming Interface.'},
            {'key': 'B', 'text': 'Advanced Protocol Integration.'},
            {'key': 'C', 'text': 'Application Process Instruction.'},
            {'key': 'D', 'text': 'Automated Programming Interface.'},
        ],
        'answer': 'A'
    },
    {
        'prompt': 'What does REST stand for?',
        'options': [
            {'key': 'A', 'text': 'Remote Execution System Technology.'},
            {'key': 'B', 'text': 'Representational State Transfer.'},
            {'key': 'C', 'text': 'Reliable External System Transfer.'},
            {'key': 'D', 'text': 'Resource Execution Standard Type.'},
        ],
        'answer': 'B'
    },
    {
        'prompt': 'Which of these is a version control system?',
        'options': [
            {'key': 'A', 'text': 'Docker'},
            {'key': 'B', 'text': 'Jenkins'},
            {'key': 'C', 'text': 'Git'},
            {'key': 'D', 'text': 'Kubernetes'},
        ],
        'answer': 'C'
    },
    {
        'prompt': 'What is CI/CD?',
        'options': [
            {'key': 'A', 'text': 'Continuous Integration / Continuous Deployment.'},
            {'key': 'B', 'text': 'Code Implementation / Code Delivery.'},
            {'key': 'C', 'text': 'Constant Improvement / Constant Development.'},
            {'key': 'D', 'text': 'Compiled Information / Computed Data.'},
        ],
        'answer': 'A'
    },
    {
        'prompt': 'What is the purpose of unit testing?',
        'options': [
            {'key': 'A', 'text': 'To test the entire system end-to-end.'},
            {'key': 'B', 'text': 'To test individual components or functions of a software.'},
            {'key': 'C', 'text': 'To test the user interface design.'},
            {'key': 'D', 'text': 'To test network latency.'},
        ],
        'answer': 'B'
    }
]

def generate_technical_questions(skills, count=20):
    """
    Mock AI generator that compiles questions based on selected skills.
    In a real scenario, this would call the Gemini API with a prompt containing the skills.
    """
    pool = []
    
    # Collect questions for selected skills
    for skill in skills:
        if skill in TECHNICAL_QUESTION_BANK:
            pool.extend(TECHNICAL_QUESTION_BANK[skill])
            
    # If no skills matched or not enough questions, add default technical questions
    if len(pool) < count:
        pool.extend(DEFAULT_TECH_QUESTIONS)
        
    # If still not enough, duplicate/pad to reach count (just for mock purposes)
    while len(pool) < count and len(pool) > 0:
        pool.append(random.choice(pool).copy())
        
    # Shuffle and select
    random.shuffle(pool)
    selected = pool[:count]
    
    # Format for UI
    generated = []
    for index, question in enumerate(selected, start=1):
        generated.append({
            'id': index,
            'prompt': question['prompt'],
            'type': 'mcq',
            'options': question['options'],
            'answer': question['answer'],
        })
        
    return generated
