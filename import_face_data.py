"""
Face Data Importer
Import face data from CSV, JSON, or image folders
Supports various embedding formats and validation
"""

import sqlite3
import json
import numpy as np
import csv
from pathlib import Path
from datetime import datetime

DB_PATH = 'instance/campus_security.db'

class FaceDataImporter:
    def __init__(self, db_path=DB_PATH):
        self.db_path = db_path
        
    def get_connection(self):
        return sqlite3.connect(self.db_path)
    
    def import_from_csv(self, csv_path, has_header=True, validate=True):
        """
        Import face data from CSV file
        
        CSV Format:
        face_id, entity_id, embedding (comma-separated 512 values)
        OR
        face_id, entity_id, embedding_json (JSON array)
        """
        results = {
            'total': 0,
            'successful': 0,
            'failed': 0,
            'errors': []
        }
        
        with open(csv_path, 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            
            if has_header:
                next(reader)  # Skip header
            
            for row_num, row in enumerate(reader, start=1):
                results['total'] += 1
                
                try:
                    if len(row) < 3:
                        results['failed'] += 1
                        results['errors'].append(f"Row {row_num}: Insufficient columns")
                        continue
                    
                    face_id = row[0].strip()
                    entity_id = int(row[1].strip())
                    
                    # Parse embedding
                    embedding_str = row[2].strip()
                    
                    # Try JSON format first
                    try:
                        embedding = json.loads(embedding_str)
                    except:
                        # Try comma-separated values
                        try:
                            embedding = [float(x.strip()) for x in embedding_str.split(',')]
                        except:
                            results['failed'] += 1
                            results['errors'].append(f"Row {row_num} ({face_id}): Invalid embedding format")
                            continue
                    
                    # Validate
                    if validate:
                        if len(embedding) != 512:
                            results['failed'] += 1
                            results['errors'].append(f"Row {row_num} ({face_id}): Invalid dimensions ({len(embedding)})")
                            continue
                    
                    # Normalize
                    embedding_array = np.array(embedding, dtype=np.float32)
                    norm = np.linalg.norm(embedding_array)
                    if norm > 0:
                        embedding_array = embedding_array / norm
                    
                    # Insert
                    success = self._insert_face(face_id, entity_id, embedding_array.tolist())
                    
                    if success:
                        results['successful'] += 1
                    else:
                        results['failed'] += 1
                        results['errors'].append(f"Row {row_num} ({face_id}): Database insert failed")
                
                except Exception as e:
                    results['failed'] += 1
                    results['errors'].append(f"Row {row_num}: {str(e)}")
        
        return results
    
    def import_from_json(self, json_path):
        """
        Import face data from JSON file
        
        JSON Format:
        [
            {
                "face_id": "F100000.jpg",
                "entity_id": 1,
                "embedding": [0.1, 0.2, ...]  // 512 values
            },
            ...
        ]
        """
        results = {
            'total': 0,
            'successful': 0,
            'failed': 0,
            'errors': []
        }
        
        with open(json_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        if not isinstance(data, list):
            data = [data]
        
        for idx, record in enumerate(data):
            results['total'] += 1
            
            try:
                face_id = record.get('face_id')
                entity_id = record.get('entity_id')
                embedding = record.get('embedding')
                
                if not all([face_id, entity_id is not None, embedding]):
                    results['failed'] += 1
                    results['errors'].append(f"Record {idx}: Missing required fields")
                    continue
                
                # Validate dimensions
                if len(embedding) != 512:
                    results['failed'] += 1
                    results['errors'].append(f"Record {idx} ({face_id}): Invalid dimensions ({len(embedding)})")
                    continue
                
                # Normalize
                embedding_array = np.array(embedding, dtype=np.float32)
                norm = np.linalg.norm(embedding_array)
                if norm > 0:
                    embedding_array = embedding_array / norm
                
                # Insert
                success = self._insert_face(face_id, entity_id, embedding_array.tolist())
                
                if success:
                    results['successful'] += 1
                else:
                    results['failed'] += 1
                    results['errors'].append(f"Record {idx} ({face_id}): Database insert failed")
            
            except Exception as e:
                results['failed'] += 1
                results['errors'].append(f"Record {idx}: {str(e)}")
        
        return results
    
    def generate_sample_embeddings_for_missing(self, start_entity_id=1, end_entity_id=None):
        """Generate random embeddings for entities that don't have face data"""
        results = {
            'total': 0,
            'successful': 0,
            'failed': 0,
            'errors': []
        }
        
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Get entities without face embeddings
        if end_entity_id:
            cursor.execute("""
                SELECT e.id, e.name, e.entity_id
                FROM entities e
                LEFT JOIN face_embeddings fe ON e.id = fe.entity_id
                WHERE e.id BETWEEN ? AND ?
                AND fe.id IS NULL
                ORDER BY e.id
            """, (start_entity_id, end_entity_id))
        else:
            cursor.execute("""
                SELECT e.id, e.name, e.entity_id
                FROM entities e
                LEFT JOIN face_embeddings fe ON e.id = fe.entity_id
                WHERE e.id >= ?
                AND fe.id IS NULL
                ORDER BY e.id
            """, (start_entity_id,))
        
        entities = cursor.fetchall()
        conn.close()
        
        print(f"\nFound {len(entities)} entities without face data")
        
        for entity_id, name, entity_code in entities:
            results['total'] += 1
            
            try:
                # Generate deterministic random embedding based on entity_id
                np.random.seed(entity_id)
                embedding = np.random.randn(512).astype(np.float32)
                
                # Normalize
                norm = np.linalg.norm(embedding)
                if norm > 0:
                    embedding = embedding / norm
                
                # Generate face_id
                face_id = f"F{entity_id:06d}.jpg"
                
                # Insert
                success = self._insert_face(face_id, entity_id, embedding.tolist())
                
                if success:
                    results['successful'] += 1
                    if results['successful'] % 100 == 0:
                        print(f"  Progress: {results['successful']} faces added...")
                else:
                    results['failed'] += 1
                    results['errors'].append(f"Entity {entity_id} ({name}): Insert failed")
            
            except Exception as e:
                results['failed'] += 1
                results['errors'].append(f"Entity {entity_id} ({name}): {str(e)}")
        
        return results
    
    def _insert_face(self, face_id, entity_id, embedding):
        """Insert face embedding into database"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            # Verify entity exists
            cursor.execute("SELECT id FROM entities WHERE id = ?", (entity_id,))
            if not cursor.fetchone():
                conn.close()
                return False
            
            # Convert embedding to JSON
            embedding_json = json.dumps(embedding)
            
            # Insert or replace
            cursor.execute("""
                INSERT OR REPLACE INTO face_embeddings (face_id, entity_id, embedding)
                VALUES (?, ?, ?)
            """, (face_id, entity_id, embedding_json))
            
            conn.commit()
            conn.close()
            return True
        
        except Exception as e:
            conn.close()
            print(f"  Error inserting {face_id}: {e}")
            return False
    
    def export_to_csv(self, output_path, include_embeddings=False):
        """Export face data to CSV"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT fe.face_id, fe.entity_id, fe.embedding,
                   e.name, e.entity_id as entity_code, e.entity_type
            FROM face_embeddings fe
            LEFT JOIN entities e ON fe.entity_id = e.id
            ORDER BY fe.face_id
        """)
        
        with open(output_path, 'w', newline='', encoding='utf-8') as f:
            if include_embeddings:
                writer = csv.writer(f)
                writer.writerow(['face_id', 'entity_id', 'entity_name', 'entity_code', 'entity_type', 'embedding'])
                
                for row in cursor:
                    writer.writerow([
                        row[0],  # face_id
                        row[1],  # entity_id
                        row[3],  # name
                        row[4],  # entity_code
                        row[5],  # entity_type
                        row[2]   # embedding (JSON)
                    ])
            else:
                writer = csv.writer(f)
                writer.writerow(['face_id', 'entity_id', 'entity_name', 'entity_code', 'entity_type'])
                
                for row in cursor:
                    writer.writerow([
                        row[0],  # face_id
                        row[1],  # entity_id
                        row[3],  # name
                        row[4],  # entity_code
                        row[5]   # entity_type
                    ])
        
        conn.close()
        print(f"\nExported to {output_path}")


def main():
    """Main CLI interface"""
    import sys
    
    importer = FaceDataImporter()
    
    print("\n" + "="*60)
    print("FACE DATA IMPORTER")
    print("="*60)
    
    if len(sys.argv) < 2:
        print("""
Usage:
  python import_face_data.py csv <file.csv>           # Import from CSV
  python import_face_data.py json <file.json>         # Import from JSON
  python import_face_data.py generate <start> [end]   # Generate for entities
  python import_face_data.py export <output.csv>      # Export to CSV
  python import_face_data.py export-full <output.csv> # Export with embeddings

Examples:
  python import_face_data.py csv faces.csv
  python import_face_data.py generate 1 1000
  python import_face_data.py export faces_export.csv
        """)
        return
    
    command = sys.argv[1].lower()
    
    if command == 'csv':
        if len(sys.argv) < 3:
            print("Error: CSV file path required")
            return
        
        csv_path = sys.argv[2]
        print(f"\nImporting from {csv_path}...")
        results = importer.import_from_csv(csv_path)
        
        print(f"\nResults:")
        print(f"  Total rows:    {results['total']}")
        print(f"  Successful:    {results['successful']}")
        print(f"  Failed:        {results['failed']}")
        
        if results['errors'] and len(results['errors']) <= 20:
            print("\nErrors:")
            for err in results['errors']:
                print(f"  - {err}")
    
    elif command == 'json':
        if len(sys.argv) < 3:
            print("Error: JSON file path required")
            return
        
        json_path = sys.argv[2]
        print(f"\nImporting from {json_path}...")
        results = importer.import_from_json(json_path)
        
        print(f"\nResults:")
        print(f"  Total records: {results['total']}")
        print(f"  Successful:    {results['successful']}")
        print(f"  Failed:        {results['failed']}")
        
        if results['errors'] and len(results['errors']) <= 20:
            print("\nErrors:")
            for err in results['errors']:
                print(f"  - {err}")
    
    elif command == 'generate':
        if len(sys.argv) < 3:
            print("Error: Start entity ID required")
            return
        
        start_id = int(sys.argv[2])
        end_id = int(sys.argv[3]) if len(sys.argv) > 3 else None
        
        print(f"\nGenerating face data for entities {start_id} to {end_id or 'end'}...")
        results = importer.generate_sample_embeddings_for_missing(start_id, end_id)
        
        print(f"\nResults:")
        print(f"  Total entities: {results['total']}")
        print(f"  Successful:     {results['successful']}")
        print(f"  Failed:         {results['failed']}")
        
        if results['errors'] and len(results['errors']) <= 20:
            print("\nErrors:")
            for err in results['errors']:
                print(f"  - {err}")
    
    elif command == 'export':
        if len(sys.argv) < 3:
            print("Error: Output file path required")
            return
        
        output_path = sys.argv[2]
        importer.export_to_csv(output_path, include_embeddings=False)
        print("Export complete!")
    
    elif command == 'export-full':
        if len(sys.argv) < 3:
            print("Error: Output file path required")
            return
        
        output_path = sys.argv[2]
        importer.export_to_csv(output_path, include_embeddings=True)
        print("Export complete!")
    
    else:
        print(f"Unknown command: {command}")


if __name__ == '__main__':
    main()
