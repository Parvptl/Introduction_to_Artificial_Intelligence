# Lab 3: Game Playing Agent with the Minimax Algorithm

This project is part of a series of assignments for the DS2020 Introduction to Artificial Intelligence course.

## Description

This project involved creating an intelligent agent for a competitive, two-player, zero-sum game. The agent was designed to make optimal decisions by anticipating the opponent's moves, assuming the opponent also plays optimally.

This lab demonstrates the fundamental principles of game theory and adversarial search in an AI context.

## Concepts Applied

* **Game Tree Search:** The possible sequences of moves in the game were modeled as a game tree, which the agent explores to determine its best course of action.
* **Minimax Algorithm:** The core logic was implemented to recursively explore the game tree, maximizing the agent's own score while minimizing the opponent's score.
* **Alpha-Beta Pruning:** To make the search feasible in a reasonable amount of time, the minimax algorithm was optimized with alpha-beta pruning. This technique safely eliminates large portions of the game tree that do not need to be evaluated.

## Technical Skills

* **Language:** Python