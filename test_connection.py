"""Quick test script to verify database connection and data"""
import mysql.connector
import sys

DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'healthcare_analytics'
}

try:
    print("Testing database connection...")
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor(dictionary=True)
    
    print("\n[OK] Database connected successfully!")
    
    # Check tables
    cursor.execute("SHOW TABLES")
    tables = [row[f'Tables_in_{DB_CONFIG["database"]}'] for row in cursor.fetchall()]
    print(f"\n[OK] Found {len(tables)} tables")
    
    # Check data counts
    print("\nData counts:")
    cursor.execute("SELECT COUNT(*) as count FROM patients")
    patients = cursor.fetchone()['count']
    print(f"  Patients: {patients}")
    
    cursor.execute("SELECT COUNT(*) as count FROM hospitals")
    hospitals = cursor.fetchone()['count']
    print(f"  Hospitals: {hospitals}")
    
    cursor.execute("SELECT COUNT(*) as count FROM doctors")
    doctors = cursor.fetchone()['count']
    print(f"  Doctors: {doctors}")
    
    cursor.execute("SELECT COUNT(*) as count FROM patient_visits")
    visits = cursor.fetchone()['count']
    print(f"  Visits: {visits}")
    
    cursor.execute("SELECT COUNT(*) as count FROM diseases")
    diseases = cursor.fetchone()['count']
    print(f"  Diseases: {diseases}")
    
    cursor.execute("SELECT COUNT(*) as count FROM users")
    users = cursor.fetchone()['count']
    print(f"  Users: {users}")
    
    if patients > 0 and visits > 0:
        print("\n[OK] Database has data - ready to use!")
    else:
        print("\n[WARN] Database is empty - run database/init_data.py to populate")
    
    cursor.close()
    conn.close()
    
    print("\n" + "="*50)
    print("Application Status:")
    print("="*50)
    print("[OK] Database: Connected")
    print("[OK] Data: Available" if patients > 0 else "[WARN] Data: Empty")
    print("[OK] Users: Created" if users > 0 else "[WARN] Users: Not created")
    print("\nTo start the application:")
    print("  python app.py")
    print("\nThen open: http://localhost:5000")
    print("\nLogin credentials:")
    print("  Admin:   admin / admin123")
    print("  Analyst: analyst1 / admin123")
    print("  Doctor:  doctor1 / admin123")
    
except mysql.connector.Error as e:
    print(f"\n[ERROR] Database connection failed: {e}")
    print("\nPlease ensure:")
    print("  1. MySQL/XAMPP is running")
    print("  2. Database 'healthcare_analytics' exists")
    print("  3. Credentials in config.py are correct")
    sys.exit(1)
except Exception as e:
    print(f"\n[ERROR] Error: {e}")
    sys.exit(1)

