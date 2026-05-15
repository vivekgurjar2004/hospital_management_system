# patient.py – Patient CRUD operations

from utils import *

_KEYS = [
    "patient_id", "name", "age", "gender",
    "disease", "address", "mobile", "doctor", "appt_date"
]


#Helpers

def _parse():

    records = []

    lines = read_lines(PATIENTS_FILE)

    for line in lines:

        parts = line.split("|")

        if len(parts) == len(_KEYS):

            patient = {}

            for i in range(len(_KEYS)):

                patient[_KEYS[i]] = parts[i].strip()

            records.append(patient)

    return records


def _save(records):

    lines = []

    for record in records:

        row = ""

        for i in range(len(_KEYS)):

            row += record[_KEYS[i]]

            if i != len(_KEYS) - 1:

                row += " | "

        lines.append(row)

    write_lines(PATIENTS_FILE, lines)


def _id_exists(pid):

    records = _parse()

    for record in records:

        if record["patient_id"] == pid:

            return True

    return False


def _display(r: dict):
    print(f"""
  Patient ID    : {r['patient_id']}
  Name          : {r['name']}
  Age           : {r['age']}
  Gender        : {r['gender']}
  Disease       : {r['disease']}
  Address       : {r['address']}
  Mobile        : {r['mobile']}
  Doctor        : {r['doctor']}
  Appt. Date    : {r['appt_date']}
  {'-'*45}""")


#CRUD 

def add_patient(rec_id: str):
    print_header("Add Patient")

    pid = input_non_empty("  Patient ID    : ")

    if _id_exists(pid):
        print("  [!] Patient ID already exists.")
        pause()
        return

    record = {
        "patient_id": pid,
        "name": input_non_empty("  Name          : "),
        "age": str(input_int("  Age           : ", 0, 150)),
        "gender": input_non_empty("  Gender (M/F/O): ").upper(),
        "disease": input_non_empty("  Disease       : "),
        "address": input_non_empty("  Address       : "),
        "mobile": input_non_empty("  Mobile        : "),
        "doctor": input_non_empty("  Assigned Doc  : "),
        "appt_date": input("  Appt Date (YYYY-MM-DD, Enter=today): ").strip() or get_today()
    }

    append_line(PATIENTS_FILE, " | ".join(record[k] for k in _KEYS))

    log_activity(rec_id, f"Added patient {record['name']} (ID:{pid})")

    print("  ✔ Patient added successfully.")
    pause()

def view_all_patients():
    print_header("All Patients")
    records = _parse()
    if not records:
        print("  No patients found.")
    else:
        for r in records:
            _display(r)
    pause()


def search_patient_by_name(name_query: str = "") -> list[dict]:
    if not name_query:
        name_query = input_non_empty("  Enter Patient Name : ")

    patients = _parse()

    matches = [
        patient for patient in patients
        if name_query.lower() in patient["name"].lower()
    ]

    print_header(f"Search Results – '{name_query}'")

    if matches:
        for patient in matches:
            _display(patient)
    else:
        print("  No patients found.")

    pause()
    return matches


def update_patient(rec_id: str):
    print_header("Update Patient")
    pid = input_non_empty("  Enter Patient ID to update : ")
    records = _parse()
    for i, r in enumerate(records):
        if r["patient_id"] == pid:
            print("  (Leave blank to keep current value)")
            r["name"] = input(f"Name [{r['name']}] : ").strip() or r["name"]
            r["age"] = input(f"Age [{r['age']}]  : ").strip() or r["age"]
            r["gender"] = input(f"Gender [{r['gender']}] : ").strip().upper() or r["gender"]
            r["disease"] = input(f"Disease [{r['disease']}]   : ").strip() or r["disease"]
            r["address"] = input(f"Address [{r['address']}]   : ").strip() or r["address"]
            r["mobile"] = input(f"Mobile   [{r['mobile']}]    : ").strip() or r["mobile"]
            r["doctor"] = input(f"Doctor   [{r['doctor']}]    : ").strip() or r["doctor"]
            r["appt_date"] = input(f"Appt Date [{r['appt_date']}]: ").strip() or r["appt_date"]
            records[i] = r
            _save(records)
            log_activity(rec_id, f"Updated patient ID:{pid}")
            print("  ✔  Patient updated successfully.")
            pause(); return
    print("  [!] Patient ID not found.")
    pause()


def delete_patient(rec_id: str):
    print_header("Delete Patient")
    pid = input_non_empty("  Enter Patient ID to delete : ")
    records = _parse()
    new_records = [r for r in records if r["patient_id"] != pid]
    if len(new_records) == len(records):
        print("  [!] Patient ID not found.")
    else:
        _save(new_records)
        log_activity(rec_id, f"Deleted patient ID:{pid}")
        print("  ✔  Patient deleted successfully.")
    pause()


def get_patient_by_id(pid: str) -> dict | None:
    for r in _parse():
        if r["patient_id"] == pid:
            return r
    return None


def get_patient_by_name(name: str) -> dict | None:
    name_lower = name.lower()
    for r in _parse():
        if r["name"].lower() == name_lower:
            return r
    return None
