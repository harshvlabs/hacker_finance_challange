import csv
from model.Request import Request_to_buy
from singleton.AppConfig import AppConfig
from model.Profile_model import Profile
from model.Financial_Event import FinancialEvent
from model.Payment_Options import PaymentOptionsToConsider
from model.exchange_rate_model import ExchangeRate
from pathlib import Path
from singleton.Data import profiles, exchangeRates
from openai import OpenAI

if __name__ == "__main__":
    print("Program started")

    config = AppConfig()
    user_profile_path = Path(__file__).resolve().parent.parent / "dataset" / "financial_profiles.csv"
    with open(user_profile_path, mode="r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            p = Profile(**row)
            profiles.append(p)

    print("Profile fetching completed")
    
    exchange_rate_path = Path(__file__).resolve().parent.parent / "dataset" / "exchange_rates.csv"
    with open(exchange_rate_path, mode="r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            er = ExchangeRate(**row)
            exchangeRates.append(er)
    
    user_finincial_event_path = Path(__file__).resolve().parent.parent / "dataset" / "financial_events.csv"
    with open(user_finincial_event_path, mode="r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            fe = FinancialEvent(**row)
            user_profile = next((p for p in profiles if p.user_id == fe.user_id), None)
            if user_profile:
                if user_profile.home_currency != fe.currency:
                    get_exchange_rate = next((er for er in exchangeRates if er.from_currency == fe.currency and er.to_currency == user_profile.home_currency), None)
                    if get_exchange_rate:
                        fe.amount = str(float(fe.amount) * float(get_exchange_rate.rate))
                user_profile.events.append(fe)

    print("Financial events fetching completed")
    print(f"Total profiles loaded: {len(profiles)}, Total exchange rates loaded: {len(exchangeRates)}, Total financial events loaded: {sum(len(p.events) for p in profiles)}")

    payment_options = list[PaymentOptionsToConsider]()
    payment_options_path = Path(__file__).resolve().parent.parent / "dataset" / "request_payment_options.csv"
    with open(payment_options_path, mode="r", encoding="utf-8", newline="") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    po = PaymentOptionsToConsider(**row)
                    payment_options.append(po)

    request_path = Path(__file__).resolve().parent.parent / "dataset" / "requests.csv"
    with open(request_path, mode="r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            request_given = Request_to_buy(**row)
            request_given.payment_options_available = [po for po in payment_options if po.request_id == request_given.request_id]
            user_profile = next((p for p in profiles if p.user_id == request_given.user_id), None)

    