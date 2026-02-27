import csv

data = [{"table":"C","no":"071/C/NBP/2020","tradingDate":"2020-04-09",
"effectiveDate":"2020-04-10",
"rates":[
    {"currency":"dolar amerykański","code":"USD","bid":4.1117,"ask":4.1947},
    {"currency":"dolar australijski","code":"AUD","bid":2.5907,"ask":2.6431},
    {"currency":"euro","code":"EUR","bid":4.4945,"ask":4.5853}
]}]

rates = data[0]["rates"]

with open("rates.csv", "w", newline="", encoding="utf-8") as csvfile:
    writer = csv.writer(csvfile, delimiter=";")
    writer.writerow(["currency", "code", "bid", "ask"])

    for rate in rates:
        writer.writerow([
            rate["currency"],
            rate["code"],
            rate["bid"],
            rate["ask"]
        ])

