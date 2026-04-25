# Authentication & Dashboard Redirection Fix

## Issues Fixed

### 1. **Redirect Loop (302 Loop)**
**Problem:** Users were caught in an infinite redirect loop between `/login/` and `/lecturer/`

**Cause:**
- When an authenticated user with no valid role tried to access a protected view
- The decorator would redirect to `/login/`
- The login view would call `redirect_by_role()` which would redirect back to `/login/`
- Creating a 302 loop

**Solution:**
- Changed `redirect_by_role()` to redirect to `access_denied` when no role matches
- Added profile existence checking before redirecting
- Improved error messages to clarify the issue

### 2. **Profile Validation**
**Problem:** Users were authenticated but didn't have required profiles (StudentProfile/LecturerProfile)

**Solution:**
- Added profile validation in `get_dashboard_redirect()`
- Lecturers and Students must have their respective profiles created
- Admins don't need profiles (just the admin role)

### 3. **Better Error Messages**
**Problem:** Generic error messages didn't help users understand redirect issues

**Solution:**
- Added specific error messages for missing profiles
- Added messages for invalid roles
- Enhanced decorators to provide context when redirecting

## Testing & Diagnosis

### Step 1: Setup Test Data
```bash
cd Question1
python setup_data.py
```

This creates three test users:
- **Admin:** username=`admin`, password=`admin123`
- **Lecturer:** username=`lecturer`, password=`lecturer123`
- **Student:** username=`student`, password=`student123`

### Step 2: Check System Health
```bash
python manage.py check_auth
```

This command shows:
- All users in the system
- Their roles
- Whether their profiles exist
- Any missing or invalid configurations

### Step 3: Test Login & Redirection
Visit `http://localhost:8000/login/` and test with:

| User | Password | Expected Dashboard |
|------|----------|-------------------|
| admin | admin123 | /admin-panel/ |
| lecturer | lecturer123 | /lecturer/ |
| student | student123 | /student/ |

## Authentication Flow Diagram

```
User submits login form
    ↓
Django authenticates user
    ↓
Login view creates session
    ↓
Call get_dashboard_redirect(user, request)
    ↓
Check user role:
    ├─ Admin → redirect to /admin-panel/
    ├─ Lecturer → check profile exists → /lecturer/ or /access-denied/
    ├─ Student → check profile exists → /student/ or /access-denied/
    └─ No role → show error, redirect to /access-denied/
```

## Files Modified

1. **core/views/auth_views.py**
   - Enhanced `redirect_by_role()` to validate profiles
   - Added `get_dashboard_redirect()` for request context
   - Better error messages

2. **core/decorators.py**
   - Added messages to decorators
   - Improved error context

3. **core/views/lecturer_views.py**
   - Changed profile-not-found redirects to `access_denied`
   - Better error handling

4. **core/views/student_views.py**
   - Changed profile-not-found redirects to `access_denied`
   - Consistent error handling across all views

5. **New: core/management/commands/check_auth.py**
   - Diagnostic tool to verify authentication setup

## Troubleshooting

### Issue: "Lecturer profile not found"
**Solution:** The user has a lecturer role but no LecturerProfile object exists.
```bash
# Check which users are missing profiles
python manage.py check_auth

# Create the missing profile through Django admin
# or add it programmatically
```

### Issue: Still getting 302 loop
**Solution:** Ensure the user has a valid role assigned.
```bash
# Check user roles
python manage.py check_auth

# If role is missing or invalid:
# 1. Go to Django admin: /admin/
# 2. Edit the user and assign a valid role
# 3. For students/lecturers, create the corresponding profile
```

### Issue: Users can login but immediately logout
**Solution:** This might be a session/CSRF issue.
- Clear browser cookies
- Make sure DEBUG=True in settings (or cookies are properly set in production)
- Check CSRF middleware is enabled

## Testing URLs

After authentication:
- Admin: http://localhost:8000/admin-panel/
- Lecturer: http://localhost:8000/lecturer/
- Student: http://localhost:8000/student/
- Logout: http://localhost:8000/logout/

## Additional Notes

- All dashboard URLs are now properly protected by role-based decorators
- Profile existence is validated before rendering dashboards
- Error messages are clear and actionable
- The system prevents redirect loops through proper role and profile validation
