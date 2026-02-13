from reports.average_gdp import AverageGdpReport



def test_average_gdp_calculation():
    report = AverageGdpReport()
    data = [
        {'country': 'USA', 'gdp': '100'},
        {'country': 'USA', 'gdp': '200'},
        {'country': 'China', 'gdp': '50'},
    ]
    for row in data:
        report.add_data(row)
    
    result, headers = report.generate()
    
    assert result[0] == ["USA", 150.0]
    assert result[1] == ["China", 50.0]
    assert headers == ["Country", "Average GDP"]

def test_sorting_descending():
    report = AverageGdpReport()
    report.add_data({'country': 'Low', 'gdp': '10'})
    report.add_data({'country': 'High', 'gdp': '100'})
    
    result, _ = report.generate()
    assert result[0][0] == "High"