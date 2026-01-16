"""
Upload Real Face Photo and Extract Embeddings
This script extracts real face embeddings from your photo using DeepFace.
"""

import sqlite3
import json
import numpy as np
from datetime import datetime
import os
from pathlib import Path

# Try to import DeepFace
try:
    from deepface import DeepFace
    DEEPFACE_AVAILABLE = True
except ImportError:
    DEEPFACE_AVAILABLE = False
    print("Warning: DeepFace not available. Install with: pip install deepface")

DB_PATH = os.path.join(os.path.dirname(__file__), 'instance', 'campus_security.db')

def extract_face_embedding(image_path, model_name='Facenet512'):
    """
    Extract face embedding from an image using DeepFace.
    
    Args:
        image_path: Path to the image file
        model_name: Model to use (Facenet512, VGG-Face, ArcFace, etc.)
    
    Returns:
        Normalized embedding as a list, or None if failed
    """
    if not DEEPFACE_AVAILABLE:
        print("ERROR: DeepFace is not installed!")
        print("Install with: pip install deepface")
        return None
    
    try:
        print(f"\nExtracting face embedding from: {image_path}")
        print(f"Using model: {model_name}")
        print("This may take a moment on first run (downloading model)...")
        
        # Extract embedding
        embedding_objs = DeepFace.represent(
            img_path=image_path,
            model_name=model_name,
            enforce_detection=True,
            detector_backend='opencv'
        )
        
        # Get the first face embedding
        if embedding_objs and len(embedding_objs) > 0:
            embedding = np.array(embedding_objs[0]['embedding'], dtype=np.float32)
            
            # Normalize to unit vector
            embedding = embedding / np.linalg.norm(embedding)
            
            print(f"SUCCESS! Extracted {len(embedding)}-dimensional embedding")
            return embedding.tolist()
        else:
            print("ERROR: No face detected in the image!")
            return None
            
    except Exception as e:
        print(f"ERROR extracting face: {e}")
        return None

