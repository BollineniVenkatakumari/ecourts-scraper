from datetime import datetime, timedelta
import os
import json

cnr = input("Enter CNR number: ").strip()
date_choice = input("Check for (today/tomorrow): ").strip().lower()
download_pdf_choice = input("Do you want to download PDF if available? (yes/no): ").strip().lower()

if date_choice == "tomorrow":
    target_date = (datetime.now() + timedelta(days=1)).strftime("%d-%m-%Y")
else:
    target_date = datetime.now().strftime("%d-%m-%Y")

print(f"\n Searching for CNR {cnr} for date: {target_date}")


case_listings = [
    {"cnr": "1234567890123456", "date": target_date, "serial": "101", "court": "Court A", "pdf": "case101.pdf"},
    {"cnr": "9876543210987654", "date": target_date, "serial": "102", "court": "Court B", "pdf": "case102.pdf"},
    {"cnr": "1234567890123456", "date": target_date, "serial": "103", "court": "Court C", "pdf": None},
]


found_cases = []
for case in case_listings:
    if case["cnr"] == cnr and case["date"] == target_date:
        found_cases.append(case)

if found_cases:
    print(f"\n Case(s) found for {target_date}:")
    for case in found_cases:
        print(f"Serial Number: {case['serial']} | Court Name: {case['court']}")
        if download_pdf_choice == "yes" and case["pdf"]:
            os.makedirs("pdfs", exist_ok=True)
            fake_pdf_path = os.path.join("pdfs", case["pdf"])
            with open(fake_pdf_path, "w") as f:
                f.write(f"PDF content for CNR {cnr}, Serial {case['serial']}")
            print(f" PDF downloaded: {fake_pdf_path}")
else:
    print(f"\n No case found for {target_date} with CNR {cnr}")


os.makedirs("output", exist_ok=True)
result_file = os.path.join("output", f"results_{target_date}.json")
with open(result_file, "w") as f:
    json.dump(found_cases, f, indent=2)
print(f"\n Results saved to {result_file}")