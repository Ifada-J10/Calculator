from batch_calculator import process_calculation

def test_process_add_missing():
    assert process_calculation("add", "4", "6") == ("OK", 10, "")