def update_entity_face(name, image_path, entity_type='student', email=None):
    """
    Update or create entity with real face embedding from photo.
    
    Args:
        name: Person's name
        image_path: Path to photo file
        entity_type: Type of entity (student/staff/faculty/visitor)
        email: Email address (optional)
    
    Returns:
        True if successful, False otherwise
    """
    # Check if image exists
    if not os.path.exists(image_path):
        print(f"ERROR: Image file not found: {image_path}")
        return False
    
    # Extract face embedding
    embedding = extract_face_embedding(image_path)
    if embedding is None:
        return False
    
    # Connect to database
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        # Check if entity exists
        cursor.execute("SELECT id, entity_id FROM entities WHERE name = ?", (name,))
        existing = cursor.fetchone()
        
        face_id = f"FACE_{name.replace(' ', '_').upper()}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
        
        if existing:
            entity_db_id = existing[0]
            entity_id_str = existing[1]
            
            print(f"\nUpdating existing entity: {entity_id_str}")
            
            # Check if face embedding already exists
            cursor.execute("SELECT id FROM face_embeddings WHERE entity_id = ?", (entity_db_id,))
            face_exists = cursor.fetchone()
            
            if face_exists:
                # Update existing face
                print(f"Updating face embedding...")
                cursor.execute("""
                    UPDATE face_embeddings 
                    SET embedding = ?, face_id = ?
                    WHERE entity_id = ?
                """, (json.dumps(embedding), face_id, entity_db_id))
            else:
                # Insert new face
                print(f"Adding face embedding...")
                cursor.execute("""
                    INSERT INTO face_embeddings (face_id, entity_id, embedding)
                    VALUES (?, ?, ?)
                """, (face_id, entity_db_id, json.dumps(embedding)))
            
            # Update entity face_id
            cursor.execute("UPDATE entities SET face_id = ? WHERE id = ?", (face_id, entity_db_id))
            
        else:
            # Create new entity
            # Get next entity ID
            prefix_map = {'student': 'S', 'staff': 'ST', 'faculty': 'F', 'visitor': 'V'}
            prefix = prefix_map.get(entity_type, 'S')
            
            cursor.execute(f"SELECT entity_id FROM entities WHERE entity_id LIKE '{prefix}%' ORDER BY entity_id DESC LIMIT 1")
            result = cursor.fetchone()
            
            if result:
                last_num = int(''.join(filter(str.isdigit, result[0])))
                next_num = last_num + 1
            else:
                next_num = 100000
            
            entity_id_str = f"{prefix}{next_num}"
            
            print(f"\nCreating new entity: {entity_id_str}")
            
            # Insert entity
            cursor.execute("""
                INSERT INTO entities (entity_id, name, entity_type, email, face_id, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (entity_id_str, name, entity_type, email, face_id, datetime.now(), datetime.now()))
            
            entity_db_id = cursor.lastrowid
            
            # Insert face embedding
            cursor.execute("""
                INSERT INTO face_embeddings (face_id, entity_id, embedding)
                VALUES (?, ?, ?)
            """, (face_id, entity_db_id, json.dumps(embedding)))
        
        conn.commit()
        
        # Verify
        cursor.execute("""
            SELECT e.entity_id, e.name, e.entity_type, e.email, f.face_id,
                   LENGTH(f.embedding) as embedding_size
            FROM entities e
            LEFT JOIN face_embeddings f ON e.id = f.entity_id
            WHERE e.id = ?
        """, (entity_db_id,))
        
        result = cursor.fetchone()
        
        print("\n" + "=" * 70)
        print("SUCCESS! Face uploaded and processed")
        print("=" * 70)
        print(f"Entity ID:        {result[0]}")
        print(f"Name:             {result[1]}")
        print(f"Type:             {result[2]}")
        print(f"Email:            {result[3] or 'N/A'}")
        print(f"Face ID:          {result[4]}")
        print(f"Embedding Size:   {result[5]} characters")
        print(f"Embedding Dims:   {len(embedding)} dimensions")
        print("=" * 70)
        print("\nYour REAL face is now in the system!")
        print("Test it at: http://localhost:5000/Facial-recognition.html")
        print("=" * 70)
        
        conn.close()
        return True
        
    except Exception as e:
        print(f"ERROR: Database error: {e}")
        if conn:
            conn.rollback()
            conn.close()
        return False

def main():
    """Main interactive menu."""
    
    print("=" * 70)
    print("UPLOAD YOUR REAL FACE PHOTO")
    print("=" * 70)
    
    if not DEEPFACE_AVAILABLE:
        print("\nERROR: DeepFace is not installed!")
        print("Please run: pip install deepface")
        return
    
    print("\nThis will extract face features from your photo and add them to the system.")
    print("\nSupported formats: JPG, PNG, JPEG")
    print("Tips: Use a clear, front-facing photo with good lighting")
    
    # Get user input
    name = input("\nYour Full Name: ").strip()
    if not name:
        print("ERROR: Name is required!")
        return
    
    print("\nSelect your role:")
    print("1. Student")
    print("2. Staff")
    print("3. Faculty")
    print("4. Visitor")
    role_choice = input("Enter choice (1-4): ").strip()
    
    role_map = {'1': 'student', '2': 'staff', '3': 'faculty', '4': 'visitor'}
    entity_type = role_map.get(role_choice, 'student')
    
    email = input("Email (optional): ").strip() or None
    
    # Get image path
    print("\nEnter the path to your photo:")
    print("Examples:")
    print("  C:\\Users\\naman shukla\\Pictures\\my_photo.jpg")
    print("  C:\\Downloads\\face.png")
    print("  Or drag and drop the file here")
    
    image_path = input("\nImage path: ").strip().strip('"')
    
    if not image_path:
        print("ERROR: Image path is required!")
        return
    
    # Process the image
    success = update_entity_face(name, image_path, entity_type, email)
    
    if success:
        print("\n" + "=" * 70)
        print("NEXT STEPS:")
        print("=" * 70)
        print("1. Go to: http://localhost:5000/Facial-recognition.html")
        print("2. Upload another photo of yourself")
        print("3. The system will recognize you and show your details!")
        print("=" * 70)

if __name__ == '__main__':
    main()
