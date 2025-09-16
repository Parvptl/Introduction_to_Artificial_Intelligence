# Lab 4: Sudoku as a Constraint Satisfaction Problem

This project is part of a series of assignments for the DS2020 Introduction to Artificial Intelligence course.

## Description

This lab tackled the classic problem of solving Sudoku puzzles. Instead of treating it as a standard search problem, the challenge was framed as a Constraint Satisfaction Problem (CSP). The rules and state of the puzzle were encoded into a logical formula.

This project demonstrates how complex problems can be modeled and solved efficiently by leveraging logical inference and SAT solvers.

## Concepts Applied

* **Logical Agents:** The project required defining the problem in terms of logical variables and constraints that a machine could reason about.
* **Constraint Satisfaction:** The rules of Sudoku (e.g., each row, column, and 3x3 box must contain the digits 1-9 exactly once) were encoded as a set of logical constraints.
* **Propositional Logic & SAT:** The entire Sudoku puzzle and its rules were converted into a single Boolean Satisfiability Problem (SAT). A solution to the puzzle corresponds to a satisfying assignment (a model) for the logical formula.

## Technical Skills

* **Language:** Python
* **Libraries:** `pycosat` (a SAT solver)