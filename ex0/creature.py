#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   creature.py                                          :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: jmesa-ci <jmesa-ci@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/11 12:26:29 by jmesa-ci            #+#    #+#            #
#   Updated: 2026/06/12 13:16:20 by jmesa-ci           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from abc import ABC, abstractmethod


class Creature(ABC):
    def __init__(self, name: str, type: str) -> None:
        self._name = name
        self._type = type

    @abstractmethod
    def attack(self) -> str:
        pass

    def describe(self) -> str:
        return (f"{self._name} is a {self._type} type Creature")


class CreatureFactory(ABC):
    @abstractmethod
    def create_base(self) -> Creature:
        pass

    @abstractmethod
    def create_evolved(self) -> Creature:
        pass


class Flameling(Creature):
    def __init__(self, name: str, type: str) -> None:
        super().__init__("Flameling", "Fire")

    def describe(self) -> str:
        return (super().describe())

    def attack(self) -> str:
        return (f"{self._name} uses Ember!")


class Pyrodon(Creature):
    def __init__(self, name: str, type: str) -> None:
        super().__init__("Pyrodon", "Fire/Flying")

    def describe(self) -> str:
        return (super().describe())

    def attack(self) -> str:
        return (f"{self._name} uses Flamethrower!")


class Aquabub(Creature):
    def __init__(self, name: str, type: str) -> None:
        super().__init__("Aquabub", "Water")

    def describe(self) -> str:
        return (super().describe())

    def attack(self) -> str:
        return (f"{self._name} uses Water Gun!")


class Torragon(Creature):
    def __init__(self, name: str, type: str) -> None:
        super().__init__("Torragon", "Water")

    def describe(self) -> str:
        return (super().describe())

    def attack(self) -> str:
        return (f"{self._name} uses Hydro Pump!")


class FlameFactory(CreatureFactory):
    def create_base(self) -> Flameling:
        return Flameling("Flameling", "Fire")

    def create_evolved(self) -> Pyrodon:
        return Pyrodon("Pyrodon", "Fire/Flying")


class AquaFactory(CreatureFactory):
    def create_base(self) -> Aquabub:
        return Aquabub("Aquabub", "Water")

    def create_evolved(self) -> Torragon:
        return Torragon("Torragon", "Water")
