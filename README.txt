╔══════════════════════════════════════════════════════╗
║         LibraVault — Library Book Tracking System       ║
╚══════════════════════════════════════════════════════╝

SETUP & RUN:
  1. pip install flask
  2. python main.py
  3. Open http://127.0.0.1:5000

PROJECT STRUCTURE:
  main.py               ← Flask API + SQLite (minimal, ~30 lines logic)
  templates/
    index.html          ← Full single-page application
  static/
    css/
      style.css         ← Professional white theme CSS

ADMIN ACCESS:
  Click "Admin" in the navbar → Password: admin@123
  Admin can: Add/Edit/Delete Books, Manage Borrows, Manage Members

STUDENT FEATURES:
  • Browse & search the full book catalog
  • Filter by category, availability, sort options
  • View detailed book information
  • Submit borrow requests
  • Track borrow status by Student ID
  • Register as a library member

ADMIN FEATURES:
  • Dashboard with live statistics
  • Add / Edit / Delete books with cover colors
  • Manage all borrow requests (approve/reject/mark returned)
  • Track fines and return dates
  • Manage registered members
  • Category distribution charts
  • Recent activity feed

API ENDPOINTS:
  GET  /api/books        → List all books
  POST /api/books        → Add a book
  PUT  /api/books/<id>   → Edit a book
  DEL  /api/books/<id>   → Delete a book

  GET  /api/borrows      → List all borrows
  POST /api/borrows      → Create borrow request
  PUT  /api/borrows/<id> → Update borrow status
  DEL  /api/borrows/<id> → Delete borrow record

  GET  /api/members      → List all members
  POST /api/members      → Register a member
  PUT  /api/members/<id> → Edit member
  DEL  /api/members/<id> → Delete member

DATABASE: library.db (SQLite, auto-created on first run)
