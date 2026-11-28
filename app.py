from flask import Flask, request, jsonify, render_template
from supabase import create_client, Client
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/healthz")
def healthz():
    return jsonify({"status": "ok"}), 200


@app.route("/api/login", methods=["POST"])
def login():
    data = request.get_json()
    email = data.get("email", "")
    password = data.get("password", "")
    if email == "admin@javagoat.hr" and password == "password123":
        return jsonify({
            "token": "mock-jwt-token-shah-hr-" + email,
            "user": {
                "email": email,
                "name": "Admin User",
                "role": "Administrator"
            }
        }), 200
    return jsonify({"error": "Invalid credentials"}), 401


# ============ DEPARTMENTS ============
@app.route("/api/departments", methods=["GET"])
def get_departments():
    try:
        result = supabase.table("departments").select("*").order("id", desc=False).execute()
        return jsonify(result.data), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/departments", methods=["POST"])
def create_department():
    try:
        data = request.get_json()
        result = supabase.table("departments").insert(data).execute()
        return jsonify(result.data[0] if result.data else {}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/departments/<int:id>", methods=["PUT"])
def update_department(id):
    try:
        data = request.get_json()
        result = supabase.table("departments").update(data).eq("id", id).execute()
        return jsonify(result.data[0] if result.data else {}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/departments/<int:id>", methods=["DELETE"])
def delete_department(id):
    try:
        supabase.table("departments").delete().eq("id", id).execute()
        return jsonify({"message": "Deleted"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ============ POSITIONS ============
@app.route("/api/positions", methods=["GET"])
def get_positions():
    try:
        result = supabase.table("positions").select("*, departments(name)").order("id", desc=False).execute()
        return jsonify(result.data), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/positions", methods=["POST"])
def create_position():
    try:
        data = request.get_json()
        result = supabase.table("positions").insert(data).execute()
        return jsonify(result.data[0] if result.data else {}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/positions/<int:id>", methods=["PUT"])
def update_position(id):
    try:
        data = request.get_json()
        result = supabase.table("positions").update(data).eq("id", id).execute()
        return jsonify(result.data[0] if result.data else {}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/positions/<int:id>", methods=["DELETE"])
def delete_position(id):
    try:
        supabase.table("positions").delete().eq("id", id).execute()
        return jsonify({"message": "Deleted"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/positions/<int:id>/assign", methods=["POST"])
def assign_employee_to_position(id):
    try:
        data = request.get_json()
        employee_id = data.get("employee_id")
        if not employee_id:
            return jsonify({"error": "employee_id required"}), 400
        result = supabase.table("employees").update({"position_id": id}).eq("id", employee_id).execute()
        return jsonify(result.data[0] if result.data else {}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ============ EMPLOYEES ============
@app.route("/api/employees", methods=["GET"])
def get_employees():
    try:
        result = supabase.table("employees").select("*, departments(name), positions(title)").order("id", desc=False).execute()
        return jsonify(result.data), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/employees", methods=["POST"])
def create_employee():
    try:
        data = request.get_json()
        result = supabase.table("employees").insert(data).execute()
        return jsonify(result.data[0] if result.data else {}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/employees/<int:id>", methods=["GET"])
def get_employee(id):
    try:
        result = supabase.table("employees").select("*, departments(name), positions(title)").eq("id", id).single().execute()
        return jsonify(result.data), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/employees/<int:id>", methods=["PUT"])
def update_employee(id):
    try:
        data = request.get_json()
        result = supabase.table("employees").update(data).eq("id", id).execute()
        return jsonify(result.data[0] if result.data else {}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/employees/<int:id>", methods=["DELETE"])
def delete_employee(id):
    try:
        supabase.table("employees").delete().eq("id", id).execute()
        return jsonify({"message": "Deleted"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ============ ATTENDANCE ============
@app.route("/api/attendance", methods=["GET"])
def get_attendance():
    try:
        result = supabase.table("attendance").select("*, employees(first_name, last_name, email, profile_pic)").order("date", desc=True).execute()
        return jsonify(result.data), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/attendance", methods=["POST"])
def create_attendance():
    try:
        data = request.get_json()
        result = supabase.table("attendance").insert(data).execute()
        return jsonify(result.data[0] if result.data else {}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/attendance/<int:id>", methods=["PUT"])
def update_attendance(id):
    try:
        data = request.get_json()
        result = supabase.table("attendance").update(data).eq("id", id).execute()
        return jsonify(result.data[0] if result.data else {}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/attendance/<int:id>", methods=["DELETE"])
def delete_attendance(id):
    try:
        supabase.table("attendance").delete().eq("id", id).execute()
        return jsonify({"message": "Deleted"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ============ LEAVES ============
@app.route("/api/leaves", methods=["GET"])
def get_leaves():
    try:
        result = supabase.table("leaves").select("*, employees(first_name, last_name, email, profile_pic)").order("created_at", desc=True).execute()
        return jsonify(result.data), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/leaves", methods=["POST"])
def create_leave():
    try:
        data = request.get_json()
        result = supabase.table("leaves").insert(data).execute()
        return jsonify(result.data[0] if result.data else {}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/leaves/<int:id>", methods=["PUT"])
def update_leave(id):
    try:
        data = request.get_json()
        result = supabase.table("leaves").update(data).eq("id", id).execute()
        return jsonify(result.data[0] if result.data else {}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/leaves/<int:id>", methods=["DELETE"])
def delete_leave(id):
    try:
        supabase.table("leaves").delete().eq("id", id).execute()
        return jsonify({"message": "Deleted"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ============ PAYROLL ============
@app.route("/api/payroll", methods=["GET"])
def get_payroll():
    try:
        result = supabase.table("payroll").select("*, employees(first_name, last_name, email, profile_pic, salary)").order("created_at", desc=True).execute()
        return jsonify(result.data), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/payroll", methods=["POST"])
def create_payroll():
    try:
        data = request.get_json()
        result = supabase.table("payroll").insert(data).execute()
        return jsonify(result.data[0] if result.data else {}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/payroll/<int:id>", methods=["PUT"])
def update_payroll(id):
    try:
        data = request.get_json()
        result = supabase.table("payroll").update(data).eq("id", id).execute()
        return jsonify(result.data[0] if result.data else {}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/payroll/<int:id>", methods=["DELETE"])
def delete_payroll(id):
    try:
        supabase.table("payroll").delete().eq("id", id).execute()
        return jsonify({"message": "Deleted"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ============ DASHBOARD STATS ============
@app.route("/api/dashboard/stats", methods=["GET"])
def dashboard_stats():
    try:
        emp_count = supabase.table("employees").select("id", count="exact").execute()
        dept_count = supabase.table("departments").select("id", count="exact").execute()
        pos_count = supabase.table("positions").select("id", count="exact").execute()
        att_count = supabase.table("attendance").select("id", count="exact").execute()
        leave_count = supabase.table("leaves").select("id", count="exact").execute()

        employees = supabase.table("employees").select("hire_date").execute()
        hiring_trend = {}
        for emp in employees.data:
            if emp.get("hire_date"):
                month_key = emp["hire_date"][:7]
                hiring_trend[month_key] = hiring_trend.get(month_key, 0) + 1
        sorted_months = sorted(hiring_trend.keys())[-6:]
        hiring_labels = sorted_months
        hiring_data = [hiring_trend.get(m, 0) for m in sorted_months]

        emp_with_dept = supabase.table("employees").select("department_id, departments(name)").execute()
        dept_mix = {}
        for emp in emp_with_dept.data:
            dept_name = (emp.get("departments") or {}).get("name", "Unassigned")
            dept_mix[dept_name] = dept_mix.get(dept_name, 0) + 1

        emp_with_pos = supabase.table("employees").select("id, first_name, last_name, profile_pic, positions(title)").execute()
        emp_position_list = []
        for emp in emp_with_pos.data:
            pos_title = (emp.get("positions") or {}).get("title", "No Position")
            emp_position_list.append({
                "id": emp["id"],
                "name": f"{emp['first_name']} {emp['last_name']}",
                "profile_pic": emp.get("profile_pic"),
                "position": pos_title
            })

        attendance = supabase.table("attendance").select("date, status").execute()
        att_trend = {}
        for att in attendance.data:
            if att.get("date"):
                att_trend[att["date"]] = att_trend.get(att["date"], 0) + 1
        sorted_dates = sorted(att_trend.keys())[-7:]
        att_labels = sorted_dates
        att_data = [att_trend.get(d, 0) for d in sorted_dates]

        status_breakdown = {}
        for att in attendance.data:
            s = att.get("status", "Unknown")
            status_breakdown[s] = status_breakdown.get(s, 0) + 1

        return jsonify({
            "counts": {
                "employees": emp_count.count or 0,
                "departments": dept_count.count or 0,
                "positions": pos_count.count or 0,
                "attendance": att_count.count or 0,
                "leaves": leave_count.count or 0
            },
            "hiring_trend": {"labels": hiring_labels, "data": hiring_data},
            "department_mix": {"labels": list(dept_mix.keys()), "data": list(dept_mix.values())},
            "employees_by_position": emp_position_list,
            "attendance_trend": {"labels": att_labels, "data": att_data},
            "status_breakdown": {"labels": list(status_breakdown.keys()), "data": list(status_breakdown.values())}
        }), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)
