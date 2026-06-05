# 4-Gallon Water Bucket Problem

## Overview
A Python program that solves the classic water jug problem: measure exactly
4 gallons of water using only an unmarked 3-gallon bucket and an unmarked
5-gallon bucket, in less than 15 steps.

## Problem Statement
Two kids need to fetch exactly 4 gallons of water from a stream.
They only have two unmarked buckets — one holds 3 gallons, the other holds 5 gallons.
The goal is to find the shortest sequence of steps to measure exactly 4 gallons.

## Approach
This program uses **Breadth-First Search (BFS)** to find the shortest solution.

- Each state is represented as `(a, b)` where `a` = gallons in the 3G jug and `b` = gallons in the 5G jug
- The program explores all possible actions at each step
- BFS guarantees the shortest path is found first

### Possible actions at each step:
- Fill the 3-gallon jug
- Fill the 5-gallon jug
- Empty the 3-gallon jug
- Empty the 5-gallon jug
- Pour from the 3-gallon jug into the 5-gallon jug
- Pour from the 5-gallon jug into the 3-gallon jug

## Repository Structure
├── solution.py    # Main program
## Setup

### Prerequisites
- Python 3.x (no third-party packages required)

### Clone the repository
```bash
git clone https://github.com/RossJiao/4-gallon-water-bucket.git
cd 4-gallon-water-bucket
```

## Run
```bash
python3 solution.py
```

## Sample Output
Solution found!
Start: (0, 0)
Step 1: Fill 5-gallon jug -> (0, 5)
Step 2: Pour 3 gal from 5G to 3G -> (3, 2)
Step 3: Empty 3-gallon jug -> (0, 2)
Step 4: Pour 2 gal from 5G to 3G -> (2, 0)
Step 5: Fill 5-gallon jug -> (2, 5)
Step 6: Pour 1 gal from 5G to 3G -> (3, 4)
Goal reached: (3, 4)
Total steps: 6

## Results
- Solution found in **6 steps**, well within the 15-step limit
- The optimal path measures exactly 4 gallons in the 5-gallon jug

## Limitations
- Solves only the 3-gallon and 5-gallon jug configuration
- Target is fixed at 4 gallons
