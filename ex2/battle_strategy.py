#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   battle_strategy.py                                   :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: jmesa-ci <jmesa-ci@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/12 12:42:53 by jmesa-ci            #+#    #+#            #
#   Updated: 2026/07/01 13:02:16 by jmesa-ci           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from abc import ABC, abstractmethod
from typing import Protocol
from .creature import HealCapability, TransformCapability


class InvalidStrategyError(Exception):
    pass


class CreatureProtocol(Protocol):
    _name: str

    def attack(self) -> str:
        ...

    def describe(self) -> str:
        ...

    def heal(self) -> str:
        ...

    def transform(self) -> str:
        ...

    def revert(self) -> str:
        ...


class BattleStrategy(ABC):

    @abstractmethod
    def is_valid(self, creature: CreatureProtocol) -> bool:
        pass

    @abstractmethod
    def act(self, creature: CreatureProtocol) -> list[str]:
        pass


class NormalStrategy(BattleStrategy):

    def is_valid(self, creature: CreatureProtocol) -> bool:
        return True

    def act(self, creature: CreatureProtocol) -> list[str]:
        if not self.is_valid(creature):
            raise InvalidStrategyError(
                f"Invalid Creature '{creature._name}' for this normal strategy"
            )

        return [creature.attack()]


class AggressiveStrategy(BattleStrategy):

    def is_valid(self, creature: CreatureProtocol) -> bool:
        return isinstance(creature, TransformCapability)

    def act(self, creature: CreatureProtocol) -> list[str]:
        if not isinstance(creature, TransformCapability):
            raise InvalidStrategyError(
                f"Invalid Creature '{creature._name}' for this aggressive"
                f" strategy"
            )

        return [
            creature.transform(),
            creature.attack(),
            creature.revert(),
        ]


class DefensiveStrategy(BattleStrategy):

    def is_valid(self, creature: CreatureProtocol) -> bool:
        return isinstance(creature, HealCapability)

    def act(self, creature: CreatureProtocol) -> list[str]:
        if not self.is_valid(creature):
            raise InvalidStrategyError(
                f"Invalid Creature '{creature._name}' for this "
                f"defensive strategy"
            )

        return [
            creature.attack(),
            creature.heal()
        ]
