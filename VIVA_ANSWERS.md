# Hospital Management System - Viva Questions & Answers

## Level 1 Theory Questions

### 1. What is Role-Based Access Control (RBAC)?

**Answer:**
Role-Based Access Control (RBAC) is a security model that restricts system access based on user roles. In this Hospital Management System, RBAC is implemented as follows:

- **Three Roles:** `admin`, `doctor`, and `patient`
- **Role Storage:** Each user has a `role` field in the `users` table (see `models.py` line 11)
- **JWT Integration:** Roles are stored in JWT tokens as additional claims during login (see `auth_routes.py` line 52)
- **Route Protection:** Each route checks the user's role before allowing access:
  - Admin routes (`admin_routes.py`) verify `user_role == 'admin'`
  - Doctor routes (`doctor_routes.py`) verify `user_role == 'doctor'`
  - Patient routes (`patient_routes.py`) verify `user_role == 'patient'`

**Example from code:**
```python
# From admin_routes.py
user_role = claims.get('role')
if user_role != 'admin':
    return jsonify({'error': 'Admin access required'}), 403
```

**Benefits:**
- Prevents unauthorized access to sensitive endpoints
- Ensures doctors can't access admin functions
- Patients can only access their own data
- Centralized permission management

---

### 2. What is the difference between GET and POST requests?

**Answer:**

| Aspect | GET | POST |
|--------|-----|------|
| **Purpose** | Retrieve data | Create/Submit data |
| **Data in URL** | Yes (query parameters) | No (in request body) |
| **Data Visibility** | Visible in URL | Hidden in body |
| **Caching** | Can be cached | Not cached |
| **Idempotent** | Yes (same request = same result) | No (can create duplicates) |
| **Size Limit** | Limited (~2048 chars) | No limit |
| **Browser History** | Stored | Not stored |
| **Security** | Less secure (data exposed) | More secure |

**Examples from this project:**

**GET Request** (Retrieving data):
```python
# From appointment_routes.py
@bp.route('/<int:appointment_id>', methods=['GET'])
def get_appointment(appointment_id):
    appointment = Appointment.query.get_or_404(appointment_id)
    return jsonify({...})
```

**POST Request** (Creating data):
```python
# From appointment_routes.py
@bp.route('/', methods=['POST'])
def create_appointment():
    data = request.get_json()  # Data comes from request body
    appointment = Appointment(...)
    db.session.add(appointment)
    db.session.commit()
```

---

### 3. What is an ORM (Object Relational Mapper)?

**Answer:**
An ORM (Object Relational Mapper) is a programming technique that converts data between incompatible type systems using object-oriented programming languages. It creates a "virtual object database" that can be used from within the programming language.

**Key Concepts:**
- **Maps** database tables to Python classes
- **Converts** Python objects to SQL queries automatically
- **Eliminates** need to write raw SQL
- **Provides** abstraction layer between code and database

**Example:**
Instead of writing:
```sql
SELECT * FROM users WHERE email = 'user@example.com';
```

You write:
```python
user = User.query.filter_by(email='user@example.com').first()
```

**Benefits:**
- Database-agnostic code (can switch from SQLite to PostgreSQL easily)
- Type safety and autocomplete
- Prevents SQL injection attacks
- Easier to maintain and understand

---

### 4. What is SQLAlchemy?

**Answer:**
SQLAlchemy is a popular Python ORM library used in this project. It provides:

1. **Core:** SQL expression language
2. **ORM:** Object-relational mapping layer
3. **Engine:** Database connection management

**In this project:**
- Imported as `from app import db` (where `db = SQLAlchemy()`)
- Used to define models (User, Doctor, Patient, etc.)
- Handles database operations (queries, inserts, updates)

**Example from models.py:**
```python
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    role = db.Column(db.String(20), nullable=False)
```

---

### 5. What is db.Model in SQLAlchemy?

**Answer:**
`db.Model` is the base class that all database models inherit from in SQLAlchemy. It provides:

