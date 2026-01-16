"""
Face Data Management Tool
Accurately add, update, and manage facial recognition data
"""

import sqlite3
import json
import numpy as np
from pathlib import Path
import base64
from PIL import Image
import io

DB_PATH = 'instance/campus_security.db'

class FaceDataManager:
    def __init__(self, db_path=DB_PATH):
        self.db_path = db_path
        
    def get_connection(self):
        """Get database connection"""
        return sqlite3.connect(self.db_path)
    
    def get_face_stats(self):
        """Get statistics about face data"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        stats = {}
        
        # Total faces
        cursor.execute("SELECT COUNT(*) FROM face_embeddings")
        stats['total_faces'] = cursor.fetchone()[0]
        
        # Faces with entity linkage
        cursor.execute("SELECT COUNT(*) FROM face_embeddings WHERE entity_id IS NOT NULL")
        stats['linked_faces'] = cursor.fetchone()[0]
        
        # Faces without entity linkage
        stats['unlinked_faces'] = stats['total_faces'] - stats['linked_faces']
        
        # Faces with embeddings
        cursor.execute("SELECT COUNT(*) FROM face_embeddings WHERE embedding IS NOT NULL")
        stats['faces_with_embeddings'] = cursor.fetchone()[0]
        
        # Faces by entity type
        cursor.execute("""
            SELECT e.entity_type, COUNT(fe.id)
            FROM face_embeddings fe
            JOIN entities e ON fe.entity_id = e.id
            GROUP BY e.entity_type
        """)
        stats['by_entity_type'] = dict(cursor.fetchall())
        
        conn.close()
        return stats
    
    def validate_embedding(self, embedding, expected_dim=512):
        """Validate face embedding"""
        if not isinstance(embedding, (list, np.ndarray)):
            return False, "Embedding must be a list or numpy array"
        
        if len(embedding) != expected_dim:
            return False, f"Embedding must have {expected_dim} dimensions, got {len(embedding)}"
        
        # Check if all values are numbers
        try:
            arr = np.array(embedding, dtype=np.float32)
            if np.any(np.isnan(arr)) or np.any(np.isinf(arr)):
                return False, "Embedding contains NaN or Inf values"
        except:
            return False, "Embedding contains non-numeric values"
        
        return True, "Valid"
    
    def generate_face_id(self, prefix="F"):
        """Generate unique face ID"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT MAX(CAST(SUBSTR(face_id, 2, 6) AS INTEGER)) FROM face_embeddings WHERE face_id LIKE 'F%'")
        result = cursor.fetchone()[0]
        
        if result:
            next_num = result + 1
        else:
            next_num = 100000
        
        conn.close()
        return f"{prefix}{next_num}.jpg"
    
    def add_face(self, entity_id, embedding, face_id=None, image_path=None):
        """Add new face data with validation"""
        # Validate embedding
        is_valid, message = self.validate_embedding(embedding)
        if not is_valid:
            return False, message
        
        # Generate face_id if not provided
        if not face_id:
            face_id = self.generate_face_id()
        
        # Normalize embedding (L2 normalization)
        embedding_array = np.array(embedding, dtype=np.float32)
        norm = np.linalg.norm(embedding_array)
        if norm > 0:
            embedding_array = embedding_array / norm
        
        # Convert to JSON
        embedding_json = json.dumps(embedding_array.tolist())
        
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            # Verify entity exists
            cursor.execute("SELECT id, name FROM entities WHERE id = ?", (entity_id,))
            entity = cursor.fetchone()
            if not entity:
                return False, f"Entity ID {entity_id} not found"
            
            # Insert face embedding
            cursor.execute("""
                INSERT INTO face_embeddings (face_id, entity_id, embedding)
                VALUES (?, ?, ?)
            """, (face_id, entity_id, embedding_json))
            
            conn.commit()
            conn.close()
            
            return True, f"Successfully added face {face_id} for entity {entity[1]} (ID: {entity_id})"
        
        except sqlite3.IntegrityError as e:
            conn.close()
            return False, f"Face ID {face_id} already exists"
        except Exception as e:
            conn.close()
            return False, f"Error: {str(e)}"
    
    def update_face_embedding(self, face_id, new_embedding):
        """Update embedding for existing face"""
        # Validate embedding
        is_valid, message = self.validate_embedding(new_embedding)
        if not is_valid:
            return False, message
        
        # Normalize embedding
        embedding_array = np.array(new_embedding, dtype=np.float32)
        norm = np.linalg.norm(embedding_array)
        if norm > 0:
            embedding_array = embedding_array / norm
        
        embedding_json = json.dumps(embedding_array.tolist())
        
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute("""
                UPDATE face_embeddings
                SET embedding = ?
                WHERE face_id = ?
            """, (embedding_json, face_id))
            
            if cursor.rowcount == 0:
                conn.close()
                return False, f"Face ID {face_id} not found"
            
            conn.commit()
            conn.close()
            return True, f"Successfully updated embedding for {face_id}"
        
        except Exception as e:
            conn.close()
            return False, f"Error: {str(e)}"
    
    def link_face_to_entity(self, face_id, entity_id):
        """Link or update entity linkage for a face"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            # Verify entity exists
            cursor.execute("SELECT id, name FROM entities WHERE id = ?", (entity_id,))
            entity = cursor.fetchone()
            if not entity:
                conn.close()
                return False, f"Entity ID {entity_id} not found"
            
            # Update face linkage
            cursor.execute("""
                UPDATE face_embeddings
                SET entity_id = ?
                WHERE face_id = ?
            """, (entity_id, face_id))
            
            if cursor.rowcount == 0:
                conn.close()
                return False, f"Face ID {face_id} not found"
            
            conn.commit()
            conn.close()
            return True, f"Successfully linked {face_id} to entity {entity[1]} (ID: {entity_id})"
        
        except Exception as e:
            conn.close()
            return False, f"Error: {str(e)}"
    
    def get_face_details(self, face_id):
        """Get detailed information about a face"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT fe.face_id, fe.entity_id, fe.embedding,
                   e.name, e.entity_id as entity_code, e.entity_type, e.email
            FROM face_embeddings fe
            LEFT JOIN entities e ON fe.entity_id = e.id
            WHERE fe.face_id = ?
        """, (face_id,))
        
        result = cursor.fetchone()
        conn.close()
        
        if not result:
            return None
        
        embedding = json.loads(result[2]) if result[2] else None
        
        return {
            'face_id': result[0],
            'entity_id': result[1],
            'embedding_dimensions': len(embedding) if embedding else 0,
            'has_embedding': embedding is not None,
            'entity_name': result[3],
            'entity_code': result[4],
            'entity_type': result[5],
            'email': result[6]
        }
    
    def search_faces(self, query, limit=20):
        """Search faces by name, ID, or entity code"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT fe.face_id, fe.entity_id, e.name, e.entity_id as entity_code, e.entity_type
            FROM face_embeddings fe
            LEFT JOIN entities e ON fe.entity_id = e.id
            WHERE fe.face_id LIKE ? OR e.name LIKE ? OR e.entity_id LIKE ?
            ORDER BY e.name
            LIMIT ?
        """, (f'%{query}%', f'%{query}%', f'%{query}%', limit))
        
        results = cursor.fetchall()
        conn.close()
        
        faces = []
        for row in results:
            faces.append({
                'face_id': row[0],
                'entity_id': row[1],
                'entity_name': row[2] or 'Unknown',
                'entity_code': row[3] or 'N/A',
                'entity_type': row[4] or 'unknown'
            })
        
        return faces
    
    def generate_random_embedding(self, seed=None):
        """Generate a random 512-dimensional normalized embedding for testing"""
        if seed is not None:
            np.random.seed(seed)
        
        # Generate random vector
        embedding = np.random.randn(512).astype(np.float32)
        
        # L2 normalization
        norm = np.linalg.norm(embedding)
        if norm > 0:
            embedding = embedding / norm
        
        return embedding.tolist()
    
    def bulk_add_faces_for_entities(self, start_entity_id, end_entity_id, generate_random=True):
        """Add faces for a range of entities"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Get entities without faces
        cursor.execute("""
            SELECT e.id, e.name, e.entity_id
            FROM entities e
            LEFT JOIN face_embeddings fe ON e.id = fe.entity_id
            WHERE e.id BETWEEN ? AND ?
            AND fe.id IS NULL
        """, (start_entity_id, end_entity_id))
        
        entities = cursor.fetchall()
        conn.close()
        
        added = 0
        errors = []
        
        for entity in entities:
            entity_id, name, entity_code = entity
            
            if generate_random:
                embedding = self.generate_random_embedding(seed=entity_id)
            else:
                # Skip if not generating random embeddings
                continue
            
            success, message = self.add_face(entity_id, embedding)
            if success:
                added += 1
            else:
                errors.append(f"Entity {entity_id} ({name}): {message}")
        
        return added, len(errors), errors


