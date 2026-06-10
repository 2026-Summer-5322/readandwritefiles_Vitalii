import csv

def main():
    infile = open("employee_data.csv", "r")
    outfile = open("employee_pay_report.csv", "w", newline="")

    reader = csv.reader(infile)
    writer = csv.writer(outfile)

    # skip header
    next(reader)

    writer.writerow(["ID", "Name", "Salary", "Bonus Amount", "Total Pay"])

    for row in reader:
        emp_id = row[0]
        name = row[1]
        salary = float(row[3])
        bonus_rate = float(row[7])

        bonus_amount = round(salary * bonus_rate, 2)
        total_pay = round(salary + bonus_amount, 2)

        writer.writerow([emp_id, name, salary, bonus_amount, total_pay])

    infile.close()
    outfile.close()

    print("employee_pay_report.csv created successfully!")

main()
