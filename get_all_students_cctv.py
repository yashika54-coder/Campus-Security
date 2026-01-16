"""
Get all students detected in CCTV footage
"""
import sqlite3

def get_all_students_in_cctv():
    """Get complete list of students detected in CCTV"""
    conn = sqlite3.connect('instance/campus_security.db')
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    # Get all students with CCTV detections
    cursor.execute("""
        SELECT DISTINCT 
            e.entity_id,
            e.name,
            e.email,
            e.card_id,
            COUNT(c.id) as total_detections,
            GROUP_CONCAT(DISTINCT cl.location_name) as locations,
            MIN(c.timestamp) as first_seen,
            MAX(c.timestamp) as last_seen
        FROM cctv_frames c
        JOIN entities e ON c.entity_id = e.entity_id
        JOIN cctv_locations cl ON c.location_id = cl.location_id
        WHERE e.entity_type = 'student'
        GROUP BY e.entity_id
        ORDER BY total_detections DESC, e.name
    """)
    
    students = cursor.fetchall()
    
    print("="*100)
    print(f"ALL STUDENTS DETECTED IN CCTV FOOTAGE")
    print("="*100)
    print(f"\nTotal Students Detected: {len(students)}")
    print("="*100)
    print()
    
    # Print detailed list
    print(f"{'#':<5} {'Name':<25} {'Entity ID':<12} {'Email':<25} {'Detections':<12} {'Locations'}")
    print("-"*100)
    
    for i, student in enumerate(students, 1):
        locations = student['locations'][:50] + "..." if len(student['locations']) > 50 else student['locations']
        print(f"{i:<5} {student['name']:<25} {student['entity_id']:<12} {student['email']:<25} {student['total_detections']:<12} {locations}")
    
    print()
    print("="*100)
    
    # Statistics
    cursor.execute("""
        SELECT 
            COUNT(DISTINCT e.entity_id) as unique_students,
            COUNT(c.id) as total_detections,
            AVG(detections_per_student) as avg_detections
        FROM (
            SELECT e.entity_id, COUNT(c.id) as detections_per_student
            FROM cctv_frames c
            JOIN entities e ON c.entity_id = e.entity_id
            WHERE e.entity_type = 'student'
            GROUP BY e.entity_id
        ) AS stats, cctv_frames c
        JOIN entities e ON c.entity_id = e.entity_id
        WHERE e.entity_type = 'student'
    """)
    
    stats = cursor.fetchone()
    
    print("\nSTATISTICS:")
    print("-"*100)
    print(f"Unique Students Detected: {len(students)}")
    print(f"Total Student Detections: {sum(s['total_detections'] for s in students)}")
    print(f"Average Detections per Student: {sum(s['total_detections'] for s in students) / len(students):.1f}")
    print(f"Max Detections: {max(s['total_detections'] for s in students)}")
    print(f"Min Detections: {min(s['total_detections'] for s in students)}")
    
    # Top 10 most frequently detected
    print("\n" + "="*100)
    print("TOP 10 MOST FREQUENTLY DETECTED STUDENTS:")
    print("="*100)
    
    for i, student in enumerate(students[:10], 1):
        print(f"{i}. {student['name']} ({student['entity_id']}) - {student['total_detections']} detections")
        print(f"   First seen: {student['first_seen']}")
        print(f"   Last seen: {student['last_seen']}")
        print(f"   Locations: {student['locations']}")
        print()
    
    # Export to file
    with open('students_cctv_list.txt', 'w', encoding='utf-8') as f:
        f.write("="*100 + "\n")
        f.write("ALL STUDENTS DETECTED IN CCTV FOOTAGE\n")
        f.write("="*100 + "\n\n")
        f.write(f"Total Students: {len(students)}\n")
        f.write("="*100 + "\n\n")
        
        f.write(f"{'#':<5} {'Name':<25} {'Entity ID':<12} {'Email':<30} {'Detections':<12}\n")
        f.write("-"*100 + "\n")
        
        for i, student in enumerate(students, 1):
            f.write(f"{i:<5} {student['name']:<25} {student['entity_id']:<12} {student['email']:<30} {student['total_detections']:<12}\n")
    
    print(f"\n✅ Complete list saved to: students_cctv_list.txt")
    
    conn.close()

if __name__ == '__main__':
    get_all_students_in_cctv()
