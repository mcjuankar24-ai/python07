#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   battle.py                                            :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: jmesa-ci <jmesa-ci@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/11 13:01:56 by jmesa-ci            #+#    #+#            #
#   Updated: 2026/06/11 16:02:47 by jmesa-ci           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from ex0 import FlameFactory, AquaFactory


print("Testing factory")
flame_factory = FlameFactory()
aqua_factory = AquaFactory()

fire_base = flame_factory.create_base()
fire_evolved = flame_factory.create_evolved()

print(fire_base.describe())
fire_base.attack()
print(fire_evolved.describe())
fire_evolved.attack()

print()
aqua_base = aqua_factory.create_base()
aqua_evolved = aqua_factory.create_evolved()

print(aqua_base.describe())
aqua_base.attack()
print(aqua_evolved.describe())
aqua_evolved.attack()

print()
print("Testing Battle")
print(fire_base.describe())
print(" vs.")
print(aqua_base.describe())
print(" fight!")
fire_base.attack()
aqua_base.attack()
