class ExchangeRate:
    def __init__(self, rate_date, from_currency, to_currency,rate):
        self.rate_date = rate_date
        self.from_currency = from_currency
        self.to_currency = to_currency
        self.rate = rate

    def __repr__(self):
        return f"ExchangeRate(from_currency={self.from_currency}, to_currency={self.to_currency}, rate={self.rate}, rate_date={self.rate_date})"