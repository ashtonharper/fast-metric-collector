from metric_collector.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_4fe9c8():
    raw = [" beacon ", "alpha\n", "  ", "delta"]
    assert process_data(raw) == ["beacon", "alpha", "delta"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ","
    assert run_diagnostic(verbose=False) == 0
