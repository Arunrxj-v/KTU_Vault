# Database Management Systems Lab (CSL333) - Module 5
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
The final unit extends beyond relational SQL: it introduces NoSQL databases and CRUD operations (typically with MongoDB), then asks you to design and build a small database application with a front end and at least five tables. It combines everything from schema design through queries with a user interface.

## NoSQL databases
NoSQL ("not only SQL") databases trade strict relational schemas for flexible models and horizontal scalability. Main families:
- **Document stores** (MongoDB, CouchDB) - JSON/BSON documents.
- **Key-value stores** (Redis, DynamoDB) - a key mapped to an arbitrary value.
- **Column-family** (Cassandra, HBase) - wide sparse tables.
- **Graph** (Neo4j) - nodes and relationships.
- **Search engines** (Elasticsearch) - inverted indexes.

Trade-offs: schema flexibility and scaling vs. weaker standard joins and sometimes weaker transactional guarantees (though many now support multi-document transactions). Choose a document store when the data are naturally nested and read as a whole.

**Exam tip:** Match the workload to the family: hierarchical/JSON data -> document; fast cache -> key-value; relationship-heavy -> graph.

## MongoDB CRUD
```javascript
use library;

// Create
db.books.insertOne({ _id: 10, title: "DB Systems", price: 450,
                     authors: ["Asha"], tags: ["dbms"] });
db.books.insertMany([{ _id: 11, title: "SQL" }, { _id: 12, title: "NoSQL" }]);

// Read
db.books.find({ price: { $gt: 200 } }).sort({ price: -1 }).limit(5);
db.books.findOne({ _id: 10 });

// Update
db.books.updateOne({ _id: 10 }, { $set: { price: 500 } });
db.books.updateMany({}, { $inc: { stock: 1 } });

// Delete
db.books.deleteOne({ _id: 12 });
db.books.deleteMany({ price: { $lt: 100 } });
```
Useful operators: `$gt`, `$gte`, `$in`, `$regex`, `$and`/`$or`, and update operators `$set`, `$inc`, `$push`, `$pull`. Indexes are created with `db.books.createIndex({ title: 1 })`.

**Exam tip:** `updateOne` without an update operator replaces the whole document - always use `$set` or another operator.

## Building a database application
A complete project needs:
1. **Problem statement and scope** - a concrete domain (library, inventory, hostel).
2. **Schema** - at least five related tables with primary and foreign keys.
3. **Backend** - SQL or NoSQL access layer (e.g. Node/Express with MySQL, or Flask with MongoDB). Use parameterized queries to prevent SQL injection.
4. **Frontend** - forms and list/search screens (HTML/CSS/JS, React, Tkinter, or Java Swing).
5. **CRUD flows** - create, read, update, delete for each entity, with validation and error messages.
6. **Report/output** - at least one aggregate or join-based report.

```python
# Flask + MySQL sketch
@app.route('/books')
def books():
    cur = db.cursor()
    cur.execute("SELECT id, title, price FROM Book ORDER BY title")
    return render_template('books.html', rows=cur.fetchall())
```

**Exam tip:** In a viva, be ready to explain the ER diagram, why each table exists, how referential integrity is enforced, and how your front end handles a failed insert.

## Quick self-check
1. Which NoSQL family stores JSON-like documents?
   - Document stores such as MongoDB.
2. Which MongoDB operator updates a field without replacing the document?
   - `$set`.
3. What is the minimum recommended table count for the application project?
   - Five related tables.
