# Lab 2: Optimal Pathfinding with Informed Search

This project is part of a series of assignments for the DS2020 Introduction to Artificial Intelligence course.

## Description

Building upon the first lab, this project introduced costs for moving between states in a grid-based puzzle. The objective was to implement an agent that could find the optimal (least-cost) path from a start point to a target, not just any valid path.

This project demonstrates the application of heuristic-based search algorithms to solve optimization problems efficiently.

## Concepts Applied

* **Optimal Pathfinding:** The core task was to find the path with the minimum cumulative cost.
* **Informed (Heuristic) Search:** To find the optimal path efficiently, the following algorithms were implemented:
    * **Uniform Cost Search (UCS):** An algorithm that prioritizes expanding the lowest-cost path from the start.
    * **A\* Search:** A more advanced algorithm that combines the path cost from the start (`g(n)`) with a heuristic estimate of the cost to the goal (`h(n)`) to guide the search.

## Technical Skills

* **Language:** Python