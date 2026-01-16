# Face Data Management Guide

## Overview
This system manages 6,973+ facial recognition records with 512-dimensional embeddings. All faces are linked to entities in the campus security database.

## Current Status
- **Total Faces:** 6,973
- **Embedding Dimensions:** 512 (normalized vectors)
- **Storage Format:** JSON in SQLite database
- **Entity Linkage:** All faces linked to entities

## Face Data Schema

### Database Table: `face_embeddings`
```sql
CREATE TABLE face_embeddings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    face_id TEXT UNIQUE NOT NULL,        -- e.g., "F100000.jpg"
    entity_id INTEGER,                   -- Foreign key to entities table
    embedding TEXT,                       -- JSON array of 512 float values
    FOREIGN KEY (entity_id) REFERENCES entities (id)
)
```

### Embedding Format
- **Dimensions:** 512
- **Type:** Float32
- **Normalization:** L2 normalized (unit vector)
- **Storage:** JSON array in TEXT field
- **Example:** `[0.001234, -0.005678, 0.003456, ..., 0.002134]`

## Tools

### 1. Face Data Manager (`manage_face_data.py`)
Interactive tool for managing face data with validation.

**Features:**
- View statistics
- Search faces by name/ID
- Add new faces with validation
- Update embeddings
- Link faces to entities
- Bulk operations
- Validate all embeddings

**Usage:**
```bash
# Interactive mode
python manage_face_data.py

# View stats only
python manage_face_data.py --stats
```

**Menu Options:**
1. **View Statistics** - Show counts and distribution
2. **Search Faces** - Find faces by name, ID, or entity code
3. **Add New Face** - Add face with embedding (manual or random)
4. **Update Face Embedding** - Replace existing embedding
5. **Link Face to Entity** - Associate face with entity
6. **View Face Details** - Get complete face information
7. **Bulk Add Random Faces** - Generate faces for entity range
8. **Validate All Embeddings** - Check data integrity

### 2. Face Data Importer (`import_face_data.py`)
Command-line tool for importing and exporting face data.

**Features:**
- Import from CSV files
- Import from JSON files
- Generate embeddings for missing entities
- Export to CSV (with or without embeddings)

**Usage:**

```bash
# Import from CSV
python import_face_data.py csv faces.csv

# Import from JSON
python import_face_data.py json faces.json

# Generate random embeddings for entities 1-1000
python import_face_data.py generate 1 1000

# Generate for all entities without faces
python import_face_data.py generate 1

# Export face data (without embeddings)
python import_face_data.py export faces_export.csv

# Export with embeddings
python import_face_data.py export-full faces_full.csv
```

## Data Formats

### CSV Import Format
```csv
face_id,entity_id,embedding
F100000.jpg,1,"[0.001, -0.002, 0.003, ..., 0.004]"
F100001.jpg,2,"[0.005, -0.006, 0.007, ..., 0.008]"
```

### JSON Import Format
```json
[
  {
    "face_id": "F100000.jpg",
    "entity_id": 1,
    "embedding": [0.001, -0.002, 0.003, ..., 0.004]
  },
  {
    "face_id": "F100001.jpg",
    "entity_id": 2,
    "embedding": [0.005, -0.006, 0.007, ..., 0.008]
  }
]
```

## API Endpoints

### Facial Recognition API (`/api/facial-recognition/`)

1. **Search by Embedding**
   ```
   POST /api/facial-recognition/search
   Body: {
     "embedding": [512 float values],
     "threshold": 0.6,
     "limit": 10
   }
   ```

2. **Get Statistics**
   ```
   GET /api/facial-recognition/stats
   ```

3. **Get Face Details**
   ```
   GET /api/facial-recognition/face/<face_id>
   ```

4. **Search by Name**
   ```
   GET /api/facial-recognition/search-by-name?q=<query>
   ```

5. **Get by Type**
   ```
   GET /api/facial-recognition/by-type/<entity_type>
   ```

6. **Random Faces**
   ```
   GET /api/facial-recognition/random?limit=9
   ```

7. **Recognize Image** (Upload or Camera Capture)
   ```
   POST /api/facial-recognition/recognize-image
   Body: {
     "image": "data:image/png;base64,..."
   }
   ```

## Working with Face Data

### Adding a Single Face

```python
from manage_face_data import FaceDataManager
import numpy as np

manager = FaceDataManager()

# Generate normalized embedding
embedding = np.random.randn(512).astype(np.float32)
embedding = embedding / np.linalg.norm(embedding)

# Add face
success, message = manager.add_face(
    entity_id=1,
    embedding=embedding.tolist(),
    face_id="F999999.jpg"  # Optional, auto-generated if not provided
)
print(message)
```

