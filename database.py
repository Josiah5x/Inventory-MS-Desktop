import sqlite3

# Connect to SQLite database
conn = sqlite3.connect("wizardcloud_erp.db")
cursor = conn.cursor()

# Enable foreign keys
cursor.execute("PRAGMA foreign_keys = ON")



cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    id integer NOT NULL PRIMARY KEY AUTOINCREMENT,
    product_code varchar(50),
    product_name varchar(255),
    secondary_name varchar(255),
    description TEXT,
    type varchar(20),
    vat_category varchar(50),
    unit varchar(20),
    selling_price decimal,
    selling_currency varchar(10)
)
""")


cursor.execute("""
CREATE TABLE IF NOT EXISTS stock (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_id INTEGER NOT NULL,
    warehouse_id INTEGER NOT NULL,
    quantity REAL DEFAULT 0,
    batch_no TEXT,
    expiry_date DATE,
    FOREIGN KEY (product_id) REFERENCES products(id),
    FOREIGN KEY (warehouse_id) REFERENCES warehouses(id)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS stock_transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_id INTEGER,
    warehouse_id INTEGER,
    transaction_type TEXT,
    quantity REAL,
    reference_no TEXT,
    transaction_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (product_id) REFERENCES products(id)
)
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS "invoice" (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        invoice_code TEXT,
        invoice_year TEXT,
        invoice_number TEXT UNIQUE, -- Added UNIQUE to prevent duplicate invoice logging
        doc_date TEXT NOT NULL,      -- Crucial financial compliance field
        supplier TEXT NOT NULL,      -- Crucial financial compliance field
        address TEXT,
        project TEXT,
        currency TEXT,
        credit_facility TEXT,
        invoice_status TEXT,

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS "invoiceitems" (
        id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
        invoice_id INTEGER NOT NULL,
        product_id INTEGER NOT NULL,
        description TEXT,
        warehouse TEXT,
        quantity REAL NOT NULL DEFAULT 0.0,
        unit TEXT,
        unit_price REAL NOT NULL DEFAULT 0.0,
        discount_percentage REAL NOT NULL DEFAULT 0.0,
        vat_percentage REAL NOT NULL DEFAULT 0.0,
        amount REAL NOT NULL DEFAULT 0.0,
        discount REAL NOT NULL DEFAULT 0.0,
        net_amount REAL NOT NULL DEFAULT 0.0,
        
        FOREIGN KEY (invoice_id) REFERENCES invoice(id) ON DELETE CASCADE,
        FOREIGN KEY (product_id) REFERENCES products(id)
    );
""")

# =========================
# SALES MODULE
# =========================

cursor.execute("""
CREATE TABLE IF NOT EXISTS sales_invoices (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    invoice_no TEXT UNIQUE,
    customer_id INTEGER,
    invoice_date DATE,
    total_amount REAL DEFAULT 0,
    paid_amount REAL DEFAULT 0,
    status TEXT DEFAULT 'pending',
    FOREIGN KEY (customer_id) REFERENCES customers(id)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS sales_invoice_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    invoice_id INTEGER,
    product_id INTEGER,
    qty REAL DEFAULT 0,
    price REAL DEFAULT 0,
    subtotal REAL DEFAULT 0,
    FOREIGN KEY (invoice_id) REFERENCES sales_invoices(id),
    FOREIGN KEY (product_id) REFERENCES products(id)
)
""")

# =========================
# PURCHASE MODULE
# =========================

cursor.execute("""
    CREATE TABLE IF NOT EXISTS supplier (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        code TEXT,
        category TEXT,
        type TEXT,
        notes TEXT,
        place TEXT,
        address TEXT,
        mobile TEXT,
        phone TEXT
    )
    """)

cursor.execute("""
CREATE TABLE IF NOT EXISTS purchase_invoices (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    invoice_no TEXT UNIQUE,
    supplier_id INTEGER,
    invoice_date DATE,
    total_amount REAL DEFAULT 0,
    status TEXT DEFAULT 'pending',
    FOREIGN KEY (supplier_id) REFERENCES suppliers(id)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS purchase_invoice_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    purchase_invoice_id INTEGER,
    product_id INTEGER,
    qty REAL DEFAULT 0,
    cost REAL DEFAULT 0,
    subtotal REAL DEFAULT 0,
    FOREIGN KEY (purchase_invoice_id) REFERENCES purchase_invoices(id),
    FOREIGN KEY (product_id) REFERENCES products(id)
)
""")



# =========================
# CREATE INDEXES
# =========================

cursor.execute("CREATE INDEX IF NOT EXISTS idx_sales_invoice_no ON sales_invoices(invoice_no)")
cursor.execute("CREATE INDEX IF NOT EXISTS idx_purchase_invoice_no ON purchase_invoices(invoice_no)")


# =========================
# COMMIT & CLOSE
# =========================

conn.commit()
conn.close()

print("WizardCloud ERP SQLite database created successfully.")