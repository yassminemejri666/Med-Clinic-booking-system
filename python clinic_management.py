import os

# ==================== CLASSES ====================

class Patient:
    """Class representing a patient with encapsulation"""
    
    def __init__(self, cin, name, surname, gender, age):
        self.__cin = cin
        self.__name = name
        self.__surname = surname
        self.__gender = gender
        self.__age = age
    
    # Accessors
    def get_cin(self):
        return self.__cin
    
    def get_name(self):
        return self.__name
    
    def get_surname(self):
        return self.__surname
    
    def get_gender(self):
        return self.__gender
    
    def get_age(self):
        return self.__age
    
    def to_file_string(self):
        """Convert to semicolon-separated format"""
        return f"{self.__cin};{self.__name};{self.__surname};{self.__gender};{self.__age}\n"
    
    def __str__(self):
        return f"CIN: {self.__cin}, Name: {self.__name} {self.__surname}, Gender: {self.__gender}, Age: {self.__age}"


# ==================== FILE FUNCTIONS ====================

def initialize_files():
    """Create files if they don't exist"""
    if not os.path.exists('patient.txt'):
        with open('patient.txt', 'w') as f:
            pass
    if not os.path.exists('rdv.txt'):
        with open('rdv.txt', 'w') as f:
            pass


# Task 1: Record patient from dictionary
def record_patient_from_dict(d_patient):
    """Record a patient using dictionary"""
    try:
        file = open('patient.txt', 'a')
        line = f"{d_patient['cin']};{d_patient['name']};{d_patient['surname']};{d_patient['gender']};{d_patient['age']}\n"
        file.write(line)
        file.close()
        print("Patient recorded successfully!")
    except Exception as e:
        print(f"Error: {e}")


# Task 2: Add a patient
def add_patient():
    """Add a new patient"""
    print("\n--- Add Patient ---")
    cin = input("CIN: ")
    name = input("Name: ")
    surname = input("Surname: ")
    gender = input("Gender (Male/Female): ")
    age = input("Age: ")
    
    patient = Patient(cin, name, surname, gender, age)
    
    file = open('patient.txt', 'a')
    file.write(patient.to_file_string())
    file.close()
    print("Patient added!")


# Task 3: Delete a patient
def delete_patient():
    """Delete a patient from file"""
    print("\n--- Delete Patient ---")
    cin = input("Enter CIN to delete: ")
    
    # Read all lines
    file = open('patient.txt', 'r')
    lines = file.readlines()
    file.close()
    
    # Write back all except the one to delete
    file = open('patient.txt', 'w')
    found = False
    for line in lines:
        if line.strip():
            parts = line.split(';')
            if parts[0] != cin:
                file.write(line)
            else:
                found = True
    file.close()
    
    if found:
        print("Patient deleted!")
    else:
        print("Patient not found!")


# Task 4: Add an appointment
def add_appointment():
    """Add an appointment"""
    print("\n--- Add Appointment ---")
    cin = input("Patient CIN: ")
    day = input("Day: ")
    month = input("Month: ")
    year = input("Year: ")
    hour = input("Hour: ")
    minute = input("Minute: ")
    
    file = open('rdv.txt', 'a')
    file.write(f"{cin};{day};{month};{year};{hour};{minute}\n")
    file.close()
    print("Appointment added!")


# Task 5: Cancel an appointment
def cancel_appointment():
    """Cancel an appointment"""
    print("\n--- Cancel Appointment ---")
    cin = input("Patient CIN: ")
    
    # Read and show appointments
    file = open('rdv.txt', 'r')
    lines = file.readlines()
    file.close()
    
    appointments = []
    for line in lines:
        if line.strip():
            parts = line.split(';')
            if parts[0] == cin:
                appointments.append(line)
                print(f"{len(appointments)}. Date: {parts[1]}/{parts[2]}/{parts[3]} Time: {parts[4]}:{parts[5]}")
    
    if not appointments:
        print("No appointments found!")
        return
    
    choice = int(input("Enter number to cancel: "))
    if 1 <= choice <= len(appointments):
        to_remove = appointments[choice - 1]
        
        file = open('rdv.txt', 'w')
        for line in lines:
            if line != to_remove:
                file.write(line)
        file.close()
        print("Appointment cancelled!")


# Task 6: Modify an appointment
def modify_appointment():
    """Modify an appointment"""
    print("\n--- Modify Appointment ---")
    cin = input("Patient CIN: ")
    
    # Read and show appointments
    file = open('rdv.txt', 'r')
    lines = file.readlines()
    file.close()
    
    appointments = []
    indices = []
    for i, line in enumerate(lines):
        if line.strip():
            parts = line.split(';')
            if parts[0] == cin:
                appointments.append(line)
                indices.append(i)
                print(f"{len(appointments)}. Date: {parts[1]}/{parts[2]}/{parts[3]} Time: {parts[4]}:{parts[5]}")
    
    if not appointments:
        print("No appointments found!")
        return
    
    choice = int(input("Enter number to modify: "))
    if 1 <= choice <= len(appointments):
        print("\nNew details:")
        day = input("Day: ")
        month = input("Month: ")
        year = input("Year: ")
        hour = input("Hour: ")
        minute = input("Minute: ")
        
        line_index = indices[choice - 1]
        lines[line_index] = f"{cin};{day};{month};{year};{hour};{minute}\n"
        
        file = open('rdv.txt', 'w')
        file.writelines(lines)
        file.close()
        print("Appointment modified!")


