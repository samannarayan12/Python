

header = "BOOKSTORE RECEIPT\n\tCUSTOMER PURCHASE\n"
book1 = "BOOK:\t{}\n\tPRICE:\t₹{}".format("Python Basics", 450)
book2 = "BOOK:\t{}\n\tPRICE:\t₹{}".format("Data Science Intro", 600)
total = "TOTAL:\t₹{}".format(450 + 600)
thank_you = "\nTHANK YOU FOR SHOPPING WITH US!"

receipt = (header + "\n" + book1 + "\n" + book2 + "\n" + total + thank_you)
print(receipt.upper())