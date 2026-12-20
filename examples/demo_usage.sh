#!/bin/bash
python main.py -i data/habits.json -o data/output.json -m process --category здоровье
python main.py -i data/habits.json -o data/output.json -m analyze
python main.py -i data/habits.json -o data/output.json -m stats --min-streak 2
python main.py -i data/habits.json -o data/output.json -m process --min-frequency 3 -v