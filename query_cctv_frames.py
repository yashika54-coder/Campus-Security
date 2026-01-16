"""
Script to query CCTV frames from the database
"""
import sqlite3

def get_db_connection():
    """Get database connection"""
    conn = sqlite3.connect('instance/campus_security.db')
    conn.row_factory = sqlite3.Row
    return conn

def get_all_frames():
    """Get all CCTV frames"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    query = """
    SELECT 
        cf.id,
        cf.frame_id,
        cl.location_name as location,
        cf.timestamp,
        cf.face_id,
        cf.entity_id,
        cf.confidence
    FROM cctv_frames cf
    JOIN cctv_locations cl ON cf.location_id = cl.location_id
    ORDER BY cf.timestamp DESC
    LIMIT 50
    """
    
    cursor.execute(query)
    frames = cursor.fetchall()
    
    print(f"\n{'='*80}")
    print(f"RECENT CCTV FRAMES (Last 50)")
    print(f"{'='*80}\n")
    
    for frame in frames:
        print(f"Frame ID: {frame['frame_id']}")
        print(f"Location: {frame['location']}")
        print(f"Timestamp: {frame['timestamp']}")
        face_status = 'Yes (ID: ' + str(frame['face_id']) + ')' if frame['face_id'] else 'No'
        print(f"Face Detected: {face_status}")
        if frame['entity_id']:
            print(f"Matched Entity ID: {frame['entity_id']} (Confidence: {frame['confidence']:.2f})")
        print("-" * 80)
    
    conn.close()
    return frames

def get_frames_by_location(location_name):
    """Get frames from a specific location"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    query = """
    SELECT 
        cf.frame_id,
        cl.location_name as location,
        cf.timestamp,
        cf.face_id
    FROM cctv_frames cf
    JOIN cctv_locations cl ON cf.location_id = cl.location_id
    WHERE cl.location_name LIKE ?
    ORDER BY cf.timestamp DESC
    LIMIT 20
    """
    
    cursor.execute(query, (f'%{location_name}%',))
    frames = cursor.fetchall()
    
    print(f"\n{'='*80}")
    print(f"FRAMES FROM: {location_name}")
    print(f"{'='*80}\n")
    
    for frame in frames:
        face_icon = '✓' if frame['face_id'] else '✗'
        print(f"Frame: {frame['frame_id']} | Time: {frame['timestamp']} | Face: {face_icon}")
    
    conn.close()
    return frames

def get_detection_summary():
    """Get summary of detections by location"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    query = """
    SELECT 
        cl.location_name as location,
        COUNT(*) as total_frames,
        SUM(CASE WHEN cf.face_id IS NOT NULL THEN 1 ELSE 0 END) as detected_frames,
        ROUND(AVG(CASE WHEN cf.face_id IS NOT NULL THEN 100.0 ELSE 0.0 END), 1) as detection_rate
    FROM cctv_frames cf
    JOIN cctv_locations cl ON cf.location_id = cl.location_id
    GROUP BY cl.location_name
    ORDER BY total_frames DESC
    """
    
    cursor.execute(query)
    summary = cursor.fetchall()
    
    print(f"\n{'='*80}")
    print(f"DETECTION SUMMARY BY LOCATION")
    print(f"{'='*80}\n")
    print(f"{'Location':<30} {'Total':<10} {'Detected':<10} {'Rate':<10}")
    print("-" * 80)
    
    for row in summary:
        print(f"{row['location']:<30} {row['total_frames']:<10} {row['detected_frames']:<10} {row['detection_rate']:.1f}%")
    
    conn.close()
    return summary

if __name__ == '__main__':
    print("\n" + "="*80)
    print("CCTV FRAMES QUERY TOOL")
    print("="*80)
    
    # First check the schema
    conn = get_db_connection()
    cursor = conn.cursor()
    
    print("\nCCTV Locations Table Schema:")
    cursor.execute("PRAGMA table_info(cctv_locations)")
    print([col[1] for col in cursor.fetchall()])
    
    print("\nCCTV Frames Table Schema:")
    cursor.execute("PRAGMA table_info(cctv_frames)")
    print([col[1] for col in cursor.fetchall()])
    
    conn.close()
    
    # Show detection summary
    get_detection_summary()
    
    # Show recent frames
    print("\n")
    get_all_frames()
    
    # Example: Get frames from specific location
    print("\n")
    get_frames_by_location("Library")
