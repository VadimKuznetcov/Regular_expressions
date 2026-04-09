from enum import unique
from pprint import pprint
import csv
import re
# Читаем адресную книгу в формате CSV в список contacts_list
with open("phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=",")
    contacts_list = list(rows)

# TODO 1: выполните пункты 1-3 ДЗ
for contact in contacts_list[1:]:
    full_name = " ".join(contact[:3]).split()
    contact[0] = full_name[0] if len(full_name) > 0 else ""
    contact[1] = full_name[1] if len(full_name) > 1 else ""
    contact[2] = full_name[2] if len(full_name) > 2 else ""

phone_pattern = re.compile(
    r"(?:\+7|8)?\s*\(?(\d{3})\)?[\s\-]*(\d{3})[\s\-]*(\d{2})[\s\-]*(\d{2})"
    r"(?:\s*\(?(?:доб\.?|доп\.?)\s*(\d+)\)?)?"
)

for contact in contacts_list[1:]:
    phone = contact[5]
    if phone:
        match = phone_pattern.search(phone)
        if match:
            formatted_phone = f"+7({match.group(1)}){match.group(2)}-{match.group(3)}-{match.group(4)}"
            if match.group(5):
                formatted_phone += f" доб.{match.group(5)}"
            contact[5] = formatted_phone

seen = {}
for contact in contacts_list[1:]:
    key = (contact[0], contact[1])
    if key not in seen:
        seen[key] = contact
    else:
        for i in range(len(contact)):
            if not seen[key][i] and contact[i]:
                seen[key][i] = contact[i]

unique_contacts = [contacts_list[0]] + list(seen.values())
contacts_list = unique_contacts

pprint(contacts_list)

# TODO 2: сохраните получившиеся данные в другой файл
with open("phonebook.csv", "w", encoding="utf-8", newline='') as f:
    datawriter = csv.writer(f, delimiter=',')
    datawriter.writerows(contacts_list)