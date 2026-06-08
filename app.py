from flask import Flask, render_template, request, redirect
from database import conn, cursor

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/apply", methods=["GET", "POST"])
def apply_leave():

    if request.method == "POST":

        employee_name = request.form["employee_name"]
        leave_type = request.form["leave_type"]
        start_date = request.form["start_date"]
        end_date = request.form["end_date"]
        reason = request.form["reason"]

        query = """
        INSERT INTO leaves
        (
            employee_name,
            leave_type,
            start_date,
            end_date,
            reason
        )
        VALUES (%s,%s,%s,%s,%s)
        """

        values = (
            employee_name,
            leave_type,
            start_date,
            end_date,
            reason
        )

        cursor.execute(query, values)
        conn.commit()

        return redirect("/history")

    return render_template("apply_leave.html")


@app.route("/history")
def history():

    cursor.execute("SELECT * FROM leaves")

    data = cursor.fetchall()

    return render_template(
        "leave_history.html",
        leaves=data
    )


if __name__ == "__main__":
    app.run(debug=True)