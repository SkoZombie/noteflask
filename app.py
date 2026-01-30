# SQLite is a standard package in python and doesn't need to appear in requirements.txt
import sqlite3

from flask import Flask, render_template, send_from_directory, redirect, request

app = Flask(__name__)
DB = "noteflask.db"


def init_db():
    """
    Create a database if it doesn't exist
    """
    with sqlite3.connect(DB) as c:
        c.execute("""
                  CREATE TABLE IF NOT EXISTS note
                  (
                      id   INTEGER PRIMARY KEY AUTOINCREMENT,
                      note TEXT NOT NULL
                  )
                  """)
        c.commit()


@app.route('/')
def index():
    """
    Our main index page that will show all our notes
    """

    with sqlite3.connect(DB) as c:
        c.row_factory = sqlite3.Row  # we want rows as dictionaries to render in our template
        result = c.execute("SELECT id, note FROM note")
        all_rows = result.fetchall()

        # Convert our rows to dictionaries so we can use them in the template
        data = [dict(r) for r in all_rows]

    return render_template("index.html", notes=data)


@app.route('/create')
def create():
    """
    This method provides the page to create a new entry. We will POST back if we want to save the page and that will
    be handled in
    """
    return render_template("create.html")


@app.route('/create', methods=['POST'])
def create_save():
    """
    Save a new note from a form
    """
    note = request.form.get('note')

    with sqlite3.connect(DB) as c:
        c.execute("INSERT INTO note (note) VALUES (?)", (note,))

    return redirect('/')


@app.route('/edit/<int:note_id>')
def edit(note_id: int):
    """
    This method provides the page to edit an existing entry. We will POST back if we want to save the page like create
    or just navigate back to

    This page will have a second form that will post to /delete to delete a given note.
    """

    with sqlite3.connect(DB) as c:
        result = c.execute("SELECT note FROM note WHERE id=?", (note_id,))
        row = result.fetchone()
        if row:
            return render_template("edit.html", note_id=note_id, note=row[0])

    # There was no note found by that id, just redirect to index
    return redirect('/')


@app.route('/edit', methods=['POST'])
def edit_save():
    """
    Save an edited note
    """

    # We can't use the variable name 'id' because that's an internal function. We also want to force it to an int
    note_id = int(request.form.get('id'))
    note = request.form.get('note')

    with sqlite3.connect(DB) as c:
        c.execute("UPDATE note SET note=? WHERE id=?", (note, note_id))

    return redirect('/')


@app.route('/delete', methods=['POST'])
def delete():
    """
    Delete the specified note
    """
    # We can't use the variable name 'id' because that's an internal function. We also want to force it to an int
    note_id = int(request.form.get('id'))

    with sqlite3.connect(DB) as c:
        c.execute("DELETE FROM note WHERE id=?", (note_id,))

    return redirect('/')


@app.route("/images/<path:filename>")
def static_images(filename):
    """
    Send images that live within static/images as static files.

    You can add images to this folder, and they will be sent to the browser
    """
    return send_from_directory("static/images", filename)


@app.route("/styles/<path:filename>")
def static_styles(filename):
    """
    We keep our CSS styles in a separate 'styles' folder, so we send them with this method.
    """
    return send_from_directory("static/styles", filename)


if __name__ == "__main__":
    # When we run the file app.py, this code will run
    init_db()
    app.run(debug=True)
