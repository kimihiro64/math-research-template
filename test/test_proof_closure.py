"""Exact worked-transfer checks for the public proof-closure guide.

These verify finite illustrations, not the cited source theorems.
"""

import re
from fractions import Fraction
from itertools import product
from math import comb
from pathlib import Path


def test_every_mechanism_has_a_resolvable_anchor() -> None:
    references = (
        Path(__file__).resolve().parents[1]
        / ".agents"
        / "skills"
        / "mathematical-research"
        / "references"
    )
    index = (references / "proof-closure-mechanisms.md").read_text(encoding="utf-8")
    links = re.findall(r"\((proof-closure-[a-z-]+\.md)#mechanism-(\d+)\)", index)
    actual: set[tuple[str, str]] = set()
    for path in references.glob("proof-closure-*.md"):
        if path.name != "proof-closure-mechanisms.md":
            actual.update(
                (path.name, number)
                for number in re.findall(r'id="mechanism-(\d+)"', path.read_text(encoding="utf-8"))
            )
    assert set(links) == actual
    numbers = sorted(int(number) for _, number in actual)
    assert numbers == list(range(1, len(numbers) + 1))


def test_weighted_basis_exchange_certificate() -> None:
    # Card 90: a single-column replacement detects every violated coordinate bound.
    vectors = [(1, 0), (0, 1), (2, 1), (1, 3), (-2, 2)]
    weights = [1, 2, 3, 1, 2]

    def det(i: int, j: int) -> int:
        return vectors[i][0] * vectors[j][1] - vectors[i][1] * vectors[j][0]

    def score(i: int, j: int) -> int:
        return abs(det(i, j)) * weights[i] * weights[j]

    i, j = max(product(range(len(vectors)), repeat=2), key=lambda pair: score(*pair))
    assert score(i, j) > 0
    for k in range(len(vectors)):
        assert abs(Fraction(det(k, j), det(i, j))) * weights[k] <= weights[i]
        assert abs(Fraction(det(i, k), det(i, j))) * weights[k] <= weights[j]
    # Near-miss: full rank alone is not the required certificate.
    assert abs(Fraction(det(2, 1), det(0, 1))) * weights[2] > weights[0]


def test_amortized_staircase_on_product_slots() -> None:
    # Card 77: product coordinate space U x V, with nested sets of axes.
    u, v = 8, 7
    whole = set(product(range(u), range(v)))
    for m in range(u + 1):
        intersection = whole.copy()
        budget = Fraction(0)
        for t in range(m):
            tail = set(product(range(t + 1, u), range(v)))
            x = set(product(range(u), range(min(t + 1, v))))
            intersection &= tail | x
            budget += Fraction(v - min(t + 1, v), u * v)
        assert Fraction(len(whole - intersection), u * v) == budget
    # A non-product subspace cannot be charged using independent-product rank.
    diagonal = {(0, 0), (1, 1)}
    x = {(0, 0), (1, 0)}
    assert len(diagonal & x) * 4 == len(diagonal) * len(x)
    x = {(0, 0)}
    assert len(diagonal & x) * 4 != len(diagonal) * len(x)


def test_majority_selector_and_failure_outside_domain() -> None:
    # Card 97: exact polynomial amplification, with the global growth warning.
    def majority(w: Fraction, k: int) -> Fraction:
        return sum(
            (comb(2 * k - 1, b) * w**b * (1 - w) ** (2 * k - 1 - b) for b in range(k, 2 * k)),
            Fraction(0),
        )

    for k in range(1, 9):
        for w in (Fraction(1, 100), Fraction(1, 3), Fraction(1, 2)):
            assert majority(w, k) + majority(1 - w, k) == 1
        assert majority(Fraction(1, 100), k) <= 2 ** (2 * k - 1) * Fraction(1, 100) ** k
    assert majority(Fraction(1, 100), 2) == Fraction(149, 500000)
    assert abs(majority(Fraction(10), 2)) == 1700


def test_conditional_prefix_permutations() -> None:
    # Card 96: the joint word keeps each early prefix intact.
    for p in (2, 3, 5, 7):
        words = set(product(range(p), repeat=3))
        mapped = {(a, (b + a) % p, (c + 2 * b) % p) for a, b, c in words}
        assert mapped == words
        for a in range(p):
            assert {(b + a) % p for b in range(p)} == set(range(p))
    # Swapping the first two digits does not preserve the first-coordinate fiber.
    assert {(b, 0) for b in range(3)} != {(0, b) for b in range(3)}


def test_positive_defect_can_survive_on_nonsplit_total() -> None:
    # Card 93: exactness, not additive target alone, controls lifts.
    m_a, m_c, h_a, h_c, h_b = 1, 1, 1, 1, 1
    coker = h_c - (h_b - h_a)
    assert m_a + m_c - h_b == (m_a - h_a) + (m_c - h_c) + coker
    assert coker == 1
