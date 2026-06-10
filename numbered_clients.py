def main():
    infile = open("clients.txt", "r")
    outfile = open("numbered_clients.txt", "w")

    count = 1
    for line in infile:
        outfile.write(str(count) + ". " + line)
        count += 1

    infile.close()
    outfile.close()

    print("numbered_clients.txt created successfully!")

main()
