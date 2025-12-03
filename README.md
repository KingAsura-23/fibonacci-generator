# Fibonacci Generator (Python)

A memory-efficient Fibonacci sequence generator built using Python's `yield` keyword.  
This project demonstrates how to generate values lazily, compute sequences without storing them in memory, and compare generator performance vs traditional list-based methods.

---

## 🧩 Project Task

Your task for today is to create a Python generator that produces Fibonacci numbers on demand **without storing the entire sequence in memory**. Please use Python generators for this.

### Create a Fibonacci sequence generator that:

- Uses Python’s generator function with the `yield` keyword  
- Generates Fibonacci numbers **one at a time**  
- Allows users to specify **how many numbers** to generate  
- Demonstrates **lazy evaluation** (values generated only when needed)  
- Shows the **memory efficiency** of generators vs lists  
- Prints each Fibonacci number **as it’s generated**  

This project gives you hands-on practice with Python generators, the `yield` keyword, and memory-efficient iteration — essential skills for working with large datasets and infinite sequences.

---

## 🚀 Features

### ✔ Lazy Evaluation  
The generator produces Fibonacci numbers **only when requested**, minimizing memory usage.

### ✔ No Full Storage in RAM  
Unlike list-based Fibonacci functions, this generator does *not* store all previous values.

### ✔ User-Controlled Sequence Length  
You choose how many Fibonacci numbers to generate.

### ✔ Memory Usage Comparison  
Includes a script showing the difference between list and generator memory usage using `sys.getsizeof()`.

### ✔ Clean, Modular Code  
Generator logic is separated into its own file for reuse and maintainability.

---

## 📦 Installation

Clone the repository:

```bash
git clone https://github.com/KingAsura-23/fibonacci-generator.git
cd fibonacci-generator
