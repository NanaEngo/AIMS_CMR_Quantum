# Configuration file for nbgrader

c = get_config()

#------------------------------------------------------------------------------
# Application(SingletonConfigurable) configuration
#------------------------------------------------------------------------------

## This is an application.

## The date format used by logging formatters for %(asctime)s
#c.Application.log_datefmt = '%Y-%m-%d %H:%M:%S'

## The Logging level, one of ('DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL')
#c.Application.log_level = 'INFO'

#------------------------------------------------------------------------------
# CourseDirectory(NbGraderConfig) configuration
#------------------------------------------------------------------------------

## The course code (name) of the course being taught
c.CourseDirectory.course_id = "AIMS_QML_2026"

## The root directory for the course files (that includes the `source`,
#  `release`, `submitted`, `autograded`, etc. directories). Defaults to the
#  current working directory.
c.CourseDirectory.root = "/home/taamangtchu/Documents/Github/AIMS_QML_2026"

## The directory containing the assignment
c.CourseDirectory.source_directory = "source"

## The directory where the released assignments are stored
c.CourseDirectory.release_directory = "release"

## The directory where students store their submitted assignments
c.CourseDirectory.submitted_directory = "submitted"

## The directory where autograded assignments are stored
c.CourseDirectory.autograded_directory = "autograded"

## The directory where feedback files are stored
c.CourseDirectory.feedback_directory = "feedback"

#------------------------------------------------------------------------------
# Exchange configuration
#------------------------------------------------------------------------------

## The nbgrader exchange directory writable to everyone. This is the main
#  directory where assignment files are exchanged between instructors and
#  students.
# c.Exchange.root = '/tmp/exchange'

#------------------------------------------------------------------------------
# ExecutePreprocessor configuration
#------------------------------------------------------------------------------

## The amount of time (in seconds) a notebook is allowed to run before we
#  assume that it has hung and will be interrupted.
c.ExecutePreprocessor.timeout = 180

#------------------------------------------------------------------------------
# Autograde configuration
#------------------------------------------------------------------------------

## Create a new cell at the bottom of each student's notebook with a brief
#  summary of the autograder test results.
c.ClearOutput.enabled = True

## The delimiter that separates cells which are in a grade cell pool
c.NbGraderPreprocessor.comment_mark = "###"

#------------------------------------------------------------------------------
# GenerateFeedback configuration
#------------------------------------------------------------------------------

## Whether to include the student's notebooks in the feedback directory
c.GenerateFeedback.inplace = False

#------------------------------------------------------------------------------
# Custom Settings for AIMS QML Course
#------------------------------------------------------------------------------

## Assignment definitions
## Assignment definitions
c.CourseDirectory.db_assignments = [
    # Week 1: Quantum Framework Foundation
    dict(name="Week1_Lab11", duedate="2026-03-02 23:59:00"),
    dict(name="Week1_Lab12", duedate="2026-03-02 23:59:00"),
    dict(name="Week1_Lab13", duedate="2026-03-02 23:59:00"),
    dict(name="Week1_Lab14", duedate="2026-03-02 23:59:00"),
    dict(name="Week1_Lab15", duedate="2026-03-02 23:59:00"),
    
    # Week 2: ML Applications
    dict(name="Week2_Lab21", duedate="2026-03-09 23:59:00"),
    dict(name="Week2_Lab22", duedate="2026-03-09 23:59:00"),
    dict(name="Week2_Lab23", duedate="2026-03-09 23:59:00"),
    dict(name="Week2_Lab24", duedate="2026-03-09 23:59:00"),
    dict(name="Week2_Lab25", duedate="2026-03-09 23:59:00"),
    
    # Week 3: Advanced Projects
    dict(name="Week3_Lab31", duedate="2026-03-14 23:59:00"),
    dict(name="Week3_GroupProject", duedate="2026-03-14 23:59:00"),
]

## Student list (to be populated)
# c.CourseDirectory.db_students = [
#     dict(id="student1", first_name="First", last_name="Last"),
# ]

## Ignore certain files/directories
c.CourseDirectory.ignore = [
    ".ipynb_checkpoints",
    "*.pyc",
    "__pycache__",
    ".DS_Store",
    "*ORIGINAL*",
    "*Enhanced*",
    "*.py"
]
