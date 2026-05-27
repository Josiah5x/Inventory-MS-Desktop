from PyQt5.QtWidgets import QApplication, QComboBox

# Your data set of tuples
data_set = {
    (1, 'Gomak Technical', '1234', 'Spare Parts Supplier', 'Local', '', 'Abuja', 'Wuse Zone 2', '090584786328', '070556853255'), 
    (2, 'Ceejay Electrical', '1234', 'General Supplier', 'International', '', 'Abuja', 'Wuse Zone 2', '090584786328', '070556853255')
}

def on_selection_changed():
    # Prints the unique ID (e.g., 1 or 2)
    selected_id = combo.currentData()
    print(f"Selected Key/ID: {selected_id}")

app = QApplication([])
combo = QComboBox()

# Loop through the set of tuples
for row in data_set:
    company_id = row[0]    # Index 0: 1, 2
    company_name = row[1]  # Index 1: 'Gomak Technical', 'Ceejay Electrical'
    
    # Display the name, store the ID
    combo.addItem(company_name, company_id)

# Connect the signal to print the ID on selection
combo.currentIndexChanged.connect(on_selection_changed)

combo.show()
app.exec()
