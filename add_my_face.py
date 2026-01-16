"""
Add Your Face to Campus Security System
This script helps you add yourself as an entity with facial recognition.
"""

import sqlite3
import json
import numpy as np
from datetime import datetime
import os

# Database path
DB_PATH = os.path.join(os.path.dirname(__file__), 'instance', 'campus_security.db')

def generate_face_embedding_from_image(image_path):
    """
    Generate a 512-dimensional face embedding from an image.
    
    For now, this generates a random embedding. In production, you would use:
    - DeepFace library
    - FaceNet model
    - ArcFace model
    - Or OpenCV with a pre-trained face recognition model
    
    Args:
        image_path: Path to your photo file
    
    Returns:
        512-dimensional normalized embedding as a list
    """
    print(f"\n⚠️  NOTE: Currently using random embeddings for demonstration.")
    print(f"    For real face recognition, you need to:")
    print(f"    1. Install DeepFace: pip install deepface")
    print(f"    2. Or use a trained model to extract face features from your photo")
    
    # Generate random embedding (for demo purposes)
    embedding = np.random.randn(512).astype(np.float32)
    # Normalize to unit vector
    embedding = embedding / np.linalg.norm(embedding)
    
    return embedding.tolist()

def get_next_entity_id(cursor, entity_type):
    """Get the next available entity ID for the given type."""
    prefix_map = {
        'student': 'S',
        'staff': 'ST',
        'faculty': 'F',
        'visitor': 'V'
    }
    
    prefix = prefix_map.get(entity_type, 'E')
    
    # Get the highest existing ID
    cursor.execute(
        "SELECT entity_id FROM entities WHERE entity_id LIKE ? ORDER BY entity_id DESC LIMIT 1",
        (f"{prefix}%",)
    )
    result = cursor.fetchone()
    
    if result:
        # Extract number from existing ID
        existing_id = result[0]
        number = int(''.join(filter(str.isdigit, existing_id)))
        next_number = number + 1
    else:
        next_number = 100000
    
    return f"{prefix}{next_number}"

