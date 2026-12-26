from datalogger import generera_data, analysera

def test_generera():
    data = generera_data(10)
    assert len(data) == 10
    assert data[0][0] == 0

def test_analysera():
    stats = analysera([(0, 20.0), (1, 22.0), (2, 24.0)])
    assert stats["medel"] == 22.0
    assert stats["min"] == 20.0
    assert stats["max"] == 24.0