### Bulk Adding Faces

```python
from manage_face_data import FaceDataManager

manager = FaceDataManager()

# Add random faces for entities 1-100
added, errors, error_list = manager.bulk_add_faces_for_entities(1, 100)
print(f"Added: {added}, Errors: {errors}")
```

### Searching Faces

```python
from manage_face_data import FaceDataManager

manager = FaceDataManager()

# Search by name or ID
results = manager.search_faces("Alice")
for face in results:
    print(f"{face['face_id']}: {face['entity_name']}")
```

### Validating Embeddings

```python
from manage_face_data import FaceDataManager

manager = FaceDataManager()

# Validate single embedding
is_valid, message = manager.validate_embedding(embedding_array)

# Check dimensions, NaN, Inf values
```

## Best Practices

### Embedding Generation
1. **Always normalize:** Use L2 normalization (unit vector)
2. **Consistent dimensions:** Always 512-dimensional
3. **Float32 precision:** Use np.float32 for consistency
4. **No NaN/Inf:** Validate before saving

### Data Integrity
1. **Validate before import:** Check dimensions and values
2. **Link to entities:** Ensure entity_id exists
3. **Unique face_ids:** Avoid duplicates
4. **Backup before bulk operations:** Export current data first

### Performance
1. **Batch operations:** Use bulk methods for large imports
2. **Index usage:** face_id and entity_id are indexed
3. **Cosine similarity:** Pre-normalized for fast comparison
4. **Limit results:** Use pagination for large queries

## Common Tasks

### Check Current Statistics
```bash
python manage_face_data.py --stats
```

### Export All Face Data
```bash
python import_face_data.py export faces_backup.csv
```

### Add Faces for New Entities
```bash
# If you added entities 7001-7100
python import_face_data.py generate 7001 7100
```

### Validate Data Integrity
```python
from manage_face_data import FaceDataManager
manager = FaceDataManager()
stats = manager.get_face_stats()
print(f"Linked: {stats['linked_faces']}/{stats['total_faces']}")
```

### Update Embedding for Specific Face
```bash
python manage_face_data.py
# Choose option 4, enter face_id
```

## Troubleshooting

### Issue: "Embedding must have 512 dimensions"
**Solution:** Ensure your embedding is exactly 512-dimensional
```python
assert len(embedding) == 512
```

### Issue: "Face ID already exists"
**Solution:** Use unique face_ids or let system auto-generate
```python
manager.add_face(entity_id=1, embedding=emb)  # Auto-generates face_id
```

### Issue: "Entity ID not found"
**Solution:** Verify entity exists in database
```python
conn = sqlite3.connect('instance/campus_security.db')
cursor = conn.cursor()
cursor.execute("SELECT id, name FROM entities WHERE id = ?", (entity_id,))
print(cursor.fetchone())
```

### Issue: Slow search performance
**Solution:** Ensure embeddings are normalized and use appropriate threshold
```python
# Normalize before search
embedding = embedding / np.linalg.norm(embedding)
# Use reasonable threshold (0.6-0.8)
```

## Integration with Frontend

The facial recognition page (`Facial-recognition.html`) uses these endpoints:
- Camera capture → `/api/facial-recognition/recognize-image`
- Image upload → `/api/facial-recognition/recognize-image`
- Search by name → `/api/facial-recognition/search-by-name`
- Random browse → `/api/facial-recognition/random`
- Filter by type → `/api/facial-recognition/by-type/<type>`

Returns top matches with confidence scores (60-100%).

## Security Notes

1. **Access Control:** Facial recognition endpoints require JWT authentication
2. **Role-Based:** Some endpoints require `admin` or `security` role
3. **Email Privacy:** Email addresses only shown to privileged roles
4. **Audit Logging:** Recognition events logged as CCTV activities

## Future Enhancements

- [ ] Real face recognition model integration (DeepFace, FaceNet, ArcFace)
- [ ] Image storage for face thumbnails
- [ ] Real-time face recognition from CCTV streams
- [ ] Face clustering and duplicate detection
- [ ] Quality metrics for embeddings
- [ ] Face aging and verification
- [ ] Multi-face detection in images

## Support

For issues or questions:
1. Check current statistics: `python manage_face_data.py --stats`
2. Validate data: Use menu option 8
3. Review logs in terminal output
4. Check database directly: `sqlite3 instance/campus_security.db`

---

**Last Updated:** October 22, 2025
**Database Path:** `instance/campus_security.db`
**Face Records:** 6,973
**Embedding Dimensions:** 512
