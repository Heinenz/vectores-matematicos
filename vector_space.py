"""vector_space.py

Implementación de la clase Vector usando métodos especiales (dunder methods).
Incluye ejemplos de uso en el bloque `if __name__ == '__main__':`.
"""
from math import sqrt
from typing import Tuple, Union

Number = Union[int, float]


class Vector:
    """Clase que representa un vector numérico de dimensión arbitraria.

    Soporta operaciones vectoriales básicas implementadas mediante métodos
    especiales (dunder methods): representación, longitud, indexación,
    comparación, suma, resta, multiplicación (escalar y producto punto) y
    cálculo de la magnitud (norma euclidiana).
    """

    def __init__(self, *components: Number):
        """Inicializa el vector con los componentes proporcionados.

        Raises:
            ValueError: si no se proporcionan componentes.
            TypeError: si alguno de los componentes no es numérico (int o float).
        """
        if len(components) == 0:
            raise ValueError("Vector vacío: se requiere al menos un componente")

        # Validar que todos los componentes sean numéricos
        for c in components:
            if not isinstance(c, (int, float)):
                raise TypeError(f"Componente no numérico: {c!r}")

        # Guardamos los componentes tal cual (int o float) para preservar tipos
        self._components: Tuple[Number, ...] = tuple(components)

    def __repr__(self) -> str:
        """Representación formal del vector: Vector(x1, x2, ...)."""
        comps = ", ".join(repr(c) for c in self._components)
        return f"Vector({comps})"

    def __len__(self) -> int:
        """Devuelve la dimensión (número de componentes)."""
        return len(self._components)

    def __getitem__(self, index: int) -> Number:
        """Acceso por índice a los componentes (soporta indexación negativa)."""
        return self._components[index]

    def __eq__(self, other) -> bool:
        """Comparación de igualdad componente a componente.

        Dos vectores son iguales si son instancias de Vector, tienen la misma
        dimensión y todos sus componentes coinciden exactamente.
        """
        if not isinstance(other, Vector):
            return NotImplemented
        return self._components == other._components

    def _validate_other_vector(self, other: "Vector"):
        if not isinstance(other, Vector):
            raise TypeError("La operación requiere otro Vector")
        if len(self) != len(other):
            raise ValueError("Los vectores deben tener la misma dimensión")

    def __add__(self, other: "Vector") -> "Vector":
        """Suma vectorial componente a componente."""
        self._validate_other_vector(other)
        return Vector(*(a + b for a, b in zip(self._components, other._components)))

    def __sub__(self, other: "Vector") -> "Vector":
        """Resta vectorial componente a componente."""
        self._validate_other_vector(other)
        return Vector(*(a - b for a, b in zip(self._components, other._components)))

    def __mul__(self, other):
        """Multiplicación por escalar o producto punto con otro Vector.

        - Si `other` es int o float: devuelve un Vector escalado.
        - Si `other` es Vector de misma dimensión: devuelve el producto punto (Number).
        """
        # Escalar (vector * numero)
        if isinstance(other, (int, float)):
            return Vector(*(c * other for c in self._components))

        # Producto punto (vector * vector)
        if isinstance(other, Vector):
            self._validate_other_vector(other)
            return sum(a * b for a, b in zip(self._components, other._components))

        return NotImplemented

    def __rmul__(self, other):
        """Multiplicación por la izquierda: escalar * vector."""
        # Aprovechamos __mul__ porque la multiplicación por escalar es conmutativa
        return self.__mul__(other)

    def __abs__(self) -> float:
        """Magnitud (norma euclidiana) del vector."""
        return sqrt(sum(float(c) * float(c) for c in self._components))


if __name__ == "__main__":
    # Ejemplos prácticos de uso
    print("Ejemplos de uso de la clase Vector:\n")

    v1 = Vector(1, 2, 3)
    v2 = Vector(4, 5, 6)

    print("v1:", v1)
    print("v2:", v2)

    print("len(v1):", len(v1))
    print("v1[0]:", v1[0])

    print("v1 + v2:", v1 + v2)
    print("v2 - v1:", v2 - v1)

    print("v1 * 3:", v1 * 3)
    print("3 * v1:", 3 * v1)

    print("v1 · v2 (producto punto):", v1 * v2)

    print("abs(Vector(3,4)):", abs(Vector(3, 4)))

    print("v1 == Vector(1,2,3):", v1 == Vector(1, 2, 3))
    print("v1 == v2:", v1 == v2)
