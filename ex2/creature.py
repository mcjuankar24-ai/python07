#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   creature.py                                          :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: jmesa-ci <jmesa-ci@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/11 12:26:29 by jmesa-ci            #+#    #+#            #
#   Updated: 2026/06/30 12:50:30 by jmesa-ci           ###   ########.fr      #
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


class HealCapability(ABC):
    def heal(self, target: str = "itself") -> str:
        if (target != "itself"):
            return (f" {target}")
        return (f" {target}")


class TransformCapability(ABC):
    def transform(self) -> str:
        self._transformed = True
        return ("")

    def revert(self) -> str:
        self._transformed = False
        return ("")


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


class Sproutling(Creature, HealCapability):
    def __init__(self, name: str, type: str):
        super().__init__("Sproutling", "Grass")

    def describe(self) -> str:
        return super().describe()

    def attack(self) -> str:
        return (f"{self._name} uses Vine Whip!")

    def heal(self, target: str = "itself") -> str:
        text = f"{self._name} heals"
        text = text + super().heal(target) + " for a small amount"
        return text


class Bloomelle(Creature, HealCapability):
    def __init__(self, name: str, type: str):
        super().__init__("Bloomelle", "Grass/Fairy")

    def describe(self) -> str:
        return super().describe()

    def attack(self) -> str:
        return (f"{self._name} uses Petal Dance!")

    def heal(self, target: str = "itself") -> str:
        text = f"{self._name} heals"
        text = text + super().heal(target) + " and others for a large amount"
        return text


class Shiftling(Creature, TransformCapability):
    def __init__(self, name: str, type: str) -> None:
        super().__init__("Shiftling", "Normal")
        self._transformed = False

    def describe(self) -> str:
        return super().describe()

    def attack(self) -> str:
        if (self._transformed is False):
            return (f"{self._name} attacks normally.")
        else:
            return (f"{self._name} performs a boosted strike!")

    def transform(self) -> str:
        super().transform()
        return (f"{self._name} shifts into a sharper form!")

    def revert(self) -> str:
        super().revert()
        return (f"{self._name} returns to normal.")


class Morphagon(Creature, TransformCapability):
    def __init__(self, name: str, type: str) -> None:
        super().__init__("Morphagon", "Normal/Dragon")
        self._transformed = False

    def describe(self) -> str:
        return super().describe()

    def attack(self) -> str:
        if (self._transformed is False):
            return (f"{self._name} attacks normally.")
        else:
            return (f"{self._name} unleashes a devastating morph strike!")

    def transform(self) -> str:
        super().transform()
        return (f"{self._name} morphs into a dragonic battle form!")

    def revert(self) -> str:
        super().revert()
        return (f"{self._name} stabilizes its form.")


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


class HealingFactory(CreatureFactory):
    def create_base(self) -> Sproutling:
        return Sproutling("Sproutling", "Grass")

    def create_evolved(self) -> Bloomelle:
        return Bloomelle("Bloomelle", "Grass/Fairy")


class TransformingFactory(CreatureFactory):
    def create_base(self) -> Shiftling:
        return Shiftling("Shiftling", "Normal")

    def create_evolved(self) -> Morphagon:
        return Morphagon("Morphagon", "Normal/Dragon")
