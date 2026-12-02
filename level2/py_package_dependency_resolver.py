"""
Write a function that determines a valid package installation order by resolving dependencies.
Use topological sorting to ensure dependencies are installed before the packages that require them.

The function should:
- Take a dictionary where keys are package names and values are lists of dependencies
- Return packages in installation order (dependencies first)
- Return empty list if no valid order exists (circular dependencies)
- Handle empty input and isolated dependency chains
- Ignore references to packages not in the input dictionary

Algorithm requirements:
- Use topological sorting (e.g., Kahn's algorithm)
- Process packages with no remaining dependencies first
- Ensure deterministic output when multiple valid orders exist

Edge cases to handle:
- Empty input: return empty list
- Packages with no dependencies: include in output first
- Multiple independent chains: process all chains
- Circular dependencies: return empty list
- Non-existent dependencies: ignore missing packages
- Self-dependencies: return empty list

Notes:
- For deterministic output, process packages alphabetically when choices exist
- A package cannot be installed until all its dependencies are installed
- If any circular dependency exists, no valid installation order is possible
"""

def package_dependency_resolver(packages: dict[str, list[str]]) -> list[str]:
    from heapq import heapify, heappop, heappush
    # pkg -> dependency in given dict
    # needs reversing so a directed edge = dep -> pkg
    if not packages:
        return []

    valid_pkgs = set(packages.keys())   # removing duplicates

    # init the structs - dict removes need for translation
    adj: dict[str, list[str]] = {pkg: [] for pkg in valid_pkgs}
    in_degree: dict[str, int] = {pkg: 0 for pkg in valid_pkgs}

    # build graph by reversing dict
    for pkg, deps in packages.items():
        for dep in deps:
            if dep in valid_pkgs:
                adj[dep].append(pkg)
                in_degree[pkg] += 1

    # collect all pks w/ in-degree of 0 to init queue
    ready_q: list[str] = [pkg for pkg, count in in_degree.items() if count == 0]
    heapify(ready_q)

    res = []

    while ready_q:
        curr = heappop(ready_q)
        res.append(curr)

        for dep in adj[curr]:
            in_degree[dep] -= 1
            if in_degree[dep] == 0:
                heappush(ready_q, dep)

    if len(res) == len(valid_pkgs):
        return res
    
    # otherwise circular
    return []


if __name__ == "__main__":
    print(package_dependency_resolver({
        "app": ["database"],
        "database": ["driver"],
        "driver": []
        }))  # Expected: ["driver", "database", "app"]
    print(package_dependency_resolver({
        "A": [],
        "B": ["A"],
        "C": ["A", "B"]
        }))  # Expected: ["A", "B", "C"]
    print(package_dependency_resolver({}))  # Expected: []
    print(package_dependency_resolver({
        "X": ["Y"],
        "Y": ["X"]}))  # Expected: []
    print(package_dependency_resolver({
        "web": [],
        "api": [],
        "frontend": ["web"],
        "backend": ["api"]
        }))  # Expected: ["api", "web", "backend", "frontend"]