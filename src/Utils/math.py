def _wrap(number, lowerBound, upperBound, depthLimit: int, recursions=0) -> float:
    if recursions > depthLimit:
        return number

    if number < lowerBound:
        return wrap(upperBound - number, lowerBound, upperBound, depthLimit, recursions + 1)
    elif number > upperBound:
        return wrap(lowerBound + number, lowerBound, upperBound, depthLimit, recursions + 1)
    else:
        return number


def wrap(number: float, lowerBound: float, upperBound: float, depthLimit: int, recursions=0) -> float:
    return _wrap(number, lowerBound, upperBound, depthLimit, recursions)


def wrap_int(number: int, lowerBound: int, upperBound: int, depthLimit: int, recursions=0) -> int:
    return round(_wrap(number, lowerBound, upperBound, depthLimit, recursions))
