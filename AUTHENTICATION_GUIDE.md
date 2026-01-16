# Authentication Guide

## How Authentication Works

Your Campus Security System now requires authentication for all pages except the login page.

### Authentication Flow

1. **User visits any page** (e.g., http://localhost:5000/Index.html)
2. **auth.js checks authentication** by calling `/api/auth/profile`
3. **If not authenticated:**
   - User is redirected to `/Login.html`
   - Current page URL is saved in sessionStorage
4. **User logs in:**
   - Credentials sent to `/api/auth/login`
   - Server returns JWT tokens in HttpOnly cookies
   - User is redirected back to the original page
5. **Subsequent API calls:**
   - Browser automatically includes JWT cookies
   - Server validates the token
   - API returns data if authorized

### Why You See 401 Errors

The 401 (Unauthorized) errors you're seeing are **expected and correct**! They mean:

✅ **Security is working** - API endpoints are protected  
✅ **You need to login** - Authentication is required  
✅ **No data leakage** - Unauthenticated users can't access data  

### How to Use the System

#### Step 1: Login
1. Go to http://localhost:5000/Login.html
2. Use one of these accounts:
   - **Admin**: `admin` / `admin123`
   - **Security Officer**: `security_officer` / `security123`
   - **Viewer**: `viewer` / `viewer123`

#### Step 2: Access Protected Pages
After login, you can access:
- Dashboard: http://localhost:5000/Index.html
- Entities: http://localhost:5000/Entity-resolution.html
- Timeline: http://localhost:5000/Timeline.html
- Alerts: http://localhost:5000/Alerts.html
- Predictions: http://localhost:5000/Predictive.html
- Facial Recognition: http://localhost:5000/Facial-recognition.html
- AI Chat: http://localhost:5000/AI-Chat.html
- Settings: http://localhost:5000/Settings.html

#### Step 3: Automatic Token Refresh
- Access tokens expire after 1 hour
- Refresh tokens last 7 days
- auth.js automatically refreshes tokens every 50 minutes
- You stay logged in without interruption

#### Step 4: Logout
- Click your profile icon (top right)
- Select "Logout"
- You'll be redirected to the login page

### Role-Based Access

Different users see different data:

**Admin** (`admin` / `admin123`):
- Full access to all features
- Can view audit logs
- Sees decrypted sensitive data
- Can create/modify entities

**Security Officer** (`security_officer` / `security123`):
- Can create/modify entities
- Sees decrypted sensitive data
- Cannot view audit logs

**Viewer** (`viewer` / `viewer123`):
- Read-only access
- Sees masked sensitive data (e.g., `CARD****`)
- Cannot create or modify data

### Troubleshooting

#### "401 Unauthorized" errors
**Solution**: You need to login first at http://localhost:5000/Login.html

#### "Redirected to login page immediately"
**Solution**: This is correct behavior. Login to access the system.

#### "Can't see sensitive data"
**Solution**: Login as `admin` or `security_officer` to see decrypted data.

#### "Token expired"
**Solution**: The system auto-refreshes tokens. If you see this, just refresh the page.

#### "CSRF token missing"
**Solution**: Make sure cookies are enabled in your browser.

### API Authentication

If you're using the API directly (e.g., with curl or Postman):

#### Login
```bash
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"admin123"}' \
  -c cookies.txt
```

#### Use API with cookies
```bash
curl http://localhost:5000/api/entities \
  -b cookies.txt
```

#### Logout
```bash
curl -X POST http://localhost:5000/api/auth/logout \
  -b cookies.txt
```

### Security Features

✅ **JWT Tokens** - Secure authentication  
✅ **HttpOnly Cookies** - Prevents XSS attacks  
✅ **CSRF Protection** - Prevents cross-site attacks  
✅ **Automatic Refresh** - Seamless user experience  
✅ **Role-Based Access** - Different permissions per role  
✅ **Audit Logging** - Track all actions  
✅ **Rate Limiting** - Prevent brute force attacks  

### Development vs Production

**Development** (current):
- Cookies work over HTTP
- Less strict CSP
- Debug mode enabled

**Production** (when `FLASK_ENV=production`):
- Requires HTTPS
- Strict CSP with nonces
- Secure cookies only
- HSTS enabled

### Next Steps

1. **Login** at http://localhost:5000/Login.html
2. **Explore** the different user roles
3. **Check audit logs** (admin only) at `/api/auth/audit-logs`
4. **Change passwords** in Settings
5. **Read** SECURITY_FEATURES.md for more details

---

**Remember**: The 401 errors are a **good sign** - they mean your security is working! Just login and you're all set. 🔐
