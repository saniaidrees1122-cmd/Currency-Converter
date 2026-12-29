
import requests

def convert(amount, frm, to):
    url = f"https://open.er-api.com/v6/latest/{frm.upper()}"
    data = requests.get(url, timeout=10).json()

    if data.get("result") != "success":
        raise ValueError("Invalid currency code")

    rate = data["rates"][to.upper()]
    return amount * rate, rate

try:
    amt = float(input("Amount: "))
    frm = input("From (e.g. USD): ")
    to = input("To (e.g. PKR): ")

    result, rate = convert(amt, frm, to)

    print(f"{amt} {frm.upper()} = {result:,.2f} {to.upper()} (rate {rate})")

except (ValueError, KeyError):
    print("Invalid amount or currency code")

except requests.RequestException:
    print("Network problem, try again")
