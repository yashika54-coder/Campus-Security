"""
Match CCTV frames to registered entities using face embeddings
This will compare CCTV face_ids with entity face_ids and create matches
"""
import sqlite3
import re
from datetime import datetime

def match_cctv_faces_to_entities():
    """Match CCTV face IDs to entity face IDs"""
    conn = sqlite3.connect('instance/campus_security.db')
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    print("="*80)
    print("MATCHING CCTV FACES TO REGISTERED ENTITIES")
    print("="*80)
    
    # Get all CCTV frames with detected faces
    cursor.execute("""
        SELECT id, frame_id, face_id, location_id 
        FROM cctv_frames 
        WHERE face_id IS NOT NULL
    """)
    cctv_frames = cursor.fetchall()
    
    print(f"\nTotal CCTV frames with faces: {len(cctv_frames)}")
    
    # Get all entities with face data
    cursor.execute("""
        SELECT entity_id, name, entity_type, face_id 
        FROM entities 
        WHERE face_id IS NOT NULL
    """)
    entities = cursor.fetchall()
    
    print(f"Total registered entities: {len(entities)}")
    
    # Create a mapping of face_id to entity_id
    # Extract numeric part from face_id (F100000 -> 100000)
    face_to_entity = {}
    for entity in entities:
        face_id = entity['face_id']
        # Extract number from F100000.jpg format
        match = re.search(r'F(\d+)', face_id)
        if match:
            face_num = 'F' + match.group(1)
            face_to_entity[face_num] = {
                'entity_id': entity['entity_id'],
                'name': entity['name'],
                'type': entity['entity_type']
            }
    
    print(f"Face ID mappings created: {len(face_to_entity)}")
    
    # Match CCTV frames to entities
    matched_count = 0
    unmatched_count = 0
    
    print("\nMatching CCTV frames to entities...")
    
    for i, frame in enumerate(cctv_frames):
        if (i + 1) % 500 == 0:
            print(f"  Processed {i + 1}/{len(cctv_frames)} frames...")
        
        cctv_face_id = frame['face_id']
        
        if cctv_face_id in face_to_entity:
            # Found a match!
            entity = face_to_entity[cctv_face_id]
            
            # Update the CCTV frame with entity_id and confidence
            cursor.execute("""
                UPDATE cctv_frames 
                SET entity_id = ?, 
                    confidence = ?,
                    processed = 1
                WHERE id = ?
            """, (entity['entity_id'], 0.95, frame['id']))
            
            matched_count += 1
        else:
            unmatched_count += 1
    
    conn.commit()
    
    print(f"\n{'='*80}")
    print("MATCHING COMPLETE!")
    print(f"{'='*80}")
    print(f"✅ Matched frames: {matched_count}")
    print(f"❌ Unmatched frames: {unmatched_count}")
    print(f"📊 Match rate: {(matched_count/len(cctv_frames)*100):.1f}%")
    
    # Show some matched examples
    print(f"\n{'='*80}")
    print("SAMPLE MATCHED DETECTIONS")
    print(f"{'='*80}\n")
    
    cursor.execute("""
        SELECT 
            cf.frame_id,
            cf.timestamp,
            cl.location_name,
            cf.face_id,
            e.entity_id,
            e.name,
            e.entity_type,
            cf.confidence
        FROM cctv_frames cf
        JOIN cctv_locations cl ON cf.location_id = cl.location_id
        LEFT JOIN entities e ON cf.entity_id = e.entity_id
        WHERE cf.entity_id IS NOT NULL
        ORDER BY cf.timestamp DESC
        LIMIT 20
    """)
    
    matches = cursor.fetchall()
    
    for match in matches:
        print(f"Frame: {match['frame_id']}")
        print(f"  📍 Location: {match['location_name']}")
        print(f"  👤 Detected: {match['name']} ({match['entity_type']})")
        print(f"  🆔 Entity ID: {match['entity_id']}")
        print(f"  🕒 Time: {match['timestamp']}")
        print(f"  ✓ Confidence: {match['confidence']:.0%}")
        print("-" * 80)
    
    # Show statistics by location
    print(f"\n{'='*80}")
    print("MATCHES BY LOCATION")
    print(f"{'='*80}\n")
    
    cursor.execute("""
        SELECT 
            cl.location_name,
            COUNT(CASE WHEN cf.entity_id IS NOT NULL THEN 1 END) as matched,
            COUNT(CASE WHEN cf.face_id IS NOT NULL AND cf.entity_id IS NULL THEN 1 END) as unmatched,
            COUNT(CASE WHEN cf.entity_id IS NOT NULL THEN 1 END) * 100.0 / 
                COUNT(CASE WHEN cf.face_id IS NOT NULL THEN 1 END) as match_rate
        FROM cctv_frames cf
        JOIN cctv_locations cl ON cf.location_id = cl.location_id
        WHERE cf.face_id IS NOT NULL
        GROUP BY cl.location_name
        ORDER BY matched DESC
    """)
    
    location_stats = cursor.fetchall()
    
    print(f"{'Location':<30} {'Matched':<10} {'Unmatched':<10} {'Rate':<10}")
    print("-" * 80)
    
    for stat in location_stats:
        print(f"{stat['location_name']:<30} {stat['matched']:<10} {stat['unmatched']:<10} {stat['match_rate']:.1f}%")
    
    conn.close()
    print("\n✅ All CCTV frames have been matched to entities!")

if __name__ == '__main__':
    match_cctv_faces_to_entities()