def add_your_face():
    """Interactive script to add your face to the system."""
    
    print("=" * 70)
    print("🎯 ADD YOUR FACE TO CAMPUS SECURITY SYSTEM")
    print("=" * 70)
    
    # Collect your information
    print("\n📝 Please provide your information:\n")
    
    name = input("Your Full Name: ").strip()
    if not name:
        print("❌ Name is required!")
        return
    
    print("\nSelect your role:")
    print("1. Student")
    print("2. Staff")
    print("3. Faculty")
    print("4. Visitor")
    role_choice = input("Enter choice (1-4): ").strip()
    
    role_map = {
        '1': 'student',
        '2': 'staff',
        '3': 'faculty',
        '4': 'visitor'
    }
    
    entity_type = role_map.get(role_choice, 'student')
    
    email = input("Email (optional): ").strip() or None
    card_id = input("Card ID (optional): ").strip() or None
    
    # Ask about photo
    print("\n📸 Face Photo:")
    print("1. I have a photo file (jpg/png)")
    print("2. Use camera to capture (not implemented yet)")
    print("3. Generate random embedding for testing")
    
    photo_choice = input("Enter choice (1-3): ").strip()
    
    embedding = None
    face_id = None
    
    if photo_choice == '1':
        image_path = input("Enter path to your photo: ").strip()
        if os.path.exists(image_path):
            print(f"\n🔍 Processing image: {image_path}")
            embedding = generate_face_embedding_from_image(image_path)
            face_id = f"FACE_{name.replace(' ', '_').upper()}_{datetime.now().strftime('%Y%m%d')}.jpg"
        else:
            print(f"❌ File not found: {image_path}")
            print("   Using random embedding instead...")
            embedding = generate_face_embedding_from_image(None)
            face_id = f"FACE_{name.replace(' ', '_').upper()}_{datetime.now().strftime('%Y%m%d')}.jpg"
    else:
        print("\n🎲 Generating random embedding for testing...")
        embedding = generate_face_embedding_from_image(None)
        face_id = f"FACE_{name.replace(' ', '_').upper()}_{datetime.now().strftime('%Y%m%d')}.jpg"
    
    # Connect to database
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        # Generate entity_id
        entity_id_str = get_next_entity_id(cursor, entity_type)
        
        print(f"\n✅ Your Details:")
        print(f"   Name: {name}")
        print(f"   Entity ID: {entity_id_str}")
        print(f"   Type: {entity_type}")
        print(f"   Email: {email or 'N/A'}")
        print(f"   Card ID: {card_id or 'N/A'}")
        print(f"   Face ID: {face_id}")
        
        confirm = input("\n❓ Add this to the system? (yes/no): ").strip().lower()
        
        if confirm not in ['yes', 'y']:
            print("❌ Cancelled.")
            conn.close()
            return
        
        # Insert entity
        cursor.execute("""
            INSERT INTO entities (entity_id, name, entity_type, email, card_id, face_id, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            entity_id_str,
            name,
            entity_type,
            email,
            card_id,
            face_id,
            datetime.now(),
            datetime.now()
        ))
        
        entity_db_id = cursor.lastrowid
        
        # Insert face embedding
        embedding_json = json.dumps(embedding)
        
        cursor.execute("""
            INSERT INTO face_embeddings (face_id, entity_id, embedding)
            VALUES (?, ?, ?)
        """, (face_id, entity_db_id, embedding_json))
        
        conn.commit()
        
        print("\n" + "=" * 70)
        print("✅ SUCCESS! Your face has been added to the system!")
        print("=" * 70)
        print(f"\n📋 Your Entity ID: {entity_id_str}")
        print(f"🎭 Face ID: {face_id}")
        print(f"\n🔍 You can now:")
        print(f"   1. Search for '{name}' in the facial recognition page")
        print(f"   2. Upload your photo for recognition")
        print(f"   3. Use entity ID '{entity_id_str}' to track your activities")
        print(f"\n🌐 Test it at: http://localhost:5000/Facial-recognition.html")
        print("=" * 70)
        
        # Show verification
        cursor.execute("""
            SELECT e.entity_id, e.name, e.entity_type, e.email, f.face_id
            FROM entities e
            LEFT JOIN face_embeddings f ON e.id = f.entity_id
            WHERE e.id = ?
        """, (entity_db_id,))
        
        result = cursor.fetchone()
        print(f"\n✓ Verified in database:")
        print(f"  Entity ID: {result[0]}")
        print(f"  Name: {result[1]}")
        print(f"  Type: {result[2]}")
        print(f"  Email: {result[3] or 'N/A'}")
        print(f"  Face ID: {result[4]}")
        
        conn.close()
        
    except sqlite3.Error as e:
        print(f"\n❌ Database error: {e}")
        if conn:
            conn.rollback()
            conn.close()
    except Exception as e:
        print(f"\n❌ Error: {e}")
        if conn:
            conn.rollback()
            conn.close()

def view_my_details():
    """View your details in the system."""
    
    print("=" * 70)
    print("🔍 SEARCH FOR YOUR DETAILS")
    print("=" * 70)
    
    search_term = input("\nEnter your name or entity ID: ").strip()
    
    if not search_term:
        print("❌ Search term is required!")
        return
    
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT e.entity_id, e.name, e.entity_type, e.email, e.card_id, e.face_id, f.face_id
            FROM entities e
            LEFT JOIN face_embeddings f ON e.id = f.entity_id
            WHERE e.name LIKE ? OR e.entity_id LIKE ?
            ORDER BY e.name
            LIMIT 10
        """, (f"%{search_term}%", f"%{search_term}%"))
        
        results = cursor.fetchall()
        
        if not results:
            print(f"\n❌ No results found for '{search_term}'")
        else:
            print(f"\n✅ Found {len(results)} result(s):\n")
            for i, row in enumerate(results, 1):
                print(f"  {i}. {row[1]} ({row[0]})")
                print(f"     Type: {row[2]}")
                print(f"     Email: {row[3] or 'N/A'}")
                print(f"     Card ID: {row[4] or 'N/A'}")
                print(f"     Face ID: {row[6] or 'No face data'}")
                print()
        
        conn.close()
        
    except Exception as e:
        print(f"❌ Error: {e}")

def main():
    """Main menu."""
    
    while True:
        print("\n" + "=" * 70)
        print("🎯 ADD YOUR FACE - MAIN MENU")
        print("=" * 70)
        print("\n1. Add My Face to System")
        print("2. View My Details")
        print("3. Exit")
        print("=" * 70)
        
        choice = input("\nEnter choice (1-3): ").strip()
        
        if choice == '1':
            add_your_face()
        elif choice == '2':
            view_my_details()
        elif choice == '3':
            print("\n👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please enter 1-3.")

if __name__ == '__main__':
    main()
