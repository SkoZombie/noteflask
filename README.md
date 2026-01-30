# NoteFlask - Sample App

This app has been purposely written to be a simple explanation of a full database driven app. It has no security, error
handling, multi-user support, etc.

The focus is on basic CRUD (create, retrieve, update, delete) operations and demonstrating how to use images, styles,
and different routes.

## Setup

PyCharm should help you setup the environment for this project and install flask


## Possible Improvements

This project is a very simple starting point and could do with a lot of improvements, both in terms of architecture
and function.

Some architecture improvements for this project could include:

* Use a common Jinja template for header/ footer rather than repeating HTML in each file
* Move routes handlers (views) into a separate file or files
* Move database calls into a separate file (service)
* Move to using a RESTful API with Javascript in the front end and endpoints that only return JSON or page templates
* Add error handling for bad form submissions
* Only fetch limited data from the database when getting all the entries for the index rather than all data

Some functional improvements that could be added:

* Add form validation so that empty notes can't be submitted/ created
* Track when a note was created and last modified
* Add a confirmation dialog before deleting a note
* Maintain an edit history of notes
* Add the ability to archive/ hide notes that are no longer needed instead of deleting them
* Add the ability to search for a note
* Add authentication so that only a trusted user can access the system
* Add support for multiple users so notes can be shared


## Pycharm Setup

### Directories
To help get the right hints, you should mark the following directories:

* static/ - Resources Root
* templates/ - Template Root
* venv/ - Excluded