def trib(k):
    """Returns the k-th Tribonacci number using memoization"""

    return _trib(k, {})

def _trib(k, d):
    """Recursive helper function for trib with memoization"""

    if k == 1 or k == 2:
        return 0
    elif k == 3:
        return 1
    if k not in d:
        d[k] = _trib(k-1, d) + _trib(k-2, d) + _trib(k-3, d)
    return d[k]
