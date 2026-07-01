from typing import TypeAlias, cast

from ex2.creature import (
    AquaFactory,
    CreatureFactory,
    FlameFactory,
    HealingFactory,
    TransformingFactory,
)
from ex2.battle_strategy import (
    AggressiveStrategy,
    BattleStrategy,
    CreatureProtocol,
    DefensiveStrategy,
    InvalidStrategyError,
    NormalStrategy,
)

Opponent: TypeAlias = tuple[CreatureFactory, BattleStrategy]


def battle(opponents: list[Opponent]) -> None:
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")

    for i in range(len(opponents)):
        for j in range(i + 1, len(opponents)):

            factory1, strategy1 = opponents[i]
            factory2, strategy2 = opponents[j]

            creature1: CreatureProtocol = cast(
                CreatureProtocol,
                factory1.create_base(),
            )
            creature2: CreatureProtocol = cast(
                CreatureProtocol,
                factory2.create_base(),
            )

            print("* Battle *")
            print(creature1.describe())
            print("vs.")
            print(creature2.describe())
            print("now fight!")

            try:
                actions1 = strategy1.act(creature1)
                actions2 = strategy2.act(creature2)

                for action in actions1:
                    print(action)

                for action in actions2:
                    print(action)

            except InvalidStrategyError as error:
                print(f"Battle error, aborting tournament: {error}")
                return


def main() -> None:

    print("Tournament 0 (basic)")
    print("[ (Flameling+Normal), (Healing+Defensive) ]")

    tournament0: list[Opponent] = [
        (FlameFactory(), NormalStrategy()),
        (HealingFactory(), DefensiveStrategy()),
    ]

    battle(tournament0)

    print()

    print("Tournament 1 (error)")
    print("[ (Flameling+Aggressive), (Healing+Defensive) ]")

    tournament1: list[Opponent] = [
        (FlameFactory(), AggressiveStrategy()),
        (HealingFactory(), DefensiveStrategy()),
    ]

    battle(tournament1)

    print()

    print("Tournament 2 (multiple)")
    print("[ (Aquabub+Normal), (Healing+Defensive), (Transform+Aggressive) ]")

    tournament2: list[Opponent] = [
        (AquaFactory(), NormalStrategy()),
        (HealingFactory(), DefensiveStrategy()),
        (TransformingFactory(), AggressiveStrategy()),
    ]

    battle(tournament2)


if __name__ == "__main__":
    main()
