# Gallon Bucket Problem

## Overview
A Python solution to the classic water jug problem: measure exactly 4 gallons of water using only a 3‑gallon bucket and a 5‑gallon bucket, in fewer than 15 steps.

## Background
This problem is a classic exercise in state‑space search. The goal is to demonstrate how BFS (breadth‑first search) can be used to find the shortest sequence of operations to reach a target volume when only two unmarked jugs are available. The problem is often used to introduce fundamental concepts in algorithms and artificial intelligence.

## Problem Statement
- **Jug capacities:** 3 gallons and 5 gallons
- **Target:** 4 gallons
- **Allowed operations:**
  - Fill a jug completely
  - Empty a jug
  - Pour from one jug to another until either the source is empty or the destination is full
- **Constraint:** Solve in **≤ 15 steps**

## Repository Structure
├── gallon_bucket.py # Main Python solution using BFS
└── README.md # This file

## Setup

### Prerequisites
- Python 3.x (no third-party packages required)

### Clone the repository
```bash
git clone https://github.com/RossJiao/gallon-bucket-project.git
cd gallon-bucket-project
