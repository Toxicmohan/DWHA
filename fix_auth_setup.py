"""
Quick fix script to create users table and default users
"""
import mysql.connector
import bcrypt
from config import DB_CONFIG

def hash_password(password):
    """Hash a password using bcrypt"""
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')

def create_users_table():
    """Create users table if it doesn't exist"""
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()
        
        # Create users table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                user_id INT AUTO_INCREMENT PRIMARY KEY,
                username VARCHAR(50) UNIQUE NOT NULL,
                email VARCHAR(100) UNIQUE NOT NULL,
                password_hash VARCHAR(255) NOT NULL,
                role ENUM('admin', 'analyst', 'doctor') NOT NULL DEFAULT 'analyst',
                full_name VARCHAR(100),
                is_active BOOLEAN DEFAULT TRUE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                last_login TIMESTAMP NULL,
                INDEX idx_username (username),
                INDEX idx_email (email),
                INDEX idx_role (role)
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
        """)
        
        conn.commit()
        cursor.close()
        conn.close()
        print("✓ Users table created/verified")
        return True
    except Exception as e:
        print(f"✗ Error creating users table: {e}")
        return False

def create_default_users():
    """Create default users with hashed passwords"""
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()
        
        # Default password for all users: admin123
        default_password = 'admin123'
        password_hash = hash_password(default_password)
        
        users = [
            ('admin', 'admin@healthcare.com', password_hash, 'admin', 'System Administrator'),
            ('analyst1', 'analyst@healthcare.com', password_hash, 'analyst', 'Data Analyst'),
            ('doctor1', 'doctor@healthcare.com', password_hash, 'doctor', 'Dr. John Doe')
        ]
        
        print("Creating default users...")
        for username, email, pwd_hash, role, full_name in users:
            try:
                cursor.execute("""
                    INSERT INTO users (username, email, password_hash, role, full_name, is_active)
                    VALUES (%s, %s, %s, %s, %s, TRUE)
                    ON DUPLICATE KEY UPDATE
                        password_hash = VALUES(password_hash),
                        role = VALUES(role),
                        full_name = VALUES(full_name),
                        is_active = TRUE
                """, (username, email, pwd_hash, role, full_name))
                print(f"✓ Created/Updated user: {username} ({role})")
            except Exception as e:
                print(f"✗ Error creating user {username}: {e}")
        
        conn.commit()
        cursor.close()
        conn.close()
        print("\n✅ Default users created successfully!")
        print("\nLogin Credentials:")
        print("  Admin:   admin / admin123")
        print("  Analyst: analyst1 / admin123")
        print("  Doctor:  doctor1 / admin123")
        return True
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == '__main__':
    print("=" * 60)
    print("Fixing Authentication Setup")
    print("=" * 60)
    print()
    
    if create_users_table():
        create_default_users()
    else:
        print("Failed to create users table. Please check database connection.")




