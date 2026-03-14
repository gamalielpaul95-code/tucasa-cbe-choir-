# Usajili wa Wanachoir TUCASA CBE DSM
import csv
import os

def register_member():
    print("\n=== Usajili wa Mwanachoir ===")
    jina = input("Jina kamili: ")
    simu = input("Namba ya simu: ")
    email = input("Email: ")

    file_exists = os.path.isfile('wanachoir.csv')

    with open('wanachoir.csv', mode='a', newline='', encoding='utf-8') as file:
        fieldnames = ['Jina', 'Simu', 'Email']
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        if not file_exists:
            writer.writeheader()
        writer.writerow({'Jina': jina, 'Simu': simu, 'Email': email})
    print("Usajili umefanikiwa! Karibu TUCASA Choir.")

if __name__ == "__main__":
    while True:
        register_member()
        end = input("\nUngependa kusajili mwanachoir mwingine? (ndio/hapana): ")
        if end.strip().lower() != 'ndio':
            break
    print("\nAsante kwa kutumia mfumo wa usajili!")
