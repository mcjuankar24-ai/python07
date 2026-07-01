#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   capacitor.py                                         :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: jmesa-ci <jmesa-ci@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/11 14:51:53 by jmesa-ci            #+#    #+#            #
#   Updated: 2026/06/11 15:21:08 by jmesa-ci           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from ex1 import HealingFactory, TransformingFactory

print("Testing Creature with healing capability")
heal_factory = HealingFactory()

heal_base = heal_factory.create_base()
heal_evolved = heal_factory.create_evolved()

print(" base:")
print(heal_base.describe())
print(heal_base.attack())
print(heal_base.heal())
print(heal_base.heal("Pikachu"))

print(" evolved:")
print(heal_evolved.describe())
print(heal_evolved.attack())
print(heal_evolved.heal())
print(heal_evolved.heal("Pikachu"))
print()

print("Testing Creature with transform capability")
trans_factory = TransformingFactory()

trans_base = trans_factory.create_base()
trans_evolved = trans_factory.create_evolved()

print(" base:")
print(trans_base.describe())
print(trans_base.attack())
print(trans_base.transform())
print(trans_base.attack())
print(trans_base.revert())

print(" evolved:")
print(trans_evolved.describe())
print(trans_evolved.attack())
print(trans_evolved.transform())
print(trans_evolved.attack())
print(trans_evolved.revert())
