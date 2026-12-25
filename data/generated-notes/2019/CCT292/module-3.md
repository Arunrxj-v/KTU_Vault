# Secure Mobile Application Development (CCT292) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers how an Android app stores data: internal and external storage with secure file management, SQLite table structure and CRUD operations, secure database practices, and content providers for controlled data sharing. It ends with the 2013 Evernote breach as a case study in storage security.

## Internal and external storage
- **Internal storage** (/data/data/<package>/ or filesDir/cacheDir) is private to the app, wiped on uninstall, and protected by the sandbox and file permissions - the default for sensitive data.
- **External storage** (shared or app-specific) is world-readable in many configurations, may be removable, and persists after uninstall; use it for media and large non-sensitive files.
- Scoped storage and MediaStore restrict broad access on modern Android versions.
- Space management: query available space (StatFs), handle low-storage conditions, and clean caches.

## Secure file management
- Saving: open FileOutputStream / SharedPreferences with MODE_PRIVATE (or EncryptedSharedPreferences); never store secrets in plain files.
- Deleting: close streams first, delete only the app's own files, and securely clear sensitive data where feasible.
- Querying space: StatFs gives block size, free and available blocks; choose storage location by size and sensitivity.
- Encrypt sensitive files with Android Keystore-backed keys (AES-GCM), validate file paths to prevent path traversal, and avoid external storage for credentials or tokens.

## SQLite: table structure and CRUD
- SQLite is a lightweight, embedded relational database available on every Android device; a helper class (SQLiteOpenHelper) manages creation, schema versioning and upgrades.
- Table structure: CREATE TABLE notes(id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL, body TEXT, created INTEGER); indexes speed up lookups on frequently queried columns.
- **CRUD:** Insert (ContentValues + insert), Read (query/rawQuery with projection, selection, selectionArgs, order), Update (update with where clause), Delete (delete with where clause); use transactions for multi-step changes.

## Secure SQLite operations
- Use parameterized queries / selectionArgs to prevent SQL injection; never concatenate user input into SQL.
- Store only necessary data; encrypt sensitive columns or the whole database (SQLCipher), keep the database in internal storage, and back up carefully.
- Validate and sanitize input, enforce least privilege, and clear data on logout.

## Content providers and secure data access
- A ContentProvider exposes structured data across apps with a URI (content://authority/path/id) and the standard query/insert/update/delete interface.
- Control access with android:exported, read/write permissions, grantUriPermissions and runtime permission checks; a provider is the correct way to share data instead of world-readable files.
- ContentResolver and cursors consume provider data; always close cursors and handle permission failures.

## Case study: Evernote security breach (2013)
- Attackers accessed Evernote's network and obtained usernames, email addresses and salted/hashed passwords; users were forced to reset passwords.
- Weaknesses: perimeter compromise and credential handling, with the damage reduced because passwords were hashed (though without strong modern KDFs by later standards).
- Lessons: defense in depth, strong password hashing (bcrypt/scrypt/Argon2), server-side rate limiting, and client-side encryption of note content can mitigate storage/cloud breaches.
- On-device, the same principle applies: encrypt sensitive local data and restrict who can read the database files.

## Quick self-check
1. Where should an API token be stored? Internal storage, ideally in EncryptedSharedPreferences or Keystore-backed encryption.
2. How do you prevent SQL injection in SQLite? Parameterized queries with selectionArgs, never string concatenation.
3. What is a ContentProvider for? Sharing structured data between apps under explicit permissions.
