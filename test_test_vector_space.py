import pytest
from vector_space import Vector


def test_init_repr_len_getitem():
    v = Vector(1, 2.5, -3)
    assert repr(v) == "Vector(1, 2.5, -3)"
    assert len(v) == 3
    assert v[0] == 1
    assert v[-1] == -3


def test_init_no_args_raises():
    with pytest.raises(ValueError):
        Vector()


def test_add_sub_and_dimension_mismatch():
    v1 = Vector(1, 2, 3)
    v2 = Vector(4, 5, 6)
    assert v1 + v2 == Vector(5, 7, 9)
    assert v2 - v1 == Vector(3, 3, 3)

    # Operación con dimensiones distintas debe lanzar ValueError
    with pytest.raises(ValueError):
        _ = v1 + Vector(1, 2)


def test_scalar_multiplication_both_orders():
    v = Vector(1, -2, 3)
    assert v * 3 == Vector(3, -6, 9)
    assert 3 * v == Vector(3, -6, 9)


def test_dot_product_between_vectors():
    v1 = Vector(1, 2, 3)
    v2 = Vector(4, 5, 6)
    assert v1 * v2 == 1 * 4 + 2 * 5 + 3 * 6  # 32


def test_magnitude_and_equality():
    assert abs(Vector(3, 4)) == 5.0
    assert Vector(1, 2, 3) == Vector(1, 2, 3)
    assert not (Vector(1, 2, 3) == Vector(1, 2, 4))


@pytest.mark.parametrize(
    "a,b,expected_sum,expected_dot",
    [
        ((1, 2), (3, 4), (4, 6), 1 * 3 + 2 * 4),
        ((0, 0), (0, 0), (0, 0), 0),
        ((-1, 5), (2, -3), (1, 2), -1 * 2 + 5 * -3),
    ],
)
def test_parametrized_vector_ops(a, b, expected_sum, expected_dot):
    va = Vector(*a)
    vb = Vector(*b)
    assert va + vb == Vector(*expected_sum)
    assert va * vb == expected_dot


@pytest.mark.parametrize(
    "components,scalar",
    [
        ((1, 2), 3),
        ((0, -1), -2),
        ((2.5, -0.5, 1), 4),
    ],
)
def test_parametrized_scalar_mul(components, scalar):
    v = Vector(*components)
    expected = Vector(*(c * scalar for c in components))
    assert v * scalar == expected
    assert scalar * v == expected
