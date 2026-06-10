import csv

def main():
    infile = open("customers.csv", "r")
    outfile = open("customer_country.csv", "w", newline="")

    reader = csv.reader(infile)
    writer = csv.writer(outfile)

    # skip header
    header = next(reader)

    writer.writerow(["ID", "Country"])

    for row in reader:
        customer_id = row[0]
        country = row[4]
        writer.writerow([customer_id, country])

    infile.close()
    outfile.close()

    print("customer_country.csv created successfully!")

main()