# Task 7: Create a prescription
def create_prescription():
    """Create a prescription file"""
    print("\n--- Create Prescription ---")
    cin = input("Patient CIN: ")
    
    # Get patient info
    file = open('patient.txt', 'r')
    patient_data = None
    for line in file:
        if line.strip():
            parts = line.split(';')
            if parts[0] == cin:
                patient_data = parts
                break
    file.close()
    
    if not patient_data:
        print("Patient not found!")
        return
    
    # Get appointment
    file = open('rdv.txt', 'r')
    appointments = []
    for line in file:
        if line.strip():
            parts = line.split(';')
            if parts[0] == cin:
                appointments.append(parts)
                print(f"{len(appointments)}. Date: {parts[1]}/{parts[2]}/{parts[3]} Time: {parts[4]}:{parts[5]}")
    file.close()
    
    if not appointments:
        print("No appointments found!")
        return
    
    choice = int(input("Select appointment: "))
    apt = appointments[choice - 1]
    
    # Create prescription file
    filename = f"{patient_data[1]}_{patient_data[2]}_patient.txt"
    file = open(filename, 'w')
    file.write(f"{cin};{patient_data[1]};{patient_data[2]};{apt[1]}/{apt[2]}/{apt[3]};{apt[4]}:{apt[5]}\n")
    
    print("\nEnter medications (type 'done' to finish):")
    while True:
        med_name = input("Medication name: ")
        if med_name.lower() == 'done':
            break
        quantity = input("Quantity: ")
        duration = input("Duration (days): ")
        file.write(f"{med_name};{quantity};{duration}\n")
    
    file.close()
    print(f"Prescription saved: {filename}")
    
    # Add to history
    add_to_history(patient_data, apt, filename)


# Task 8: Add to patient history
def add_to_history(patient_data, apt, prescription_file):
    """Record patient history"""
    filename = f"historique_{patient_data[1]}_patient.txt"
    file = open(filename, 'a')
    file.write("\n" + "="*50 + "\n")
    file.write(f"Date: {apt[1]}/{apt[2]}/{apt[3]} at {apt[4]}:{apt[5]}\n")
    file.write(f"Patient: {patient_data[1]} {patient_data[2]} (CIN: {patient_data[0]})\n")
    file.write(f"Prescription: {prescription_file}\n")
    file.write("="*50 + "\n")
    file.close()
    print(f"History updated: {filename}")


# Task 9: Monthly statistics
def monthly_statistics():
    """Show monthly consultation statistics"""
    print("\n--- Monthly Statistics ---")
    
    try:
        file = open('rdv.txt', 'r')
        lines = file.readlines()
        file.close()
    except:
        print("No appointments found!")
        return
    
    # Count by month
    months = {}
    for line in lines:
        if line.strip():
            parts = line.split(';')
            month_key = f"{parts[3]}-{parts[2]}"
            if month_key in months:
                months[month_key] += 1
            else:
                months[month_key] = 1
    
    print("\nMonth\t\tConsultations")
    print("-" * 30)
    for month, count in sorted(months.items()):
        print(f"{month}\t\t{count}")


# Task 10: Yearly statistics
def yearly_statistics():
    """Show yearly consultation statistics"""
    print("\n--- Yearly Statistics ---")
    
    try:
        file = open('rdv.txt', 'r')
        lines = file.readlines()
        file.close()
    except:
        print("No appointments found!")
        return
    
    # Count by year
    years = {}
    for line in lines:
        if line.strip():
            parts = line.split(';')
            year = parts[3]
            if year in years:
                years[year] += 1
            else:
                years[year] = 1
    
    print("\nYear\tConsultations")
    print("-" * 30)
    for year, count in sorted(years.items()):
        print(f"{year}\t{count}")


def display_all_patients():
    """Display all patients"""
    print("\n--- All Patients ---")
    try:
        file = open('patient.txt', 'r')
        for line in file:
            if line.strip():
                parts = line.strip().split(';')
                print(f"CIN: {parts[0]}, Name: {parts[1]} {parts[2]}, Gender: {parts[3]}, Age: {parts[4]}")
        file.close()
    except:
        print("No patients found!")


def display_all_appointments():
    """Display all appointments"""
    print("\n--- All Appointments ---")
    try:
        file = open('rdv.txt', 'r')
        for line in file:
            if line.strip():
                parts = line.split(';')
                print(f"CIN: {parts[0]}, Date: {parts[1]}/{parts[2]}/{parts[3]}, Time: {parts[4]}:{parts[5]}")
        file.close()
    except:
        print("No appointments found!")


# ==================== MAIN PROGRAM ====================

def main():
    """Main menu program"""
    initialize_files()
    
    while True:
        print("\n" + "="*40)
        print("MEDICAL CLINIC MANAGEMENT")
        print("="*40)
        print("1. Add patient")
        print("2. Delete patient")
        print("3. Add appointment")
        print("4. Cancel appointment")
        print("5. Modify appointment")
        print("6. Create prescription")
        print("7. Monthly statistics")
        print("8. Yearly statistics")
        print("9. Display all patients")
        print("10. Display all appointments")
        print("0. Exit")
        print("="*40)
        
        choice = input("Choice: ")
        
        if choice == '1':
            add_patient()
        elif choice == '2':
            delete_patient()
        elif choice == '3':
            add_appointment()
        elif choice == '4':
            cancel_appointment()
        elif choice == '5':
            modify_appointment()
        elif choice == '6':
            create_prescription()
        elif choice == '7':
            monthly_statistics()
        elif choice == '8':
            yearly_statistics()
        elif choice == '9':
            display_all_patients()
        elif choice == '10':
            display_all_appointments()
        elif choice == '0':
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")
        
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()