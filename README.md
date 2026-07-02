<p align="center">
  <img src="https://img.shields.io/badge/Language-Python%203.10%2B-blue?style=for-the-badge&logo=python" alt="Python Version">
  <img src="https://img.shields.io/badge/Topic-Abstract%20Design%20Patterns-red?style=for-the-badge" alt="Design Patterns">
  <img src="https://img.shields.io/badge/Linter-Flake8-green?style=for-the-badge" alt="Flake8 Standard">
  <img src="https://img.shields.io/badge/Type%20Checking-Mypy-orange?style=for-the-badge" alt="Mypy Checked">
</p>

# DataDeck — Abstract Card Architecture

**42 Málaga** | **Author:** jmesa-ci
**Version:** 3.0

## 📖 Summary

Master Python's design patterns with abstract classes and interfaces by building a
modular, creature-based card system. Cards are dynamic data entities grouped into
families and equipped with capabilities used strategically. This project explores
three advanced abstract patterns — **Abstract Factory**, **separated capability
interfaces**, and **Strategy** — building a system flexible enough to handle many
Creature types while keeping the code clean and maintainable.

Each exercise builds on the previous one: from independent Creature families, to
Creatures with extra capabilities, to a full tournament engine that lets any
Creature fight with any compatible battle strategy.

## 🛠 Requirements

- Python 3.10+
- Code respects `flake8` linter standards
- All code includes comprehensive type annotations (checked with `mypy`)
- Functions handle exceptions gracefully to avoid crashes
- Authorized imports: `typing`, `abc` (plus builtins and standard types)
- External libraries are forbidden
- A `__init__.py` file is mandatory in every exercise folder

## 📂 Project Structure

```
.
├── ex0/
│   ├── __init__.py
│   └── creature.py          # Exercise 0: Creature Factory
├── ex1/
│   ├── __init__.py
│   └── creature.py          # Exercise 1: Capabilities
├── ex2/
│   ├── __init__.py
│   ├── creature.py
│   └── battle_strategy.py   # Exercise 2: Abstract Strategy
├── battle.py
├── capacitor.py
├── tournament.py
└── README.md
```

## 🌱 Exercises

### Exercise 0 — Creature Factory (`ex0/`, `battle.py`)
Introduces the **abstract factory** design pattern. `Creature` is an abstract class
holding `name`/`type` attributes, an abstract `attack()` method, and a concrete
`describe()` method. Four concrete families inherit from it: `Flameling`,
`Pyrodon`, `Aquabub`, and `Torragon`. `CreatureFactory` is an abstract class
exposing `create_base()` and `create_evolved()`; `FlameFactory` and `AquaFactory`
implement it for their respective families. The `ex0` package only exposes
factories — concrete Creature classes stay private to the package.
`battle.py` instantiates both factories, exercises describe/attack on base and
evolved Creatures, then makes two base Creatures fight.

### Exercise 1 — Capabilities (`ex1/`, `capacitor.py`)
Adds **capabilities as separate abstract interfaces**, decoupled from `Creature`
so they could apply to other entities in the future. `HealCapability` defines an
abstract `heal()` method; `TransformCapability` defines `transform()`/`revert()`
backed by a persistent state attribute that affects `attack()`. Two new families
combine `Creature` with a capability via multiple inheritance: `Sproutling` /
`Bloomelle` (healing, via `HealingFactory`) and `Shiftling` / `Morphagon`
(transforming, via `TransformingFactory`). As in ex0, only factories are exposed.
`capacitor.py` builds on `ex0` and exercises describe → attack → heal for the
healing family, and describe → attack → transform → attack → revert for the
transforming family.

### Exercise 2 — Abstract Strategy (`ex2/`, `tournament.py`)
Introduces the **strategy** pattern to decouple battle logic from Creature
capabilities. `BattleStrategy` is an abstract class defining `is_valid()` (checks
whether a Creature suits the strategy) and `act()` (executes the strategy).
Three concrete strategies: `NormalStrategy` (any Creature, just attacks),
`AggressiveStrategy` (requires `TransformCapability`: transform → attack →
revert), and `DefensiveStrategy` (requires `HealCapability`: attack → heal).
Invalid Creature/strategy combinations raise `InvalidStrategyError` with a clear
message. A `CreatureProtocol` (structural typing via `typing.Protocol`) describes
the shape a Creature must have to be usable by any strategy.
`tournament.py` defines a single `battle()` function that takes a list of
`(CreatureFactory, BattleStrategy)` opponents, makes every pair fight once using
each Creature's own strategy, and aborts gracefully on an invalid combination.

## ▶️ Usage

Each exercise's test script can be run independently from the project root:

```bash
python3 battle.py
python3 capacitor.py
python3 tournament.py
```

## ✅ Checks

```bash
flake8 .
mypy .
```

## 🤖 AI Usage Notice

In line with the project's AI Instructions chapter, any AI-assisted code in this
repository was reviewed, tested, and fully understood before submission. AI was
used to reduce repetitive tasks and support learning, not to replace
understanding of the underlying design patterns: abstract factory, capability
interfaces via multiple inheritance, and the strategy pattern.
