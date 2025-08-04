# 🐍 OOP Assignment - Python

This project showcases Object-Oriented Programming (OOP) concepts in Python through two activities:

---

## 📱 Activity 1: Smartphone Class

A `Smartphone` class models basic smartphone functionality. A specialized `GamingPhone` subclass extends it with gaming-specific behavior such as gaming mode and battery drain adjustments.

### 🔧 OOP Concepts Demonstrated:
- **Encapsulation** – Internal state is managed using protected attributes (`_attribute`) and properties
- **Constructor** – `__init__()` method initializes each phone instance
- **Inheritance** – `GamingPhone` inherits from `Smartphone`
- **Polymorphism** – The `use_app()` method is overridden in `GamingPhone`
- **Custom Methods** – Install/uninstall apps, simulate usage, toggle gaming mode, charge battery

---

## 🐾 Activity 2: Polymorphism with Animals

This activity demonstrates polymorphism using an abstract `Animal` class with multiple subclasses (`Dog`, `Bird`, and `Fish`). Each subclass overrides the `move()` and `speak()` methods to reflect species-specific behavior.

### 🔧 OOP Concepts Demonstrated:
- **Abstraction** – `Animal` class uses `NotImplementedError` to enforce implementation in subclasses
- **Polymorphism** – Different animal subclasses implement the same method (`move()`, `speak()`) in unique ways

---

## 🚀 How to Run

Ensure you have Python 3 installed, then run the script:

```bash
python oop_assignment.py
