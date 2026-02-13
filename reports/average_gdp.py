from .base import BaseReport

class AverageGdpReport(BaseReport):
    def generate(self):

        stats = {}
        
        for row in self.data:
            country = row['country']
            if country not in stats:
                stats[country] = []
            try:
                gdp = float(row['gdp'])
                stats[country].append(gdp)
            except (ValueError, KeyError):
                continue


        result = []
        for country, gdp_list in stats.items():
            if len(gdp_list):
                avg_gdp = sum(gdp_list) / len(gdp_list)
                result.append([country, round(avg_gdp, 2)])


        result.sort(key=lambda x: x[1], reverse=True)
        
        return result, ["Country", "Average GDP"]