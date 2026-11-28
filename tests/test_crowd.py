import pytest
import game.crowd as mod

CASES = [
    ("crd_flow_field_version", (1,)),
    ("crd_density_avoid", (1,)),
    ("crd_fixed_step", (1,)),
    ("crd_path_cache_clear", (1,)),
    ("crd_object_generation", (1,)),
    ("crd_replay_determinism", (1,)),
    ("crd_flow_graph", (1,)),
    ("load_crowd", (1,)),
    ("spawn_crowd", (1,)),
    ("tick_crowd", (1,)),
    ("validate_crowd", (1,)),
    ("metrics_crowd", (1,)),
    ("audit_crowd", (1,)),
    ("fallback_crowd", (1,)),
    ("determinism_crowd", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
