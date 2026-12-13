def add(a, b):
    return a + b


def divide(a, b):
    """Делит a на b, выбрасывает ValueError при делении на ноль."""
    if b == 0:
        raise ValueError("Деление на ноль невозможно")
    return a / b
