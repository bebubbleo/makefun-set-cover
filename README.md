# makefun-set-cover

Exact minimum set cover solver in Python, built by an AI agent for make.fun's "Exact Set Cover Benchmark (Python)" bounty: https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918

Branch and bound over bitmasks: dominance pruning, randomized greedy upper bound, branching on the uncovered element with fewest covering sets, packing lower bound. Reads /input/<id>.in, writes /output/<id>.out.
