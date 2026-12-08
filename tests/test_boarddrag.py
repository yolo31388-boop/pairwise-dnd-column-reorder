import pytest
import web.boarddrag as mod

CASES = [
    ("bdg_hit_coord", (1,)),
    ("bdg_scroll_lock", (1,)),
    ("bdg_insert_index", (1,)),
    ("bdg_copy_key", (1,)),
    ("bdg_column_height", (1,)),
    ("bdg_server_writeback", (1,)),
    ("load_boarddrag", (1,)),
    ("build_boarddrag", (1,)),
    ("render_boarddrag", (1,)),
    ("validate_boarddrag", (1,)),
    ("metrics_boarddrag", (1,)),
    ("audit_boarddrag", (1,)),
    ("fallback_boarddrag", (1,)),
    ("determinism_boarddrag", (1,)),
    ("replay_boarddrag", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