def print_stats():
    """Print current face data statistics"""
    manager = FaceDataManager()
    stats = manager.get_face_stats()
    
    print("\n" + "="*60)
    print("FACE DATA STATISTICS")
    print("="*60)
    print(f"Total Faces:              {stats['total_faces']:,}")
    print(f"Linked to Entities:       {stats['linked_faces']:,}")
    print(f"Unlinked:                 {stats['unlinked_faces']:,}")
    print(f"With Embeddings:          {stats['faces_with_embeddings']:,}")
    print("\nBy Entity Type:")
    for entity_type, count in stats.get('by_entity_type', {}).items():
        print(f"  {entity_type:15} {count:,}")
    print("="*60 + "\n")


def interactive_menu():
    """Interactive menu for face data management"""
    manager = FaceDataManager()
    
    while True:
        print("\n" + "="*60)
        print("FACE DATA MANAGEMENT TOOL")
        print("="*60)
        print("1. View Statistics")
        print("2. Search Faces")
        print("3. Add New Face")
        print("4. Update Face Embedding")
        print("5. Link Face to Entity")
        print("6. View Face Details")
        print("7. Bulk Add Random Faces for Entities")
        print("8. Validate All Embeddings")
        print("9. Exit")
        print("="*60)
        
        choice = input("\nEnter choice (1-9): ").strip()
        
        if choice == '1':
            print_stats()
        
        elif choice == '2':
            query = input("Enter search query: ").strip()
            results = manager.search_faces(query)
            print(f"\nFound {len(results)} faces:")
            for face in results:
                print(f"  {face['face_id']:20} {face['entity_name']:30} ({face['entity_type']})")
        
        elif choice == '3':
            entity_id = int(input("Enter Entity ID: ").strip())
            use_random = input("Generate random embedding? (y/n): ").strip().lower() == 'y'
            
            if use_random:
                embedding = manager.generate_random_embedding(seed=entity_id)
                success, message = manager.add_face(entity_id, embedding)
                print(f"\n{message}")
            else:
                print("Please provide 512-dimensional embedding as comma-separated values:")
                embedding_str = input("Embedding: ").strip()
                try:
                    embedding = [float(x) for x in embedding_str.split(',')]
                    success, message = manager.add_face(entity_id, embedding)
                    print(f"\n{message}")
                except:
                    print("\nError: Invalid embedding format")
        
        elif choice == '4':
            face_id = input("Enter Face ID: ").strip()
            use_random = input("Generate random embedding? (y/n): ").strip().lower() == 'y'
            
            if use_random:
                details = manager.get_face_details(face_id)
                if details:
                    embedding = manager.generate_random_embedding(seed=details['entity_id'] or 0)
                    success, message = manager.update_face_embedding(face_id, embedding)
                    print(f"\n{message}")
                else:
                    print(f"\nFace ID {face_id} not found")
            else:
                print("Please provide 512-dimensional embedding as comma-separated values:")
                embedding_str = input("Embedding: ").strip()
                try:
                    embedding = [float(x) for x in embedding_str.split(',')]
                    success, message = manager.update_face_embedding(face_id, embedding)
                    print(f"\n{message}")
                except:
                    print("\nError: Invalid embedding format")
        
        elif choice == '5':
            face_id = input("Enter Face ID: ").strip()
            entity_id = int(input("Enter Entity ID: ").strip())
            success, message = manager.link_face_to_entity(face_id, entity_id)
            print(f"\n{message}")
        
        elif choice == '6':
            face_id = input("Enter Face ID: ").strip()
            details = manager.get_face_details(face_id)
            if details:
                print("\n" + "="*60)
                print(f"Face ID:               {details['face_id']}")
                print(f"Entity ID:             {details['entity_id']}")
                print(f"Entity Name:           {details['entity_name']}")
                print(f"Entity Code:           {details['entity_code']}")
                print(f"Entity Type:           {details['entity_type']}")
                print(f"Email:                 {details['email']}")
                print(f"Has Embedding:         {details['has_embedding']}")
                print(f"Embedding Dimensions:  {details['embedding_dimensions']}")
                print("="*60)
            else:
                print(f"\nFace ID {face_id} not found")
        
        elif choice == '7':
            start_id = int(input("Start Entity ID: ").strip())
            end_id = int(input("End Entity ID: ").strip())
            print(f"\nAdding random faces for entities {start_id} to {end_id}...")
            added, errors, error_list = manager.bulk_add_faces_for_entities(start_id, end_id)
            print(f"\nSuccessfully added: {added}")
            print(f"Errors: {errors}")
            if error_list and len(error_list) <= 10:
                for err in error_list:
                    print(f"  - {err}")
        
        elif choice == '8':
            print("\nValidating all embeddings...")
            conn = manager.get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT face_id, embedding FROM face_embeddings WHERE embedding IS NOT NULL")
            all_faces = cursor.fetchall()
            conn.close()
            
            valid = 0
            invalid = []
            for face_id, embedding_json in all_faces:
                try:
                    embedding = json.loads(embedding_json)
                    is_valid, message = manager.validate_embedding(embedding)
                    if is_valid:
                        valid += 1
                    else:
                        invalid.append((face_id, message))
                except:
                    invalid.append((face_id, "JSON parse error"))
            
            print(f"\nValid embeddings: {valid}")
            print(f"Invalid embeddings: {len(invalid)}")
            if invalid and len(invalid) <= 10:
                print("\nFirst 10 invalid embeddings:")
                for face_id, message in invalid[:10]:
                    print(f"  {face_id}: {message}")
        
        elif choice == '9':
            print("\nExiting...")
            break
        
        else:
            print("\nInvalid choice. Please try again.")


if __name__ == '__main__':
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == '--stats':
        print_stats()
    else:
        interactive_menu()
