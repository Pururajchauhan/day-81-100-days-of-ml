# Day 81: Learning Curves

Part of my 100 Days of Machine Learning learning journal. These are my own
study notes and practice code for this day, written in my own words.

## What this topic is about

Today is about diagnosing whether more data or a bigger model will help. The goal is to understand the idea well enough to
explain it simply, use it in code, and know where it fits in a real machine
learning project. Small, correct examples matter more than memorised
definitions, so the practice file builds the core idea step by step on
synthetic data and prints the result.

## Key concepts

- Held-out test data
- Cross-validation for stability
- Metrics matched to the business cost
- Comparing against a simple baseline
- How learning curves connects to the days before and after it in this journal

## Worked example

Example: 95 percent accuracy means little if 95 percent of all cases belong to one class already.

## Practice file

`practice.py` contains an original, runnable Python demo for this topic.
It creates small synthetic data, applies the main idea of learning curves,
and prints the output so the result can be checked by running:

```bash
python practice.py
```

## Source credit

Learning reference (my fork): https://github.com/Pururajchauhan/100-days-of-machine-learning
The original course material belongs to its original author. The notes and
code in this repository are my own original practice, not copied material.
