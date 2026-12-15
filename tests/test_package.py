"""The package root loads each use case on first access."""

import pytest

import external_solver


def test_dir_lists_every_use_case_before_it_is_loaded() -> None:
    names = dir(external_solver)
    assert set(external_solver.__all__) <= set(names)
    assert names == sorted(names)


def test_a_use_case_loads_on_first_access_and_stays() -> None:
    module = external_solver.knapsack
    assert module.__name__ == "external_solver.knapsack"
    assert callable(module.solve)
    assert vars(external_solver)["knapsack"] is module


def test_an_unknown_attribute_is_an_attribute_error() -> None:
    with pytest.raises(AttributeError, match="has no attribute 'vehicle_routing'"):
        external_solver.vehicle_routing