- **Table Definition:** Automatically creates database tables
- **Query Interface:** Provides methods like `query.filter_by()`, `query.get()`
- **Relationship Management:** Handles foreign keys and relationships
- **Session Management:** Tracks changes for commits/rollbacks

**In this project:**
```python
from app import db

class User(db.Model):
    __tablename__ = 'users'  # Table name
    id = db.Column(...)       # Column definition
```

**Why inherit from db.Model:**
- Provides all ORM functionality
- Enables `User.query` syntax
- Handles database schema creation
- Manages object lifecycle (create, read, update, delete)

---

### 6. What is a foreign key and why is it used?

**Answer:**
A foreign key is a column (or set of columns) in a table that references the primary key of another table. It establishes a relationship between tables.

**In this project:**

**Example 1: Doctor → User**
```python
class Doctor(db.Model):
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    user = db.relationship('User', backref=db.backref('doctor', uselist=False))
```

**Example 2: Appointment → Patient & Doctor**
```python
class Appointment(db.Model):
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.id'), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey('doctors.id'), nullable=False)
```

**Why use foreign keys:**
1. **Referential Integrity:** Prevents orphaned records (can't delete a user if doctors reference it)
2. **Data Consistency:** Ensures relationships are valid
3. **Cascading Operations:** Can automatically delete related records
4. **Query Efficiency:** Enables JOIN operations
5. **Documentation:** Makes relationships explicit in code

**Real-world benefit:**
- Prevents booking appointments with non-existent doctors
- Ensures every appointment has a valid patient and doctor

---

## Level 1 Coding Task

### Modify the existing code to move a button to the top of the page

**Answer:**
To move a button to the top of a Vue component, you can:

**Method 1: Change HTML structure order**
```vue
<template>
  <div>
    <!-- Move button here (top) -->
    <button class="btn btn-primary">My Button</button>
    
    <!-- Other content below -->
    <div>Content here</div>
  </div>
</template>
```

**Method 2: Use CSS flexbox/grid**
```vue
<template>
  <div class="container" style="display: flex; flex-direction: column;">
    <button class="btn btn-primary" style="order: -1;">My Button</button>
    <div>Content here</div>
  </div>
</template>
```

**Method 3: Use CSS positioning**
```vue
<style scoped>
.top-button {
  position: absolute;
  top: 0;
  right: 0; /* or left: 0; */
}
</style>
```

**Example from Register.vue:**
The register button is already at the bottom. To move it to top:
```vue
<!-- Current structure -->
<form>
  <div>Fields...</div>
  <button>Register</button>  <!-- Currently at bottom -->
</form>

<!-- Modified structure -->
<form>
  <button>Register</button>  <!-- Moved to top -->
  <div>Fields...</div>
</form>
```

---

## Level 2 Theory Questions

### 1. What is the difference between a client-server architecture and a distributed system?

**Answer:**

| Aspect | Client-Server | Distributed System |
|--------|---------------|-------------------|
| **Structure** | Two-tier (client + server) | Multi-tier (multiple nodes) |
| **Components** | Client requests, server responds | Multiple interconnected nodes |
| **Communication** | Direct client-server | Node-to-node communication |
| **Scalability** | Limited (single server bottleneck) | Highly scalable (horizontal scaling) |
| **Failure** | Single point of failure | Fault-tolerant (nodes can fail) |
| **Complexity** | Simpler | More complex |
| **Examples** | Web browser + Web server | Cloud computing, microservices |

**This project uses Client-Server:**
- **Client:** Vue.js frontend (browser)
- **Server:** Flask backend (Python)
- **Communication:** HTTP/REST API
- **Database:** SQLite (on server)

**If it were distributed:**
- Multiple Flask instances (load balanced)
- Redis for shared state
- Multiple database replicas
- Microservices architecture

---

### 2. What is the difference between cell padding and cell spacing in CSS?

**Answer:**

**Cell Padding:**
- **Definition:** Space **inside** a table cell (between cell border and content)
- **CSS Property:** `padding`
- **Effect:** Increases internal space of each cell
- **Example:**
```css
td {
  padding: 10px; /* 10px space inside each cell */
}
```

**Cell Spacing:**
- **Definition:** Space **between** table cells (between cell borders)
- **CSS Property:** `border-spacing` (modern) or `cellspacing` (HTML attribute)
- **Effect:** Increases gap between adjacent cells
- **Example:**
```css
table {
  border-spacing: 5px; /* 5px gap between cells */
}
```

**Visual Difference:**
```
Cell Padding (inside):
┌─────────────┐
│   Content   │  ← padding creates space here
└─────────────┘

Cell Spacing (between):
┌─────┐  ← spacing →  ┌─────┐
│Cell1│     gap       │Cell2│
└─────┘               └─────┘
```

**Note:** `cellspacing` is deprecated HTML attribute. Use CSS `border-spacing` instead.

---

### 3. What is ORM? Explain with an example.

**Answer:**
ORM (Object Relational Mapper) maps database tables to programming language objects.

**Example from this project:**

**Database Table (users):**
```
id | email              | password_hash | role
---|--------------------|---------------|------
1  | admin@hospital.com | $2b$12$...   | admin
2  | dr.sharma@...      | $2b$12$...   | doctor
```

**ORM Model (Python Class):**
```python
class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False)
```

**Using ORM (instead of SQL):**

**Without ORM (Raw SQL):**
```python
cursor.execute("SELECT * FROM users WHERE email = ?", (email,))
row = cursor.fetchone()
user = {
    'id': row[0],
    'email': row[1],
    'role': row[3]
}
```

**With ORM:**
```python
user = User.query.filter_by(email=email).first()
print(user.email)  # Direct attribute access
print(user.role)   # No need to know column positions
```

**Creating Records:**

**Without ORM:**
```python
cursor.execute(
    "INSERT INTO users (email, password_hash, role) VALUES (?, ?, ?)",
    (email, pwd_hash, role)
)
```

**With ORM:**
```python
new_user = User(email=email, role=role)
new_user.set_password(password)
db.session.add(new_user)
db.session.commit()
```

**Benefits:**
- Type safety
- Autocomplete support
- Database-agnostic code
- Automatic relationship handling

---

### 4. Explain the complete models.py file from your project.

**Answer:**

The `models.py` file defines all database models using SQLAlchemy ORM. Here's a breakdown:

**1. User Model (Lines 5-19)**
```python
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False)  # admin, doctor, patient
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
```
- **Purpose:** Authentication and authorization
- **Relationships:** One-to-one with Doctor/Patient (via `user_id` foreign key)
- **Methods:** `set_password()`, `check_password()` for secure password handling

**2. Doctor Model (Lines 21-38)**
```python
class Doctor(db.Model):
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    specialization = db.Column(db.String(100), nullable=False, index=True)
    # ... other fields
    user = db.relationship('User', backref=db.backref('doctor', uselist=False))
    appointments = db.relationship('Appointment', backref='doctor', lazy='dynamic')
```
- **Purpose:** Doctor profile information
- **Foreign Key:** `user_id` → `users.id`
- **Relationships:** 
  - One-to-one with User
  - One-to-many with Appointments

**3. Patient Model (Lines 40-55)**
```python
class Patient(db.Model):
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    age = db.Column(db.Integer)
    gender = db.Column(db.String(10))
    # ... medical information
    user = db.relationship('User', backref=db.backref('patient', uselist=False))
    appointments = db.relationship('Appointment', backref='patient', lazy='dynamic')
```
- **Purpose:** Patient profile and medical information
- **Relationships:** Similar to Doctor model

**4. Department Model (Lines 57-63)**
- Stores medical departments (Cardiology, Neurology, etc.)

**5. DoctorAvailability Model (Lines 65-75)**
- Stores doctor's available time slots
- Links to Doctor via `doctor_id` foreign key

**6. Appointment Model (Lines 77-90)**
```python
class Appointment(db.Model):
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.id'), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey('doctors.id'), nullable=False)
    appointment_date = db.Column(db.Date, nullable=False, index=True)
    appointment_time = db.Column(db.Time, nullable=False)
    status = db.Column(db.String(20), default='booked')  # booked, completed, cancelled
```
- **Purpose:** Appointment bookings
- **Foreign Keys:** Links Patient and Doctor
- **Status:** Tracks appointment lifecycle

**7. Treatment Model (Lines 92-102)**
- Stores diagnosis, prescriptions, and treatment notes
- One-to-one with Appointment (`appointment_id` is unique)

**8. Medicine Model (Lines 104-118)**
- Inventory management for medicines
- Tracks stock, expiry, pricing

**Key Design Patterns:**
- **Foreign Keys:** Establish relationships between tables
- **backref:** Creates reverse relationships (e.g., `user.doctor`)
- **lazy='dynamic':** Returns query objects instead of lists (for filtering)
- **Indexes:** On frequently queried fields (`email`, `specialization`, `appointment_date`)

---

### 5. What is db.Model and why do we inherit from it?

**Answer:**

`db.Model` is SQLAlchemy's declarative base class that provides ORM functionality.

**What it provides:**

1. **Table Creation:**
   - Automatically creates database tables based on class definition
   - Handles schema generation

2. **Query Interface:**
   ```python
   User.query.filter_by(email='test@example.com').first()
   User.query.get(1)
   User.query.all()
   ```

3. **Session Management:**
   - Tracks object changes
   - Handles commits and rollbacks
   ```python
   user = User(email='test@example.com')
   db.session.add(user)  # Tracks this object
   db.session.commit()    # Saves to database
   ```

4. **Relationship Handling:**
   - Manages foreign keys
   - Provides relationship navigation
   ```python
   doctor = Doctor.query.get(1)
   print(doctor.user.email)  # Access related User
   ```

5. **Type Conversion:**
   - Converts Python types to SQL types
   - Handles datetime, boolean, etc.

**Why inherit from it:**
- **Required:** Without inheritance, SQLAlchemy won't recognize it as a model
- **Functionality:** Provides all ORM features
- **Convention:** Standard practice in SQLAlchemy
- **Integration:** Works with Flask-SQLAlchemy's `db` instance

**Example:**
```python
# Without db.Model (won't work as ORM model)
class User:
    id = 1  # Just a Python class, not a database model

# With db.Model (proper ORM model)
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)  # Database column
```

---

### 6. How did you implement Celery in your project?

**Answer:**

Celery is implemented for background task processing and scheduled jobs.

**1. Configuration (worker.py):**
```python
celery = Celery(
    'Application Jobs',
    broker_url='redis://localhost:6379/1',      # Task queue
    result_backend='redis://localhost:6379/2',  # Results storage
    broker_connection_retry_on_startup=True,
    CELERY_TIMEZONE="Asia/Kolkata"
)
```

**2. Task Definition (run.py):**
```python
@celery.task
def send_appointment_reminders():
    # Sends daily reminders to patients
    # Runs at 15:28 PM daily
    pass

@celery.task
def send_monthly_reports():
    # Sends monthly activity reports to doctors
    # Runs at 15:29 PM daily (but only executes on 1st of month)
    pass

@celery.task
def export_treatment_csv_async(patient_id):
    # Async CSV export for patients
    # Called on-demand or scheduled
    pass
```

**3. Scheduled Tasks (run.py - setup_periodic_tasks):**
```python
def setup_periodic_tasks(celery):
    celery.conf.beat_schedule = {
        'daily-reminders': {
            'task': 'run.send_appointment_reminders',
            'schedule': crontab(hour=15, minute=28),  # 3:28 PM daily
        },
        'monthly-reports': {
            'task': 'run.send_monthly_reports',
            'schedule': crontab(hour=15, minute=29),  # 3:29 PM daily
        },
        'csv-exports': {
            'task': 'run.send_csv_exports',
            'schedule': crontab(hour=15, minute=30),  # 3:30 PM daily
        }
    }
```

**4. Running Celery:**
- **Worker:** `celery -A worker worker --loglevel=info` (processes tasks)
- **Beat:** `celery -A worker beat --loglevel=info` (schedules tasks)

**5. Usage in Routes:**
```python
# Async task execution
export_treatment_csv_async.delay(patient_id)  # Non-blocking
```

**Benefits:**
- **Non-blocking:** Long-running tasks don't freeze the web server
- **Scheduled:** Automated daily/monthly tasks
- **Scalable:** Can run multiple workers
- **Reliable:** Tasks are queued and retried on failure

**Components:**
- **Redis:** Message broker and result backend
- **Celery Worker:** Executes tasks
- **Celery Beat:** Scheduler for periodic tasks

---

### 7. When a new booking is created, explain how APIs and routes work together (end-to-end flow).

**Answer:**

**Complete Flow for Creating an Appointment:**

**1. Frontend (Vue.js) - User Action:**
```javascript
// User fills form and clicks "Book Appointment"
// Frontend sends POST request
axios.post('/api/appointments', {
  doctor_id: 1,
  appointment_date: '2024-12-20',
  appointment_time: '14:00',
  disease_category: 'Fever'
})
```

**2. HTTP Request:**
- **Method:** POST
- **URL:** `http://localhost:5000/api/appointments`
- **Headers:** `Authorization: Bearer <JWT_TOKEN>`
- **Body:** JSON data with appointment details

**3. Flask Route Registration (app/__init__.py):**
```python
from app.routes.appointment_routes import bp as appointment_bp
app.register_blueprint(appointment_bp)
```
- Blueprint registered with prefix `/api/appointments`

**4. Route Handler (appointment_routes.py - Line 10):**
```python
@bp.route('/', methods=['POST'])
@jwt_required()  # Authentication check
def create_appointment():
```

**5. Authentication (JWT):**
- `@jwt_required()` decorator validates token
- Extracts user identity: `current_user = get_jwt_identity()`
- Gets user role from JWT claims

**6. Request Validation:**
```python
# Validate required fields
if not data.get('doctor_id'):
    return jsonify({'error': 'Missing doctor_id'}), 400

# Parse dates
appointment_date = datetime.strptime(data['appointment_date'], '%Y-%m-%d').date()
```

**7. Business Logic Checks:**
```python
# Check for duplicate appointments
existing_appointment = Appointment.query.filter_by(
    doctor_id=data['doctor_id'],
    appointment_date=appointment_date,
    appointment_time=appointment_time
).filter(Appointment.status != 'cancelled').first()

if existing_appointment:
    return jsonify({'error': 'Time slot already booked'}), 409
```

**8. Database Operations:**
```python
# Get patient record
patient = Patient.query.filter_by(user_id=user_id).first()

# Create appointment object
appointment = Appointment(
    patient_id=patient.id,
    doctor_id=data['doctor_id'],
    appointment_date=appointment_date,
    appointment_time=appointment_time,
    status='booked'
)

# Save to database
db.session.add(appointment)
db.session.commit()
```

**9. Cache Invalidation:**
```python
cache.clear()  # Clear Redis cache for updated data
```

**10. Response:**
```python
return jsonify({
    'message': 'Appointment booked successfully',
    'appointment_id': appointment.id
}), 201
```

**11. Frontend Receives Response:**
```javascript
// Success response
{
  message: 'Appointment booked successfully',
  appointment_id: 123
}
// Frontend shows success message and updates UI
```

**Complete Flow Diagram:**
```
User (Browser)
    ↓
Vue.js Component (Frontend)
    ↓ POST /api/appointments
    ↓ JWT Token in Header
Flask App (Backend)
    ↓
JWT Authentication Middleware
    ↓ Valid Token?
Route Handler (appointment_routes.py)
    ↓
Request Validation
    ↓ Valid Data?
Business Logic Checks
    ↓ Duplicate? Available?
Database Operations (SQLAlchemy)
    ↓
SQLite Database
    ↓ Commit
Cache Invalidation (Redis)
    ↓
JSON Response
    ↓
Frontend Updates UI
```

**Key Components:**
- **Blueprint:** Organizes routes (`appointment_routes.py`)
- **Decorators:** `@jwt_required()` for auth, `@bp.route()` for URL mapping
- **ORM:** SQLAlchemy handles database operations
- **Session:** `db.session` manages transactions
- **Error Handling:** Try-except blocks with proper HTTP status codes

---

### 8. What is the difference between backref and back_populates in SQLAlchemy?

**Answer:**

Both establish bidirectional relationships, but work differently:

**backref (One-way definition):**
```python
class Doctor(db.Model):
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    user = db.relationship('User', backref=db.backref('doctor', uselist=False))
    # ↑ Defines relationship on Doctor
    # ↓ Automatically creates 'doctor' attribute on User
```

**Usage:**
```python
doctor = Doctor.query.get(1)
user = doctor.user  # Direct access

user = User.query.get(1)
doctor = user.doctor  # Backref creates this automatically
```

**back_populates (Two-way definition):**
```python
class Doctor(db.Model):
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    user = db.relationship('User', back_populates='doctor')

class User(db.Model):
    doctor = db.relationship('Doctor', back_populates='user')
    # ↑ Must define on both sides
```

**Usage:**
```python
# Same as backref, but both sides must be defined
doctor = Doctor.query.get(1)
user = doctor.user

user = User.query.get(1)
doctor = user.doctor
```

**Key Differences:**

| Aspect | backref | back_populates |
|--------|---------|----------------|
| **Definition** | Define on one side only | Define on both sides |
| **Code Location** | Single place | Two places |
| **Flexibility** | Less flexible | More flexible |
| **Use Case** | Simple relationships | Complex relationships with custom options |
| **Performance** | Same | Same |

**When to use which:**

**Use backref when:**
- Simple one-to-one or one-to-many relationship
- Don't need custom options on reverse side
- Want less code

**Use back_populates when:**
- Need different options on each side
- Want explicit control
- Complex relationships with multiple relationships

**Example from this project:**
```python
# Using backref (simpler)
class Doctor(db.Model):
    user = db.relationship('User', backref=db.backref('doctor', uselist=False))

# Equivalent with back_populates (more explicit)
class Doctor(db.Model):
    user = db.relationship('User', back_populates='doctor')

class User(db.Model):
    doctor = db.relationship('Doctor', back_populates='user', uselist=False)
```

---

## Level 2 Coding Questions

### 1. Change the color of a button

**Answer:**

**Method 1: Inline Style (Vue)**
```vue
<template>
  <button style="background-color: #ff0000; color: white;">Click Me</button>
</template>
```

**Method 2: CSS Class**
```vue
<template>
  <button class="btn-custom">Click Me</button>
</template>

<style scoped>
.btn-custom {
  background-color: #28a745; /* Green */
  color: white;
  border: none;
  padding: 10px 20px;
}
</style>
```

**Method 3: Bootstrap Classes**
```vue
<template>
  <button class="btn btn-success">Success Button</button>
  <button class="btn btn-danger">Danger Button</button>
  <button class="btn btn-primary">Primary Button</button>
</template>
```

**Method 4: Dynamic Binding**
```vue
<template>
  <button :style="{ backgroundColor: buttonColor }">Click Me</button>
</template>

<script>
export default {
  data() {
    return {
      buttonColor: '#007bff' // Blue
    }
  }
}
</script>
```

**Example from Register.vue:**
```vue
<!-- Current button -->
<button type="submit" class="btn btn-primary w-100 py-2 fw-semibold">
  Register
</button>

<!-- Changed to green -->
<button type="submit" class="btn btn-success w-100 py-2 fw-semibold">
  Register
</button>

<!-- Or custom color -->
<button type="submit" class="btn w-100 py-2 fw-semibold" style="background-color: #ff6b6b;">
  Register
</button>
```

---

### 2. Move the "Sign Up" button to the right side of the page

**Answer:**

**Method 1: Flexbox (Recommended)**
```vue
<template>
  <div class="button-container">
    <button class="btn btn-primary">Sign Up</button>
  </div>
</template>

<style scoped>
.button-container {
  display: flex;
  justify-content: flex-end; /* Right align */
  /* OR */
  justify-content: space-between; /* If other elements */
}
</style>
```

**Method 2: Float (Legacy)**
```vue
<style scoped>
.signup-button {
  float: right;
}
</style>
```

**Method 3: Absolute Positioning**
```vue
<template>
  <div style="position: relative;">
    <button class="btn btn-primary" style="position: absolute; right: 0;">
      Sign Up
    </button>
  </div>
</template>
```

**Method 4: Bootstrap Utilities**
```vue
<template>
  <div class="d-flex justify-content-end">
    <button class="btn btn-primary">Sign Up</button>
  </div>
  
  <!-- OR -->
  <button class="btn btn-primary ms-auto">Sign Up</button>
</template>
```

**Example from Register.vue:**
Currently the register button is full width. To move "Sign Up" link to right:

```vue
<!-- Current -->
<p class="text-center text-secondary mt-4 small">
  Already have an account? 
  <a href="#" @click.prevent="goToLogin" class="text-primary">Login</a>
</p>

<!-- Modified - Move Sign Up to right -->
<div class="d-flex justify-content-between align-items-center mt-4">
  <p class="text-secondary small mb-0">
    Already have an account? 
    <a href="#" @click.prevent="goToLogin" class="text-primary">Login</a>
  </p>
  <button class="btn btn-outline-primary">Sign Up</button>
</div>
```

**Or if there's a separate Sign Up button:**
```vue
<div class="d-flex justify-content-end">
  <button class="btn btn-primary">Sign Up</button>
</div>
```

---

### 3. How would you display all users' data? (Only explain the thought process, no code required.)

**Answer:**

**Thought Process:**

**1. Backend Route Design:**
- Create a new route: `GET /api/admin/users` (admin-only access)
- Add `@jwt_required()` and role check for admin
- Query all users: `User.query.all()` or `User.query.filter_by(is_active=True).all()`
- Include related data (doctor/patient profiles) using joins or relationships
- Return JSON response with user list

**2. Data Structure:**
- Include: id, email, role, is_active, created_at
- For doctors: include name, specialization from Doctor model
- For patients: include name, age, contact from Patient model
- Use SQLAlchemy relationships: `user.doctor` or `user.patient`

**3. Frontend Component:**
- Create `AdminUsers.vue` component
- Add route in `router/index.js`: `/admin/users`
- Fetch data on component mount using `axios.get('/api/admin/users')`
- Store in component state (reactive data)

**4. Display Options:**
- **Table View:** Use Bootstrap table or custom table component
- **Cards:** Display each user as a card
- **List:** Simple list view with user details

**5. Features to Consider:**
- **Pagination:** If many users, implement pagination
- **Search/Filter:** Filter by role, active status
- **Sorting:** Sort by name, email, created date
- **Actions:** Edit, deactivate, delete buttons
- **Loading State:** Show spinner while fetching
- **Error Handling:** Display error messages if API fails

**6. Security:**
- Ensure only admins can access this endpoint
- Don't expose password hashes
- Validate JWT token on every request

**7. Performance:**
- Use eager loading to avoid N+1 queries
- Consider caching if user data doesn't change frequently
- Implement pagination for large datasets

**8. User Experience:**
- Show loading indicator
- Display empty state if no users
- Provide feedback on actions (success/error messages)
- Make it responsive for mobile devices

**Implementation Steps:**
1. Backend: Create route in `admin_routes.py`
2. Backend: Query users with relationships
3. Backend: Return JSON response
4. Frontend: Create component
5. Frontend: Add route
6. Frontend: Fetch and display data
7. Frontend: Add styling and interactions

**Example Route Structure:**
```
GET /api/admin/users
  → Returns: [{ id, email, role, name, is_active, ... }, ...]
  
GET /api/admin/users?role=doctor
  → Filter by role
  
GET /api/admin/users?search=john
  → Search by name/email
```

---

## Summary

This document covers all viva questions with answers based on the actual Hospital Management System codebase. Key topics include:

- **RBAC:** Implemented via JWT claims and route-level checks
- **HTTP Methods:** GET for retrieval, POST for creation
- **ORM/SQLAlchemy:** Used throughout for database operations
- **Models:** 8 models with foreign key relationships
- **Celery:** Background tasks and scheduled jobs
- **API Flow:** Complete request-response cycle explained
- **Relationships:** backref vs back_populates differences
- **UI Tasks:** Button styling and positioning examples

All answers are based on the actual implementation in the codebase.

---

## Postman API Testing Guide

### How to Test APIs in Postman

**Base URL:** `http://localhost:5000`

**Step-by-Step Process:**

1. **Open Postman** → Click **New** → **HTTP Request**

2. **Enter API URL:**
   - Example: `http://localhost:5000/api/auth/login`

3. **Select HTTP Method:**
   - **GET** → Fetch data (no body needed)
   - **POST** → Create/send data (requires body)
   - **PUT** → Update data (requires body)
   - **DELETE** → Delete data (no body needed)

4. **Add Headers:**
   - **Content-Type:** `application/json` (for POST/PUT)
   - **Authorization:** `Bearer <token>` (for protected routes)

5. **Add Body (for POST/PUT):**
   - Select **Body** tab
   - Choose **raw**
   - Select **JSON** from dropdown
   - Enter JSON data:
   ```json
   {
     "email": "admin@hospital.com",
     "password": "admin123"
   }
   ```

6. **Click Send**

7. **Check Response:**
   - **Status Code:** 200 (success), 201 (created), 400 (bad request), 401 (unauthorized), 403 (forbidden)
   - **Response Body:** JSON data returned
   - **Response Time:** Should be < 1 second

### Example API Calls:

**1. Login (No Auth Required):**
```
POST http://localhost:5000/api/auth/login
Headers: Content-Type: application/json
Body: {
  "email": "admin@hospital.com",
  "password": "admin123"
}
```

**2. Get Dashboard (Auth Required):**
```
GET http://localhost:5000/api/admin/dashboard
Headers: 
  - Authorization: Bearer <token_from_login>
  - Content-Type: application/json
```

**3. Create Appointment:**
```
POST http://localhost:5000/api/appointments
Headers:
  - Authorization: Bearer <patient_token>
  - Content-Type: application/json
Body: {
  "doctor_id": 1,
  "appointment_date": "2024-12-20",
  "appointment_time": "14:00",
  "disease_category": "Fever"
}
```

### Complete API List:

See `POSTMAN_TESTING_GUIDE.md` for all 32+ endpoints with detailed examples, request/response formats, and testing workflows.

**Key Endpoints:**
- Authentication: `/api/auth/login`, `/api/auth/register`, `/api/auth/me`
- Appointments: `/api/appointments` (POST, GET, PUT)
- Doctor: `/api/doctor/dashboard`, `/api/doctor/appointments`
- Patient: `/api/patient/dashboard`, `/api/patient/appointments`
- Admin: `/api/admin/dashboard`, `/api/admin/doctors`, `/api/admin/patients`
- Search: `/api/search/doctors`, `/api/search/patients`

**✅ Used to test backend APIs before frontend integration.**

