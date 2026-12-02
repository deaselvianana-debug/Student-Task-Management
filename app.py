from flask import Flask, render_template, request, jsonify
from database import init_db, get_connection
from models import Task
from datetime import datetime

app = Flask(__name__)
app.config["JSON_SORT_KEYS"] = False

with app.app_context():
    init_db()

def error(message, status):
    return jsonify({"success": False, "message": message}), status

@app.get("/")
def index():
    return render_template("index.html")

@app.get("/api/tasks")
def get_tasks():
    try:
        status = request.args.get("status", "").strip()
        keyword = request.args.get("q", "").strip()
        query = "SELECT * FROM tasks WHERE 1=1"
        params = []
        if status:
            query += " AND status = ?"
            params.append(status)
        if keyword:
            query += " AND (title LIKE ? OR description LIKE ?)"
            params.extend([f"%{keyword}%", f"%{keyword}%"])
        query += " ORDER BY id DESC"
        with get_connection() as conn:
            rows = conn.execute(query, params).fetchall()
        tasks = [dict(row) for row in rows]
        return jsonify({"success": True, "data": tasks, "total": len(tasks)}), 200
    except Exception:
        app.logger.exception("Gagal mengambil data tugas")
        return error("Terjadi kesalahan saat mengambil data tugas.", 500)

@app.post("/api/tasks")
def create_task():
    try:
        data = request.get_json(silent=True)
        if not isinstance(data, dict):
            return error("Format data harus berupa JSON object.", 400)
        title = str(data.get("title", "")).strip()
        description = str(data.get("description", "")).strip()
        due_date = str(data.get("due_date", "")).strip()
        if not title:
            return error("Judul tugas wajib diisi.", 400)
        if due_date:
            try:
                datetime.strptime(due_date, "%Y-%m-%d")
            except ValueError:
                return error("Format tenggat harus YYYY-MM-DD.", 400)
        task = Task(title, description, due_date)
        with get_connection() as conn:
            cursor = conn.execute(
                "INSERT INTO tasks (title, description, due_date, status, created_at) VALUES (?, ?, ?, ?, ?)",
                (task.title, task.description, task.due_date, task.get_status(),
                 datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
            )
            task_id = cursor.lastrowid
            row = conn.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()
        return jsonify({"success": True, "message": "Tugas berhasil ditambahkan.", "data": dict(row)}), 201
    except Exception:
        app.logger.exception("Gagal menambahkan tugas")
        return error("Terjadi kesalahan saat menyimpan tugas.", 500)

@app.patch("/api/tasks/<int:task_id>")
def update_task(task_id):
    try:
        data = request.get_json(silent=True)
        if not isinstance(data, dict):
            return error("Format data harus berupa JSON object.", 400)
        with get_connection() as conn:
            current = conn.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()
            if current is None:
                return error("Tugas tidak ditemukan.", 404)
            title = str(data.get("title", current["title"])).strip()
            description = str(data.get("description", current["description"])).strip()
            due_date = str(data.get("due_date", current["due_date"] or "")).strip()
            status = str(data.get("status", current["status"])).strip()
            if not title:
                return error("Judul tugas wajib diisi.", 400)
            if status not in ("Belum Dikerjakan", "Sedang Dikerjakan", "Selesai"):
                return error("Status tugas tidak valid.", 400)
            if due_date:
                try:
                    datetime.strptime(due_date, "%Y-%m-%d")
                except ValueError:
                    return error("Format tenggat harus YYYY-MM-DD.", 400)
            task = Task(title, description, due_date, status)
            conn.execute(
                "UPDATE tasks SET title=?, description=?, due_date=?, status=? WHERE id=?",
                (task.title, task.description, task.due_date, task.get_status(), task_id)
            )
            updated = conn.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()
        return jsonify({"success": True, "message": "Tugas berhasil diperbarui.", "data": dict(updated)}), 200
    except Exception:
        app.logger.exception("Gagal memperbarui tugas")
        return error("Terjadi kesalahan saat memperbarui tugas.", 500)

@app.delete("/api/tasks/<int:task_id>")
def delete_task(task_id):
    try:
        with get_connection() as conn:
            cursor = conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
            if cursor.rowcount == 0:
                return error("Tugas tidak ditemukan.", 404)
        return jsonify({"success": True, "message": "Tugas berhasil dihapus."}), 200
    except Exception:
        app.logger.exception("Gagal menghapus tugas")
        return error("Terjadi kesalahan saat menghapus tugas.", 500)

@app.get("/api/stats")
def stats():
    try:
        with get_connection() as conn:
            total = conn.execute("SELECT COUNT(*) FROM tasks").fetchone()[0]
            rows = conn.execute("SELECT status, COUNT(*) AS amount FROM tasks GROUP BY status").fetchall()
        counts = {row["status"]: row["amount"] for row in rows}
        return jsonify({
            "success": True,
            "data": {
                "total": total,
                "belum": counts.get("Belum Dikerjakan", 0),
                "proses": counts.get("Sedang Dikerjakan", 0),
                "selesai": counts.get("Selesai", 0)
            }
        }), 200
    except Exception:
        app.logger.exception("Gagal mengambil statistik")
        return error("Terjadi kesalahan saat mengambil statistik.", 500)

@app.errorhandler(404)
def not_found(_):
    if request.path.startswith("/api/"):
        return error("Endpoint tidak ditemukan.", 404)
    return "Halaman tidak ditemukan", 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
