#!/bin/bash

# Désactiver la mise en veille écran + energy saving
xset s off          # désactive l'écran de veille
xset -dpms          # désactive le DPMS (extinction écran)
xset s noblank      # empêche l'écran de devenir noir

source venv/bin/activate
python3 simple-on-air.py
deactivate