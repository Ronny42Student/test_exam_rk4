def package_dependancy_resolver(packages: dict[str, list[str]]) -> list[str]:
    if not packages:
        return []

    in_degree: dict[str, int] = {pkg: 0 for pkg in packages}
    dependents: dict[str, list[str]] = {pkg: [] for pkg in packages}

    for pkg, deps in packages.items():
        for dep in set(deps):
            if dep in packages:
                dependents[dep].append(pkg) # lecture a l'inverse
                in_degree[pkg] += 1

    ready: deque[str] = sorted(
        [pkg for pkg, count in in_degree.items() if count == 0]
    )

    order: list[str] = []
    while ready:
        order.extend(ready)
        next_ready: list[str] = []

        for current in ready:
            for next_pkg in dependents[current]:
                in_degree[next_pkg] -= 1
                if in_degree[next_pkg] == 0:
                    next_ready.append(next_pkg)

        ready = sorted(next_ready)

    if len(order) != len(packages):
        return []

    return order


if __name__ == "__main__":
    try:
        value: list[str] = package_dependancy_resolver(
            {"web": [], "api": [], "frontend": ["web"], "backend": ["api"]}
        )

        print(value)
    except Exception as e:
        print(e)
