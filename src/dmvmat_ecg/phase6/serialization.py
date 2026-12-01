"""Merge identical reporting fields without changing any fitted result."""


def validated_metadata(info, fixed):
    """Accept identical duplicates, fail closed on conflicting provenance."""
    for key in set(info) & set(fixed):
        if info[key] != fixed[key]:
            raise PermissionError("Conflicting fitted-result metadata: " + key)
    return {**info, **fixed}
