import csv

def main():
    infile = open("sales.csv", "r")
    outfile = open("salesreportFINAL.csv", "w", newline="")

    reader = csv.reader(infile)
    writer = csv.writer(outfile)

    # skip header
    next(reader)

    # dictionary to store totals per customer
    totals = {}

    for row in reader:
        customer_id = row[0]
        subtotal = float(row[3])
        tax = float(row[4])
        freight = float(row[5])

        order_total = subtotal + tax + freight

        if customer_id in totals:
            totals[customer_id] += order_total
        else:
            totals[customer_id] = order_total

    writer.writerow(["Customer ID", "Total"])

    for customer_id, total in totals.items():
        writer.writerow([customer_id, round(total, 2)])

    infile.close()
    outfile.close()

    print("salesreportFINAL.csv created successfully!")

main()
