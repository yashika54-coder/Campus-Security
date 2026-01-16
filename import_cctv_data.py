"""
Import CCTV data from CSV into database
"""
import csv
import sys
from datetime import datetime
from database import db
from app import app
from sqlalchemy import text

def import_cctv_data(csv_file_path):
    """Import CCTV frame data from CSV"""
    
    with app.app_context():
        try:
            # Create CCTV tables if they don't exist
            db.session.execute(text("""
                CREATE TABLE IF NOT EXISTS cctv_locations (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    location_id TEXT UNIQUE NOT NULL,
                    location_name TEXT NOT NULL,
                    description TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """))
            
            db.session.execute(text("""
                CREATE TABLE IF NOT EXISTS cctv_frames (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    frame_id TEXT UNIQUE NOT NULL,
                    location_id TEXT NOT NULL,
                    timestamp TIMESTAMP NOT NULL,
                    face_id TEXT,
                    entity_id INTEGER,
                    confidence REAL,
                    processed BOOLEAN DEFAULT 0,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (entity_id) REFERENCES entities(id)
                )
            """))
            
            db.session.commit()
            print("✓ CCTV tables created")
            
            # Define location mappings
            locations = {
                'LAB_101': 'Computer Lab 101',
                'LAB_305': 'Computer Lab 305',
                'LIB_ENT': 'Library Entrance',
                'ADMIN_LOBBY': 'Admin Building Lobby',
                'AUDITORIUM': 'Main Auditorium',
                'HOSTEL_GATE': 'Hostel Main Gate',
                'GYM': 'Gymnasium',
                'CAF_01': 'Cafeteria 1'
            }
            
            # Insert locations
            for loc_id, loc_name in locations.items():
                db.session.execute(text("""
                    INSERT OR IGNORE INTO cctv_locations (location_id, location_name)
                    VALUES (:loc_id, :loc_name)
                """), {'loc_id': loc_id, 'loc_name': loc_name})
            
            db.session.commit()
            print(f"✓ {len(locations)} locations added")
            
            # Read and import CCTV data
            with open(csv_file_path, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                rows = list(reader)
                
                print(f"\nImporting {len(rows)} CCTV frames...")
                
                imported = 0
                matched = 0
                
                for i, row in enumerate(rows):
                    try:
                        frame_id = row['frame_id']
                        location_id = row['location_id']
                        timestamp_str = row['timestamp']
                        face_id = row['face_id'].strip() if row['face_id'].strip() else None
                        
                        # Parse timestamp
                        try:
                            timestamp = datetime.strptime(timestamp_str, '%m/%d/%Y %H:%M')
                        except:
                            timestamp = datetime.now()
                        
                        # Find entity_id from face_id if available
                        entity_id = None
                        if face_id:
                            result = db.session.execute(text("""
                                SELECT entity_id FROM face_embeddings 
                                WHERE face_id = :face_id LIMIT 1
                            """), {'face_id': face_id}).fetchone()
                            
                            if result:
                                entity_id = result[0]
                                matched += 1
                        
                        # Insert frame record
                        db.session.execute(text("""
                            INSERT OR IGNORE INTO cctv_frames 
                            (frame_id, location_id, timestamp, face_id, entity_id, processed)
                            VALUES (:frame_id, :location_id, :timestamp, :face_id, :entity_id, :processed)
                        """), {
                            'frame_id': frame_id,
                            'location_id': location_id,
                            'timestamp': timestamp,
                            'face_id': face_id,
                            'entity_id': entity_id,
                            'processed': 1 if face_id else 0
                        })
                        
                        imported += 1
                        
                        if (i + 1) % 500 == 0:
                            db.session.commit()
                            print(f"  Processed {i + 1}/{len(rows)} frames...")
                    
                    except Exception as e:
                        print(f"  Error on row {i}: {e}")
                        continue
                
                db.session.commit()
                
                print(f"\n✓ Import complete!")
                print(f"  Total frames: {imported}")
                print(f"  Matched faces: {matched}")
                print(f"  Unmatched: {imported - matched}")
                
                # Show statistics
                print("\n" + "="*50)
                print("CCTV STATISTICS")
                print("="*50)
                
                # Frames by location
                stats = db.session.execute(text("""
                    SELECT l.location_name, COUNT(*) as count
                    FROM cctv_frames c
                    JOIN cctv_locations l ON c.location_id = l.location_id
                    GROUP BY l.location_name
                    ORDER BY count DESC
                """)).fetchall()
                
                print("\nFrames by Location:")
                for row in stats:
                    print(f"  {row[0]}: {row[1]} frames")
                
                # Detection rate
                total = db.session.execute(text("SELECT COUNT(*) FROM cctv_frames")).scalar()
                detected = db.session.execute(text("SELECT COUNT(*) FROM cctv_frames WHERE face_id IS NOT NULL")).scalar()
                
                print(f"\nDetection Rate: {detected}/{total} ({(detected/total*100):.1f}%)")
                
        except Exception as e:
            print(f"✗ Error: {e}")
            import traceback
            traceback.print_exc()
            db.session.rollback()

if __name__ == '__main__':
    csv_path = 'iitg.csv'
    if len(sys.argv) > 1:
        csv_path = sys.argv[1]
    
    print(f"Importing CCTV data from: {csv_path}")
    import_cctv_data(csv_path)
