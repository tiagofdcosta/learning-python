# Python Learning

This folder contains a progressive collection of Python learning exercises and practical examples. The material starts with variables and basic syntax, then moves through control flow, loops, regular expressions, APIs, web scraping, functions, object-oriented programming, and AI/RAG applications.

## Requirements

- Python 3
- Some projects require additional packages
- API-based projects require their corresponding credentials

Install commonly used packages with:

```bash
python3 -m pip install requests beautifulsoup4 playwright prettytable python-dotenv
python3 -m pip install langchain langchain-community langchain-openai langchain-qdrant langchain-text-splitters
python3 -m pip install pypdf gradio qdrant-client
python3 -m playwright install
```

Run an individual script from the repository root:

```bash
python3 "01_basics/01_print.py"
```

Run scripts that use virtual environments from their project directory after activating the environment.

## 01 - Basics

| File | Topic |
| --- | --- |
| [`01_print.py`](./01_basics/01_print.py) | Printing text and using basic output. |
| [`02_types.py`](./01_basics/02_types.py) | Python primitive types and type checking. |
| [`03_cast.py`](./01_basics/03_cast.py) | Converting values between types. |
| [`04_variables.py`](./01_basics/04_variables.py) | Creating and updating variables. |
| [`05_input.py`](./01_basics/05_input.py) | Reading and processing terminal input. |
| [`exercises_01.py`](./01_basics/exercises_01.py) | Exercises combining basic output, input, and variables. |

## 02 - Flow Control

| File | Topic |
| --- | --- |
| [`06_if.py`](./02_flow_control/06_if.py) | Conditional statements with `if`, `elif`, and `else`. |
| [`07_boolean.py`](./02_flow_control/07_boolean.py) | Boolean values and logical conditions. |
| [`08_list.py`](./02_flow_control/08_list.py) | Creating and using lists. |
| [`09_list_method.py`](./02_flow_control/09_list_method.py) | Common list methods and operations. |
| [`exercises_02.py`](./02_flow_control/exercises_02.py) | Basic control-flow exercises. |
| [`exercises_03.py`](./02_flow_control/exercises_03.py) | List and conditional exercises. |
| [`exercises_04.py`](./02_flow_control/exercises_04.py) | Additional flow-control practice. |

## 03 - Loops

| File | Topic |
| --- | --- |
| [`10_loop_while.py`](./03_loop/10_loop_while.py) | Repetition with `while` loops. |
| [`11_loop_for.py`](./03_loop/11_loop_for.py) | Iterating with `for` loops and ranges. |
| [`12_functions.py`](./03_loop/12_functions.py) | An introductory example of functions used with loops. |
| [`exercises_05.py`](./03_loop/exercises_05.py) | While-loop exercises. |
| [`exercises_06.py`](./03_loop/exercises_06.py) | For-loop exercises. |
| [`exercises_07.py`](./03_loop/exercises_07.py) | Nested loops and repeated operations. |
| [`exercises_08.py`](./03_loop/exercises_08.py) | Mixed loop practice. |

## 04 - Logic and Dictionaries

| File | Topic |
| --- | --- |
| [`13_dictionaries.py`](./04_logic/13_dictionaries.py) | Creating dictionaries and accessing key-value pairs. |
| [`challange_count_letters.py`](./04_logic/challange_count_letters.py) | Counts letter occurrences in text. |
| [`challange_find_first_sum.py`](./04_logic/challange_find_first_sum.py) | Finds pairs or values that satisfy a sum challenge. |
| [`challange_jurassic.py`](./04_logic/challange_jurassic.py) | A small dinosaur-themed logic exercise. |
| [`exercises_09.py`](./04_logic/exercises_09.py) | Dictionary and logical-expression practice. |

## 05 - Regular Expressions

| File | Topic |
| --- | --- |
| [`14_re.py`](./05_regEx/14_re.py) | Introduction to Python's `re` module. |
| [`15_metachars.py`](./05_regEx/15_metachars.py) | Metacharacters for matching text patterns. |
| [`16_quantifiers.py`](./05_regEx/16_quantifiers.py) | Quantifiers such as `*`, `+`, `?`, and `{m,n}`. |
| [`17_sets.py`](./05_regEx/17_sets.py) | Character sets and exclusions in regular expressions. |
| [`exercises_10.py`](./05_regEx/exercises_10.py) | Basic regex matching exercises. |
| [`exercises_11.py`](./05_regEx/exercises_11.py) | Regex substitution exercises. |
| [`exercises_12.py`](./05_regEx/exercises_12.py) | Pattern extraction exercises. |
| [`exercises_13.py`](./05_regEx/exercises_13.py) | Quantifier and character-set practice. |
| [`exercises_14.py`](./05_regEx/exercises_14.py) | Additional regex examples. |
| [`exercises_15.py`](./05_regEx/exercises_15.py) | Mixed regular-expression challenges. |

## 06 - Dates, HTTP Requests, APIs, and Classes

| File | Topic |
| --- | --- |
| [`18_dates.py`](./06_request_ai_dates/18_dates.py) | Working with `datetime`, `timedelta`, and date formatting. |
| [`19_request.py`](./06_request_ai_dates/19_request.py) | HTTP requests and JSON responses using Python libraries. |
| [`19_1_requests_openai.py`](./06_request_ai_dates/19_1_requests_openai.py) | Sending prompts to the OpenAI API. |
| [`19_2_requests_deepseek.py`](./06_request_ai_dates/19_2_requests_deepseek.py) | Sending prompts to the DeepSeek API. |
| [`20_clases.py`](./06_request_ai_dates/20_clases.py) | A basic Python class example. |
| [`20_1_classes.py`](./06_request_ai_dates/20_1_classes.py) | An API wrapper implemented as a class. |
