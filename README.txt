INTRODUCTION TO AI AND MACHINE LEARNING
Practical assignment  |  Aditi Kumari

Open AIML_Practical_Record.pdf for the 30 questions, methods, programs,
sample outputs and results. The contents page links to each practical.
You can fill in the enrolment number and section on the cover.

The folders follow the Practicals sheet in the supplied workbook.
Unit_1   01-06   AI and intelligent agents
Unit_2   07-12   Problem solving and search
Unit_3   13-18   Knowledge representation and reasoning
Unit_4   19-24   Uncertainty and game playing
Unit_5   25-30   Machine learning and evaluation

RUNNING THE PROGRAMS
Extract the ZIP and open a terminal in the AIML_Practicals folder.
All examples include their input data. No external dataset is needed.

1. Prolog  |  01-12
   The two .pro files for 01 and 04 use the classic Visual Prolog 5.x
   DOMAINS, PREDICATES, CLAUSES and GOAL format. Use the classic editor
   with its Test Goal command. They were not compiled in Visual Prolog.
   The printed examples for those tasks come from the corresponding
   SWI-Prolog versions in SWI_alternatives.

   To run any of the twelve .pl examples with SWI-Prolog installed, use
   one command per file. Each file has its own main goal.

   swipl -q -s SWI_alternatives/01_enrollment.pl
   swipl -q -s Unit_1/02_arithmetic.pl
   swipl -q -s SWI_alternatives/04_timetable.pl
   swipl -q -s Unit_2/08_astar.pl

   To try queries in the interactive console, load just one file.
   For example, run swipl -l Unit_2/12_n_queens.pl and enter
   once(queens(8, Board)).
   End the console session with halt.

2. Python  |  13-30
   Use Python 3.10 or newer. Practicals 25, 26 and 28 require packages.
   Run the first command once in your Python environment.

   python -m pip install -r requirements.txt
   python Unit_3/13_blocks_world.py
   python Unit_4/23_tic_tac_toe.py
   python Unit_5/28_bias_variance.py

   You can also open Python_Practicals_13-30.ipynb in Jupyter or Colab.
   Each code cell includes its own inputs. Sample output is already saved.

TESTED EXAMPLES
The .pl files ran in SWI-Prolog 9.2.9. The .py files ran in Python 3.12
with NumPy 2.3.5 and scikit-learn 1.8.0. Seeded random examples can vary
slightly by software version. All_Outputs.txt collects the console results.

The workbook gives the tasks. Where it supplies no dataset or threshold,
the programs use illustrative inputs. In particular, eligibility rules,
exam predictions and loan outcomes are fictional classroom examples.
