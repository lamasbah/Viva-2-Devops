
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
tickets = []  # Demo storage: resets when the app restarts.


@app.route("/")
def home():
    search_query = request.args.get("search", "").strip().lower()

    if search_query:
        displayed_tickets = [
            ticket for ticket in tickets
            if search_query in str(ticket["id"]).lower()
            or search_query in ticket["name"].lower()
            or search_query in ticket["email"].lower()
        ]
    else:
        displayed_tickets = tickets

    return render_template(
        "index.html",
        tickets=displayed_tickets,
        search_query=request.args.get("search", "")
    )


@app.route("/submit", methods=["POST"])
def submit_ticket():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    message = request.form.get("message", "").strip()

    if not name or not email or not message:
        return render_template(
            "index.html",
            tickets=tickets,
            error="Please complete all fields.",
            search_query=""
        )

    tickets.append({
        "id": len(tickets) + 1,
        "name": name,
        "email": email,
        "message": message,
        "status": "Open"
    })

    return redirect(url_for("home"))


@app.route("/resolve/<int:ticket_id>", methods=["POST"])
def resolve_ticket(ticket_id):
    for ticket in tickets:
        if ticket["id"] == ticket_id:
            ticket["status"] = "Resolved"
            break

    return redirect(url_for("home"))


@app.route("/health")
def health():
    return {"status": "healthy"}, 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=15000, debug=False)

