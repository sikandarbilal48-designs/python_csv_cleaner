import csv

rows = [
    ["Name", "Email", "City", "Age"],
    ["  ali khan ", "ALI@MAIL.COM", "lahore", "25"],
    ["Sara Ahmed", "sara@mail.com", "KARACHI", ""],
    ["  ali khan ", "ALI@MAIL.COM", "lahore", "25"],
    ["", "", "", ""],
    ["bilal", "bilal@mail", "Islamabad", "abc"],
    ["Hina Noor", "hina@mail.com", " multan", "31"],
]

with open("messy.csv", "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows(rows)

print("messy.csv created")

