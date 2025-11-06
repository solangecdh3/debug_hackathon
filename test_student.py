# test_student.py — add at least 4 tests that fail before fixes and pass after.
# Suggestions:
# - parse_percent handles '10%' and '0.05'
# - parse_time_ms handles '520ms' and '0.52s'
# - normalize_condition fixes spacing/case
# - compute_row_metrics yields expected numbers for a small example
# - summarize_by_condition/day match acceptance targets

from analyze import load_rows, summarize_by_condition, summarize_by_day
from helpers import parse_percent, parse_time_ms, normalize_condition, net_trials, compute_row_metrics

def test_parse_percent():
    # These fail with the original buggy parse_percent
    assert parse_percent('10%') == 0.10, "Should convert percent to decimal"
    assert parse_percent('0.05') == 0.05, "Should not divide plain decimals by 100"
    assert parse_percent('') == 0.0, "Empty string should return 0"
    pass

def test_parse_time_ms():
    # These fail with the original buggy parse_time_ms  
    assert parse_time_ms('520ms') == 520.0, "Should keep milliseconds as-is"
    assert parse_time_ms('0.52s') == 520.0, "Should convert seconds to milliseconds"
    assert parse_time_ms('1.0s') == 1000.0, "Should handle whole seconds"
    pass

def test_normalize_condition():
    # These fail with the original buggy normalize_condition
    assert normalize_condition(' control ') == 'Control', "Should strip spaces and title case"
    assert normalize_condition('TREATMENT') == 'Treatment', "Should title case uppercase"
    assert normalize_condition('multi  word') == 'Multi Word', "Should collapse multiple spaces"
    pass

def test_compute_row_metrics_example():
    # This fails with the original buggy compute_row_metrics
    result = compute_row_metrics(
        trials=100, 
        correct=86, 
        rt_text='0.52s', 
        dropout_text='10%', 
        exclusions=2)
    # net_trials = 100 - 2 - int(100*0.10) = 88
    # net_correct = min(86, 88) = 86  
    # rt_ms = 520.0
    assert result['net_trials'] == 88, "Should calculate net trials correctly"
    assert result['net_correct'] == 86, "Should bound correct by net trials"
    assert result['rt_ms'] == 520.0, "Should parse RT correctly"
    pass


if __name__ == "__main__":
    # Run all test functions
    test_parse_percent()
    test_parse_time_ms()
    test_normalize_condition()
    test_compute_row_metrics_example()
    print("All tests passed!")