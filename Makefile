.PHONY: cd

DAY = 0

cd:
	cp dayx.py "src/aoc2026/day$(DAY).py"
	touch "src/aoc2026/day$(DAY).test"
	touch "src/aoc2026/day$(DAY).data"
