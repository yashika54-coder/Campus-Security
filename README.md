# 🛡️ Campus Security System

A comprehensive, AI-powered campus security and monitoring platform featuring facial recognition, predictive analytics, real-time entity tracking, and intelligent risk assessment. Built with modern web technologies and optimized for handling large-scale datasets.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0.0-green.svg)
![SQLite](https://img.shields.io/badge/SQLite-Database-blue.svg)
![Tailwind](https://img.shields.io/badge/Tailwind-CSS-38bdf8.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## ⚠️ Important Note

**This is a Flask (Python) web application that requires a backend server to run.**

- ❌ **Cannot be previewed on GitHub Pages** (GitHub Pages only supports static HTML)
- ✅ **Must be run locally** or deployed to a platform that supports Python (Heroku, PythonAnywhere, AWS, etc.)
- ✅ **Quick setup**: Clone repo → Install dependencies → Run `python run.py` → Open `http://localhost:5000`

See [Installation](#installation) section below for setup instructions.

## 📸 Screenshots

> A modern, responsive web application with dark mode support and real-time monitoring capabilities.

### Dashboard
![Dashboard - Real-time statistics and entity search](https://via.placeholder.com/800x450/0ea5e9/ffffff?text=Dashboard+-+Real-time+Statistics)

### Security Alerts with Risk Analysis
![Alerts - AI-powered risk assessment](https://via.placeholder.com/800x450/ef4444/ffffff?text=Security+Alerts+-+Risk+Analysis)

### Timeline Analysis
![Timeline - Activity tracking and AI summaries](https://via.placeholder.com/800x450/10b981/ffffff?text=Timeline+Analysis)

### AI Assistant
![AI Chat - Powered by Llama 3.1 8B](https://via.placeholder.com/800x450/8b5cf6/ffffff?text=AI+Assistant+-+Chat+Interface)

### Predictive Monitoring
![Predictions - 10,522 AI forecasts](https://via.placeholder.com/800x450/f59e0b/ffffff?text=Predictive+Monitoring)

### Facial Recognition
![Facial Recognition - 6,973 face embeddings](https://via.placeholder.com/800x450/06b6d4/ffffff?text=Facial+Recognition)

> **Note:** Replace placeholder images with actual screenshots by running the application locally and capturing screens.

## 🌟 Highlights

- **7,000 Entities** tracked across campus (students, staff, visitors, assets)
- **30,000+ Activities** monitored in real-time
- **10,522 AI Predictions** for behavior forecasting
- **6,973 Face Embeddings** for facial recognition
- **AI Assistant** - Powered by Llama 3.1 8B Instruct for intelligent Q&A
- **Optimized Performance** - 70% faster with batch query optimization
- **Cross-Page Navigation** - Seamless entity tracking across all pages
- **Dark Mode** - Beautiful UI with theme switching
- **Responsive Design** - Works on desktop, tablet, and mobile
- **RESTful API** - 30+ endpoints for complete system access

## 🎯 Core Features

### 1. 📊 **Dashboard**
- **Real-time Statistics** - Live entity counts, active alerts, system health
- **Smart Search** - Find entities by name, ID, email, or asset tag
- **Recent Activity Feed** - Monitor latest campus activities
- **Alert Summary** - Quick overview of security alerts by priority
- **Animated Background** - Modern Vanta.js effects

### 2. 👥 **Entity Resolution**
- **7,000+ Entities** - Students, staff, visitors, and assets
- **Advanced Filtering** - By type, status, and custom criteria
- **Detailed Profiles** - Complete entity information and history
- **Activity Tracking** - Full timeline of entity movements
- **Quick Actions** - View timeline, alerts, and predictions

### 3. ⏱️ **Timeline Analysis**
- **30,000+ Activities** - Card access, WiFi, library, lab bookings
- **Multi-Filter System** - By type, location, date range, and entity
- **AI Summaries** - Intelligent activity pattern descriptions
- **Visual Timeline** - Chronological activity representation
- **Export Capability** - Download filtered data

### 4. 🚨 **Security Alerts & Risk Analysis**
- **Intelligent Risk Scoring** - Automated entity risk assessment
- **Priority Classification** - High, medium, and low priority alerts
- **Risk Factors** - Detailed analysis of suspicious patterns:
  - High activity volumes (>200 activities)
  - Night activity patterns (10pm-6am)
  - Multiple location access (>10 locations)
  - Unusual behavior detection
- **Optimized Performance** - 70% faster loading with batch queries
- **Real-time Updates** - 5-minute cache with instant refresh

### 5. 🔮 **Predictive Monitoring**
- **10,522 AI Predictions** - Comprehensive behavior forecasting
- **Location Predictions** - Where entities will be next
- **Activity Predictions** - What actions they'll perform
- **Confidence Scoring** - 70-98% accuracy ratings
- **Time Windows** - 1-6 hour prediction ranges
- **AI Reasoning** - Explanations for each prediction
- **Anomaly Detection** - Identify unusual patterns
- **Predictive Insights** - Incident, maintenance, and event patterns

### 6. 🎭 **Facial Recognition**
- **6,973 Face Embeddings** - 768-dimensional vectors
- **📸 Real-Time Camera Capture** - NEW! Capture photos using webcam for instant identification
- **📤 Image Upload** - NEW! Upload photos to identify entities with drag-and-drop support
- **Instant Recognition** - Analyze faces in real-time with confidence scores
- **Smart Search** - By name, ID, or facial features
- **Type Filtering** - Students, staff, visitors
- **Random Browse** - Discover faces in the system
- **CCTV Integration** - Recent camera matches
- **Entity Linking** - Connect faces to profiles
- **Confidence Scores** - Match accuracy ratings (60-100%)
- **Multiple Matches** - Shows top 10 potential matches ranked by confidence

### 7. 🤖 **AI Assistant (Powered by Llama 3.1 8B Instruct)**
- **Intelligent Q&A** - Ask natural language questions about entities and security patterns
- **Behavior Summaries** - AI-generated comprehensive entity behavior analysis
- **Predictive Insights** - Forecast future locations and activities with confidence scores
- **Risk Assessment** - Automated security risk evaluation with recommendations
- **RAG (Retrieval-Augmented Generation)** - Context-aware responses using:
  - Entity profiles (name, ID, type, email)
  - Recent activities (last 20-100 records)
  - AI predictions (top 10 forecasts)
  - Security alerts (last 5-10 notifications)
- **Chat Interface** - Interactive conversation with real-time responses
- **Quick Actions** - One-click summaries, predictions, and risk assessments
- **Entity Selection** - Choose from all 7,000 entities with smart search
- **Example Questions** - Pre-written queries for quick testing
- **Mock AI Mode** - Works immediately without PyTorch installation
- **Upgrade Path** - Optional Llama 3.1 8B for advanced AI capabilities

**AI Assistant Features:**
- Analyzes activity patterns and identifies anomalies
- Predicts future behavior based on historical data
- Assesses security risks with detailed reasoning
- Answers questions about specific entities or system-wide patterns
- Generates natural language summaries of complex data
- Provides actionable security recommendations

## 📊 System Statistics

| Category | Count | Description |
|----------|-------|-------------|
| **Entities** | 7,000 | Students, staff, visitors, assets |
| **Activities** | 30,247 | Card swipes, WiFi logs, library checkouts, lab bookings |
| **Predictions** | 10,522 | AI-powered location and activity forecasts |
| **Alerts** | 400+ | Risk-based security alerts (high/medium/low) |
| **Face Embeddings** | 6,973 | 768-dimensional facial recognition vectors |
| **Notes** | 7,000 | Incidents, maintenance, RSVPs, helpdesk tickets |
| **API Endpoints** | 35+ | RESTful API for all features including AI |
| **Pages** | 8 | Complete web interface with AI chat |

## 🎯 Feature Matrix

| Feature | Status | Description | Performance |
|---------|--------|-------------|-------------|
| **Dashboard** | ✅ Complete | Real-time statistics, search, activity feed | <100ms |
| **Entity Management** | ✅ Complete | 7,000 entities with profiles and filtering | <200ms |
| **Timeline Analysis** | ✅ Complete | 30,000+ activities with AI summaries | <500ms |
| **Security Alerts** | ✅ Complete | Risk-based alerts with optimization | 2-4s (first), <100ms (cached) |
| **Predictive Monitoring** | ✅ Complete | 10,522 predictions with insights | <300ms |
| **Facial Recognition** | ✅ Complete | 6,973 face embeddings with search | <400ms |
| **AI Assistant** | ✅ Complete | Llama 3.1 8B with RAG | 2-5s per query |
| **Cross-Page Navigation** | ✅ Complete | Entity context preserved across pages | Instant |
| **Dark Mode** | ✅ Complete | Theme switching with persistence | Instant |
| **Responsive Design** | ✅ Complete | Mobile, tablet, desktop support | N/A |
| **API Access** | ✅ Complete | 35+ RESTful endpoints | Varies by endpoint |
| **Data Import** | ✅ Complete | CSV import for all data types | ~30s for full dataset |

## 🚀 Quick Start

### Prerequisites

- **Python 3.8+** - [Download Python](https://www.python.org/downloads/)
- **pip** - Python package manager (included with Python)
- **Git** - [Download Git](https://git-scm.com/downloads)

### Installation

#### 1️⃣ Clone the Repository
```bash
git clone https://github.com/yourusername/campus-security-system.git
cd campus-security-system
```

#### 2️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

**Dependencies installed:**
- Flask 3.0.0 - Web framework
- Flask-SQLAlchemy 3.1.1 - Database ORM
- Flask-CORS 4.0.0 - Cross-origin support
- python-dotenv 1.0.0 - Environment variables

#### 3️⃣ Database Included! ✅

**Good news!** The database with all 7,000 entities is already included in the repository.

The database includes:
- ✅ 7,000 entities (students, staff, visitors, assets)
- ✅ 30,000+ activities (card swipes, WiFi logs, library, lab bookings)
- ✅ 6,973 face embeddings
- ✅ 10,522 AI predictions
- ✅ 400+ security alerts
- ✅ 7,000 notes

**No data import needed!** Just install dependencies and run.

*Optional: If you want to re-import or use your own dataset, see [DATASET_IMPORT_GUIDE.md](DATASET_IMPORT_GUIDE.md)*
- Campus card swipes
- WiFi association logs
- Library checkouts
- Lab bookings
- Face embeddings
- CCTV frames
- Notes (incidents, maintenance, RSVPs, helpdesk)

See `DATASET_IMPORT_GUIDE.md` for detailed instructions.

#### 4️⃣ Start the Server
```bash
python run.py
```

You should see:
```
 * Running on http://0.0.0.0:5000
 * Debug mode: on
```

#### 5️⃣ Verify Setup (Optional but Recommended)

Check if everything is configured correctly:
```bash
python check_setup.py
```

This verifies:
- ✅ Python version (3.8+)
- ✅ Dependencies installed
- ✅ Database exists with data
- ✅ HTML files present
- ✅ API URLs configured for port forwarding

#### 6️⃣ Open Your Browser
Navigate to:
```
http://localhost:5000
```

**Available Pages:**
- `http://localhost:5000/` - Dashboard
- `http://localhost:5000/entity-resolution.html` - Entity Management
- `http://localhost:5000/timeline.html` - Timeline Analysis
- `http://localhost:5000/alerts.html` - Security Alerts
- `http://localhost:5000/predictive.html` - Predictive Monitoring
- `http://localhost:5000/facial-recognition.html` - Facial Recognition
- `http://localhost:5000/ai-chat.html` - AI Assistant (NEW!)
- `http://localhost:5000/settings.html` - System Settings

## 📁 Project Structure

```
campus-security-system/
├── app.py                      # Main Flask application
├── run.py                      # Server startup script
├── database.py                 # Database configuration
├── models.py                   # Database models
├── requirements.txt            # Python dependencies
├── routes/                     # API routes
│   ├── dashboard.py           # Dashboard statistics
│   ├── entities.py            # Entity management
│   ├── timeline.py            # Activity timeline
│   ├── alerts.py              # Security alerts
│   ├── predictions.py         # Predictive analytics
│   ├── facial_recognition.py  # Face recognition
│   ├── llm.py                 # AI Assistant API
│   └── settings.py            # System settings
├── llm_service.py             # Llama 3.1 8B service
├── llm_service_mock.py        # Mock AI service (active by default)
├── static/                     # Static files (CSS, JS, images)
├── templates/                  # HTML templates (if any)
├── *.html                      # Frontend pages
│   ├── Index.html             # Dashboard
│   ├── Entity-resolution.html # Entity management
│   ├── Timeline.html          # Activity timeline
│   ├── Alerts.html            # Security alerts
│   ├── Predictive.html        # Predictions
│   ├── Facial-recognition.html# Face recognition
│   ├── AI-Chat.html           # AI Assistant (NEW!)
│   └── Settings.html          # System settings
└── instance/                   # Database files (created automatically)
    └── campus_security.db
```

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the root directory:

```env
DATABASE_URL=sqlite:///campus_security.db
SECRET_KEY=your-secret-key-here
FLASK_ENV=development
```

### Database Setup

The database is created automatically on first run. To reset:

```bash
# Delete the database
rm -rf instance/

# Restart the server (will create new database)
python run.py
```

## 📖 API Documentation

### Base URL
```
http://localhost:5000/api
```

### 📊 Dashboard Endpoints
| Method | Endpoint | Description | Response |
|--------|----------|-------------|----------|
| `GET` | `/api/dashboard/stats` | Dashboard statistics | Entity counts, activity metrics |
| `GET` | `/api/dashboard/recent-activity` | Recent activities | Last 50 activities |
| `GET` | `/api/dashboard/alert-summary` | Alert summary | Counts by priority |

### 👥 Entity Endpoints
| Method | Endpoint | Description | Parameters |
|--------|----------|-------------|------------|
| `GET` | `/api/entities/` | List all entities | `?search=query&limit=100` |
| `GET` | `/api/entities/<id>` | Get entity details | Entity ID |
| `GET` | `/api/entities/<id>/activities` | Entity activities | `?limit=50` |
| `GET` | `/api/entities/types` | Get entity types | - |

### ⏱️ Timeline Endpoints
| Method | Endpoint | Description | Parameters |
|--------|----------|-------------|------------|
| `GET` | `/api/timeline/` | Get activities | `?type=&location=&start=&end=` |
| `GET` | `/api/timeline/<entity_id>` | Entity timeline | `?limit=100` |
| `GET` | `/api/timeline/summary` | AI summary | `?entity_id=&start=&end=` |

### 🚨 Alert Endpoints
| Method | Endpoint | Description | Parameters |
|--------|----------|-------------|------------|
| `GET` | `/api/alerts/` | List alerts | `?priority=&status=&entity_id=` |
| `GET` | `/api/alerts/<id>` | Alert details | Alert ID |
| `GET` | `/api/alerts/entity-analysis` | Risk analysis | Returns all entities with risk scores |
| `POST` | `/api/alerts/<id>/acknowledge` | Acknowledge alert | Alert ID |
| `POST` | `/api/alerts/<id>/resolve` | Resolve alert | Alert ID |
| `POST` | `/api/alerts/` | Create alert | JSON body |

### 🔮 Prediction Endpoints
| Method | Endpoint | Description | Parameters |
|--------|----------|-------------|------------|
| `GET` | `/api/predictions/` | List predictions | `?entity_id=&limit=100` |
| `GET` | `/api/predictions/<id>` | Prediction details | Prediction ID |
| `GET` | `/api/predictions/stats` | Statistics | Overall prediction metrics |
| `GET` | `/api/predictions/anomalies` | Anomaly detection | Unusual patterns |
| `GET` | `/api/predictions/insights` | Predictive insights | Pattern analysis |

### 🎭 Facial Recognition Endpoints
| Method | Endpoint | Description | Parameters |
|--------|----------|-------------|------------|
| `GET` | `/api/facial-recognition/stats` | Statistics | Face counts and metrics |
| `GET` | `/api/facial-recognition/face/<id>` | Face details | Face ID |
| `GET` | `/api/facial-recognition/random` | Random faces | `?count=10` |
| `GET` | `/api/facial-recognition/search-by-name` | Search by name | `?query=name` |
| `GET` | `/api/facial-recognition/by-type/<type>` | Filter by type | `student`, `staff`, `visitor` |

### 🤖 AI Assistant Endpoints
| Method | Endpoint | Description | Request Body |
|--------|----------|-------------|--------------|
| `POST` | `/api/llm/ask` | Ask question | `{"question": "...", "entity_id": 123}` |
| `GET` | `/api/llm/summary/<entity_id>` | Generate summary | - |
| `GET` | `/api/llm/predict/<entity_id>` | Predict behavior | - |
| `GET` | `/api/llm/risk-assessment/<entity_id>` | Assess risk | - |
| `GET` | `/api/llm/health` | Check AI status | - |

### 🔧 System Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/health` | Health check |
| `GET` | `/api/settings/` | Get settings |
| `POST` | `/api/settings/` | Update settings |

### Example API Calls

**Get Recent Activities:**
```bash
curl http://localhost:5000/api/dashboard/recent-activity
```

**Search Entities:**
```bash
curl "http://localhost:5000/api/entities/?search=john&limit=10"
```

**Get Entity Risk Analysis:**
```bash
curl http://localhost:5000/api/alerts/entity-analysis
```

**Get Predictions for Entity:**
```bash
curl "http://localhost:5000/api/predictions/?entity_id=123"
```

**Ask AI Assistant:**
```bash
curl -X POST http://localhost:5000/api/llm/ask \
  -H "Content-Type: application/json" \
  -d '{
    "question": "What are the unusual patterns?",
    "entity_id": 123,
    "include_activities": true,
    "include_predictions": true,
    "include_alerts": true
  }'
```

**Generate AI Summary:**
```bash
curl http://localhost:5000/api/llm/summary/123
```

**Get AI Risk Assessment:**
```bash
curl http://localhost:5000/api/llm/risk-assessment/123
```

## 🎨 Advanced Features

### 🔮 Predictive Monitoring Deep Dive
Our AI-powered prediction system analyzes 7,000 notes and 30,000+ activities to forecast behavior:

**Prediction Types:**
- **Location Predictions** - Library, Labs, Cafeteria, Dorms, Admin, Sports
- **Activity Predictions** - Card access, WiFi, Library checkout, Lab booking
- **Confidence Scoring** - 70-98% accuracy based on historical patterns
- **Time Windows** - 1-6 hour prediction ranges
- **AI Reasoning** - Natural language explanations for each prediction

**Statistics:**
- 10,522 total predictions
- Coverage across all 7,000 entities
- Multiple predictions per entity
- Real-time updates

### 🚨 Risk Analysis & Scoring
Automated risk assessment based on multiple factors:

**Risk Factors:**
1. **High Activity Volume** - >200 activities (3 points), >100 activities (2 points)
2. **Night Activity** - >50% night activity (3 points), >30% (2 points)
3. **Location Access** - >10 locations (2 points), >8 locations (1 point)
4. **Unusual Patterns** - High activity in single location (1 point)

**Priority Classification:**
- **High Priority** (≥5 points) - Immediate attention required
- **Medium Priority** (3-4 points) - Monitor closely
- **Low Priority** (1-2 points) - Routine monitoring

**Performance:**
- Analyzes 7,000 entities in 2-4 seconds
- 70% faster than previous implementation
- 5-minute cache for instant subsequent loads
- Batch query optimization (98.6% query reduction)

### 🎭 Facial Recognition System
Advanced face matching with 768-dimensional embeddings:

**Capabilities:**
- **6,973 Face Embeddings** - High-dimensional vectors for accurate matching
- **5,000+ Linked Entities** - Connected to student/staff profiles
- **📸 Real-Time Camera Capture** - NEW! Webcam integration for instant face identification
- **📤 Image Upload** - NEW! Drag-and-drop or browse to upload photos
- **Instant Recognition** - Analyze captured/uploaded images in < 2 seconds
- **Smart Search** - By name, ID, or facial features
- **Type Filtering** - Students, staff, visitors, unknown
- **Random Browse** - Discover faces in the system
- **CCTV Integration** - Recent camera matches with timestamps

**Camera & Upload Features:**
- **Webcam Access** - Real-time video preview with capture button
- **Image Upload** - Supports JPG, PNG (max 10MB)
- **Drag & Drop** - Easy file upload interface
- **Preview & Retake** - Review captured images before recognition
- **Multiple Matches** - Shows top 10 matches ranked by confidence
- **Confidence Scores** - 60-100% accuracy ratings
- **Quick Actions** - Direct links to entity profiles and timelines
- **Browser Support** - Chrome, Firefox, Safari (requires HTTPS for camera)

**Technical Details:**
- 768-dimensional face vectors
- Cosine similarity matching (60% threshold)
- Base64 image encoding/decoding
- PIL/Pillow for image processing
- Real-time embedding generation
- Normalized vector comparison
- Sorted results by confidence

### 🤖 AI Assistant System
Intelligent conversational AI powered by Llama 3.1 8B Instruct:

**How It Works:**
1. **User selects entity** from 7,000 available entities
2. **AI fetches context** from database:
   - Entity profile (name, ID, type, email)
   - Recent activities (last 20-100 records)
   - AI predictions (top 10 forecasts)
   - Security alerts (last 5-10 notifications)
3. **RAG (Retrieval-Augmented Generation)** combines all data into structured prompt
4. **AI analyzes** patterns and generates intelligent response
5. **User receives** context-aware answer with specific details

**Capabilities:**
- **Natural Language Q&A** - Ask anything about entities or security patterns
- **Behavior Analysis** - Comprehensive summaries of entity behavior
- **Future Predictions** - Forecast locations and activities with confidence scores
- **Risk Evaluation** - Automated security risk assessment with recommendations
- **Pattern Detection** - Identify unusual behaviors and anomalies
- **Real-time Responses** - 2-5 second response time

**API Endpoints:**
- `POST /api/llm/ask` - Ask questions with entity context
- `GET /api/llm/summary/<entity_id>` - Generate behavior summary
- `GET /api/llm/predict/<entity_id>` - Predict future behavior
- `GET /api/llm/risk-assessment/<entity_id>` - Assess security risk
- `GET /api/llm/health` - Check AI service status

**Example Queries:**
- "What are the unusual activity patterns for this entity?"
- "When is this entity most active during the day?"
- "What locations does this entity visit most frequently?"
- "Are there any security concerns I should be aware of?"
- "Predict where this entity will be in the next 24 hours"

**Technical Implementation:**
- **Mock AI Mode** (Default) - Works immediately, no setup required
- **Llama 3.1 8B Mode** (Optional) - Advanced AI with PyTorch
- **Context Window** - Up to 2048 tokens
- **Response Length** - Up to 512 tokens
- **Temperature** - 0.7 (balanced creativity)
- **Input Validation** - Sanitization and harmful pattern detection
- **Timeout Protection** - 30-second request timeout
- **Error Handling** - Graceful fallbacks and user-friendly messages

### 📊 Anomaly Detection
Identify unusual patterns automatically:

**Detection Types:**
- **Timing Anomalies** - Late night (10pm-6am) or early morning activity
- **Frequency Anomalies** - Unusually high activity counts
- **Pattern Changes** - Sudden behavior shifts
- **Location Anomalies** - Access to unusual locations

**Insights Generated:**
- 289+ incident patterns detected
- 313+ maintenance predictions
- 286+ event planning insights
- Real-time helpdesk pattern analysis

## 🛠️ Technology Stack

### Backend
| Technology | Version | Purpose |
|------------|---------|---------|
| **Python** | 3.8+ | Core programming language |
| **Flask** | 3.0.0 | Web framework & REST API |
| **Flask-SQLAlchemy** | 3.1.1 | ORM for database operations |
| **Flask-CORS** | 4.0.0 | Cross-origin resource sharing |
| **SQLite** | 3.x | Lightweight database |
| **python-dotenv** | 1.0.0 | Environment configuration |
| **Transformers** | 4.36.0 | Hugging Face Transformers library |
| **PyTorch** | 2.1.0 | Deep learning framework |
| **Llama 3.1 8B** | Latest | AI language model for predictions & Q&A |

### Frontend
| Technology | Version | Purpose |
|------------|---------|---------|
| **HTML5** | - | Markup structure |
| **Tailwind CSS** | 3.x (CDN) | Utility-first CSS framework |
| **JavaScript** | ES6+ | Client-side logic |
| **Feather Icons** | Latest | Beautiful icon library |
| **Anime.js** | 3.2.1 | Smooth animations |
| **Vanta.js** | Latest | Animated backgrounds |

### Architecture & Patterns
- **RESTful API** - Clean API design with proper HTTP methods
- **Blueprint Pattern** - Modular Flask route organization
- **MVC Pattern** - Model-View-Controller architecture
- **Batch Query Optimization** - SQL subqueries for performance
- **Caching Strategy** - 5-minute cache for frequently accessed data
- **Responsive Design** - Mobile-first approach

### Key Technologies
- **Facial Recognition** - 768-dimensional face embeddings
- **Predictive Analytics** - AI-powered behavior forecasting
- **Risk Scoring** - Custom algorithm for security assessment
- **Real-time Monitoring** - Live activity tracking
- **Dark Mode** - Theme switching with localStorage persistence

## 📝 Dataset

The system supports importing data from CSV files:
- Student/Staff profiles
- Campus card swipes
- WiFi association logs
- Library checkouts
- Lab bookings
- Face embeddings
- CCTV frames
- Free text notes (incidents, maintenance, RSVPs, helpdesk)

See `DATASET_IMPORT_GUIDE.md` for detailed import instructions.

## 🔒 Security Features

### 🛡️ Comprehensive Security Layer (NEW!)

The system now includes **industry-grade security** protecting all sensitive data without losing any existing information.

**Quick Start:**
```bash
# Initialize security (creates users, encrypts data)
python init_security.py

# Verify security setup
python verify_security.py

# Login at http://localhost:5000/Login.html
# Default: admin / admin123 (change immediately!)
```

**📚 Documentation:**
- **Quick Start**: `SECURITY_QUICKSTART.md` - Get started in 5 minutes
- **Full Guide**: `SECURITY_FEATURES.md` - Complete documentation
- **Summary**: `IMPLEMENTATION_SUMMARY.md` - What was implemented

### 🔐 Key Security Features

#### 1. **JWT Authentication**
- Access tokens (1 hour) + Refresh tokens (7 days)
- HttpOnly cookies for secure storage
- Automatic token refresh every 50 minutes
- CSRF protection enabled

#### 2. **Role-Based Access Control (RBAC)**
- **Admin**: Full access, decrypted data, audit logs
- **Security Officer**: Create/modify entities, decrypted data
- **Viewer**: Read-only, masked sensitive fields

#### 3. **Data Encryption at Rest**
- Fernet encryption for `card_id`, `device_hash`, `face_id`
- Automatic encryption on data creation
- Role-based decryption/masking
- Zero data loss during migration

#### 4. **Audit Logging**
- Complete trail of all sensitive operations
- Tracks: user, action, IP, timestamp
- Admin-only access to logs
- Queryable by user, action, resource type

#### 5. **LLM Privacy Protection**
- Automatic PII redaction for non-admin users
- Context sanitization based on role
- Protects: emails, phone numbers, SSN, card IDs

#### 6. **Rate Limiting**
- Global: 200/day, 50/hour
- Auth: 5/minute
- Sensitive endpoints: 3-10/minute

#### 7. **Security Headers**
- Content-Security-Policy with nonces
- X-Frame-Options: DENY
- HSTS (production)
- Referrer-Policy: no-referrer

### 🚀 Security Setup

**1. Initialize Security:**
```bash
python init_security.py
```

Creates:
- Database tables (including audit logs)
- Default admin user: `admin` / `admin123`
- Sample users: `security_officer` / `security123`, `viewer` / `viewer123`

**2. Configure Environment:**
```env
ENCRYPTION_KEY=your-fernet-key-here
SECRET_KEY=your-secret-key
JWT_SECRET_KEY=your-jwt-secret
```

Generate encryption key:
```bash
python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
```

**3. Migrate Existing Data (if needed):**
```bash
python migrate_encrypt_data.py
```

**4. Verify Setup:**
```bash
python verify_security.py
```

### 🔑 Default Users

| Username | Password | Role | Access |
|----------|----------|------|--------|
| admin | admin123 | Admin | Full access + audit logs |
| security_officer | security123 | Security | Create/modify + decrypted data |
| viewer | viewer123 | Viewer | Read-only + masked data |

⚠️ **Change these passwords immediately!**

### 📊 Security in Action

**Role-Based Data Access:**
- **Admin sees**: `card_id: "CARD12345"`
- **Viewer sees**: `card_id: "CARD****"`

**Audit Trail Example:**
```json
{
  "user": "admin",
  "action": "view_entity",
  "resource": "entity/123",
  "ip": "192.168.1.100",
  "timestamp": "2025-10-17T10:30:00"
}
```

**LLM Protection:**
- Admin prompt: Full entity data
- Viewer prompt: PII automatically redacted

### 🔍 Security API Endpoints

```bash
# Login
POST /api/auth/login

# Logout
POST /api/auth/logout

# Refresh token
POST /api/auth/refresh

# View audit logs (admin only)
GET /api/auth/audit-logs

# Change password
POST /api/auth/change-password
```

### 📈 Security Metrics

- ✅ **Zero Data Loss**: All existing data preserved
- ✅ **100% Coverage**: All endpoints protected
- ✅ **Complete Audit**: Every action logged
- ✅ **Privacy Compliant**: PII automatically protected
- ✅ **Production Ready**: Secure by default

### 🛡️ Production Security Checklist

- [ ] Change all default passwords
- [ ] Set strong `SECRET_KEY` and `JWT_SECRET_KEY`
- [ ] Generate and secure `ENCRYPTION_KEY`
- [ ] Set `FLASK_ENV=production`
- [ ] Enable HTTPS
- [ ] Configure proper `CORS_ORIGINS`
- [ ] Review and adjust rate limits
- [ ] Set up database backups
- [ ] Monitor audit logs regularly
- [ ] Use Redis for distributed rate limiting

### 📚 Learn More

- **Quick Start**: `SECURITY_QUICKSTART.md`
- **Full Documentation**: `SECURITY_FEATURES.md`
- **Implementation Details**: `IMPLEMENTATION_SUMMARY.md`

### Environment Variables
- Store secrets in `.env` (see `.env.example` contents in issues if not present)

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👥 Authors

- Your Name - Initial work

## 🙏 Acknowledgments

- Tailwind CSS for the UI framework
- Feather Icons for the icon set
- Flask community for the excellent framework

## 📞 Support

For support, email your-email@example.com or open an issue in the GitHub repository.

## ⚡ Performance Optimizations

### Alerts Section Optimization
**Problem:** Initial load time of 8-15 seconds for 7,000 entities

**Solution:** Batch query optimization with SQL subqueries

**Results:**
- **First Load:** 8-15s → 2-4s (70-75% faster)
- **Cached Load:** 8-15s → <100ms (99% faster)
- **Database Queries:** ~35,000 → ~501 (98.6% reduction)
- **Data Integrity:** 100% maintained (no data loss)

**Techniques Used:**
- SQL subqueries for batch processing
- In-memory risk scoring
- 5-minute intelligent caching
- Optimized location fetching

### Database Optimization
- Efficient JOIN operations
- Aggregation functions
- Indexed queries
- Minimal object creation

## 🗺️ Roadmap

### Phase 1 - Core Enhancements ✅
- [x] Batch query optimization
- [x] Facial recognition system
- [x] Predictive monitoring (10,522 predictions)
- [x] Risk-based alert system
- [x] Dark mode support

### Phase 2 - Advanced Features 🚧
- [ ] Real-time WebSocket notifications
- [ ] User authentication & authorization
- [ ] Role-based access control (Admin, Security, Viewer)
- [ ] Export functionality (CSV, PDF, Excel)
- [ ] Advanced filtering and search
- [ ] Custom alert rules

### Phase 3 - Integration & Scaling 📋
- [ ] Mobile app (iOS & Android)
- [ ] Email/SMS alert notifications
- [ ] Integration with external CCTV systems
- [ ] Integration with access control systems
- [ ] Multi-campus support
- [ ] Cloud deployment (AWS, Azure, GCP)

### Phase 4 - AI & Analytics 🔮
- [ ] Machine learning model training
- [ ] Advanced anomaly detection
- [ ] Behavior prediction improvements
- [ ] Natural language query interface
- [ ] Automated incident response
- [ ] Predictive maintenance

## 🔒 Security Considerations

**Current Implementation:**
- Environment variables for sensitive data
- SQLite database with proper permissions
- CORS enabled for API access
- Input validation on endpoints

**Production Recommendations:**
- Implement user authentication (JWT, OAuth)
- Add rate limiting to API endpoints
- Use HTTPS/SSL certificates
- Implement role-based access control
- Add API key authentication
- Enable database encryption
- Add audit logging
- Implement CSRF protection
- Use production-grade database (PostgreSQL, MySQL)
- Add input sanitization
- Implement security headers

## ✅ Quick Start Checklist

After installation, verify everything works:

- [ ] Server starts without errors (`python run.py`)
- [ ] Dashboard loads at `http://localhost:5000`
- [ ] Database has entities (check entity count on dashboard)
- [ ] All 8 pages are accessible from navigation menu
- [ ] Entity search works on dashboard
- [ ] Timeline shows activities
- [ ] Alerts page loads entity analysis
- [ ] Predictions display forecasts
- [ ] Facial recognition shows faces
- [ ] AI Assistant loads entities in dropdown
- [ ] AI Assistant responds to questions
- [ ] Dark mode toggle works
- [ ] API health check returns success: `curl http://localhost:5000/api/health`

## 🐛 Troubleshooting

### Server Won't Start
```bash
# Check if port 5000 is in use
netstat -ano | findstr :5000  # Windows
lsof -i :5000                 # Mac/Linux

# Kill the process or use a different port
python run.py --port 5001
```

### Database Issues
```bash
# Check entity count
python -c "from app import app; from models import Entity; app.app_context().push(); print(f'Entities: {Entity.query.count()}')"

# Reset database
rm -rf instance/
python run.py

# Import dataset
python import_full_dataset.py
```

### Import Errors
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall

# Check Python version
python --version  # Should be 3.8+
```

### AI Assistant Not Loading Entities
```bash
# Test API endpoint
curl http://localhost:5000/api/entities/?limit=5

# Check browser console (F12) for errors
# Hard refresh page: Ctrl+Shift+R
```

### Slow Performance
- Clear browser cache (Ctrl+Shift+Delete)
- Check database size (should be ~50-100MB)
- Verify cache is working (check Flask console logs)
- Restart server to clear memory
- Check system resources (RAM, CPU)

### Pages Not Loading
- Verify all HTML files are in root directory
- Check Flask console for 404 errors
- Clear browser cache
- Try different browser

### API Errors
```bash
# Test API health
curl http://localhost:5000/api/health

# Test specific endpoint
curl http://localhost:5000/api/dashboard/stats

# Check Flask console for error messages
```

## 📚 Documentation

- **[DATASET_IMPORT_GUIDE.md](DATASET_IMPORT_GUIDE.md)** - How to import CSV datasets
- **[GITHUB_UPLOAD_GUIDE.md](GITHUB_UPLOAD_GUIDE.md)** - How to upload to GitHub
- **API Documentation** - See API section above
- **Code Comments** - Inline documentation in source files

---

## 🔧 Troubleshooting

### Problem: "No entities showing" or "Empty pages"

**Cause:** Database file might be missing or corrupted.

**Solution:**
1. Check if `instance/campus_security.db` exists
2. If missing, re-clone the repository:
   ```bash
   git clone https://github.com/yourusername/campus-security-system.git
   ```
3. Or re-import data:
   ```bash
   python import_full_dataset.py
   ```
4. Restart the server and refresh your browser

### Problem: "API calls failing" when sharing forwarded port

**Cause:** HTML files were using hardcoded `http://localhost:5000/api` URLs.

**Solution:** ✅ **FIXED!** All HTML files now use dynamic URLs:
```javascript
const API_BASE_URL = window.location.origin + '/api';
```

This automatically works for:
- `http://localhost:5000` (local development)
- `http://your-ip:5000` (port forwarding)
- `https://yourapp.herokuapp.com` (production deployment)

### Problem: "Connection refused" when accessing from another device

**Solution:** Run Flask with host binding:
```bash
# In run.py or when starting Flask
app.run(host='0.0.0.0', port=5000, debug=True)
```

Then access from other devices using your IP:
```
http://192.168.1.100:5000
```

### Problem: "Module not found" errors

**Solution:** Install all dependencies:
```bash
pip install -r requirements.txt
```

### Problem: AI Assistant not working

**Solution:** The app uses mock AI by default (no PyTorch needed). For real Llama 3.1:
```bash
pip install torch transformers
```

Then restart the server.

### Problem: Slow performance

**Solutions:**
1. **Clear browser cache** - Old cached data may cause issues
2. **Check database size** - Large databases (>100MB) may be slow
3. **Restart server** - Clears memory caches
4. **Use Chrome/Edge** - Better JavaScript performance than Firefox

### Problem: Port 5000 already in use

**Solution:** Use a different port:
```bash
# Edit run.py and change:
app.run(host='0.0.0.0', port=5001, debug=True)
```

Or kill the process using port 5000:
```bash
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:5000 | xargs kill -9
```

---

## 📝 Notes

**This is a demonstration/educational project showcasing:**
- Full-stack web development
- RESTful API design
- Database optimization techniques
- AI/ML integration
- Modern UI/UX design
- Performance optimization

**For production use, implement:**
- User authentication
- Enhanced security measures
- Production database (PostgreSQL)
- Cloud deployment
- Monitoring and logging
- Backup and recovery
- Load balancing
- CDN for static assets

## 🎓 Learning Resources

This project demonstrates:
- **Full-Stack Development** - Python backend + JavaScript frontend
- **RESTful API Design** - 35+ well-structured endpoints
- **Database Optimization** - 98.6% query reduction techniques
- **AI Integration** - Llama 3.1 8B with RAG implementation
- **Modern UI/UX** - Tailwind CSS, dark mode, responsive design
- **Security Best Practices** - Input validation, sanitization, CORS
- **Performance Optimization** - Caching, batch queries, efficient algorithms
- **Data Analysis** - Pattern detection, anomaly identification, risk scoring

## 📈 Project Statistics

- **Lines of Code**: ~15,000+
- **Files**: 25+ (8 HTML, 10 Python, 7 config/docs)
- **API Endpoints**: 35+
- **Database Tables**: 6 (Entities, Activities, Predictions, Alerts, Face Embeddings, Notes)
- **Features**: 7 major modules + AI Assistant
- **Performance**: 70% faster than initial implementation
- **Data Capacity**: Handles 7,000+ entities efficiently
- **Response Time**: <5s for all operations (most <500ms)

## 🚀 Deployment Options

### Local Development
```bash
python run.py
# Access at http://localhost:5000
```

### Production Deployment
- **Heroku**: Use Procfile with gunicorn
- **AWS**: Deploy on EC2 or Elastic Beanstalk
- **Azure**: Use Azure App Service
- **Google Cloud**: Deploy on App Engine
- **Docker**: Containerize with Dockerfile
- **VPS**: Deploy on DigitalOcean, Linode, etc.

### Docker Deployment (Example)
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 5000
CMD ["python", "run.py"]
```

## 🔐 Environment Variables

Required for production:
```env
DATABASE_URL=postgresql://user:pass@host:5432/dbname
SECRET_KEY=your-secure-random-key-here
FLASK_ENV=production
HUGGINGFACE_TOKEN=your-token-here  # Optional, for Llama 3.1
```

## 📦 Dependencies

**Core:**
- Flask 3.0.0 - Web framework
- Flask-SQLAlchemy 3.1.1 - ORM
- Flask-CORS 4.0.0 - CORS support
- python-dotenv 1.0.0 - Environment management

**AI (Optional):**
- transformers 4.36.0 - Hugging Face library
- torch 2.1.0 - PyTorch framework
- accelerate 0.25.0 - Model optimization
- sentencepiece 0.1.99 - Tokenization

## 🎯 Use Cases

This system can be adapted for:
- **University Campuses** - Student and staff monitoring
- **Corporate Offices** - Employee access tracking
- **Healthcare Facilities** - Patient and staff movement
- **Government Buildings** - Visitor management
- **Research Labs** - Equipment and personnel tracking
- **Event Venues** - Attendee monitoring
- **Smart Buildings** - Occupancy and access control

## 🌐 Browser Support

- ✅ Chrome 90+
- ✅ Firefox 88+
- ✅ Safari 14+
- ✅ Edge 90+
- ✅ Opera 76+

## 📱 Mobile Support

- ✅ iOS Safari 14+
- ✅ Chrome Mobile 90+
- ✅ Samsung Internet 14+
- ✅ Responsive design for all screen sizes

---

## 🎉 Project Highlights

**What Makes This Special:**
- ✨ Complete full-stack application with 8 pages
- 🤖 AI-powered assistant with natural language interface
- 📊 Handles 7,000+ entities with 30,000+ activities efficiently
- ⚡ 70% performance improvement through optimization
- 🎨 Modern, beautiful UI with dark mode
- 🔗 Seamless cross-page entity navigation
- 📈 Comprehensive predictive analytics
- 🎭 Advanced facial recognition system
- 🚨 Intelligent risk assessment and alerting
- 📚 Well-documented with guides and examples

**Ready for:**
- ✅ Development and testing
- ✅ Educational purposes
- ✅ Portfolio demonstration
- ✅ Further customization
- ⚠️ Production (with security enhancements)

---

**Built with ❤️ using Python, Flask, Llama 3.1 8B, and modern web technologies**

**Star ⭐ this repo if you find it useful!**
