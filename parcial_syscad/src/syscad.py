from typing import List

def suma_lista(nums: List[float]) -> float:
    """Devuelve la suma de una lista de números (ejemplo funcional)."""
    return sum(nums)

def promedio(nums: List[float]) -> float:
    """Devuelve el promedio de una lista; lanza ValueError si la lista está vacía."""
    if not nums:
        raise ValueError("La lista no puede estar vacía")
    return sum(nums) / len(nums)
