import math


def solve_quadratic(a, b, c):
    """Return roots of ax^2 + bx + c = 0.

    Returns a tuple of two roots or None if discriminant is negative.
    """
    if a == 0:
        raise ValueError("Coefficient a must not be zero for a quadratic equation")

    discriminant = b**2 - 4 * a * c
    if discriminant < 0:
        return None

    sqrt_d = math.sqrt(discriminant)
    return ((-b + sqrt_d) / (2 * a), (-b - sqrt_d) / (2 * a))


if __name__ == "__main__":
    print(solve_quadratic(1, -3, 2))  # expected (2.0, 1.0)

