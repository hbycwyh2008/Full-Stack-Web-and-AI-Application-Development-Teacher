# Local author-code companion

The author’s downloadable **v1.3** archive includes all 73 numbered chapter exercises, with 86 mapped implementations including alternate versions and two revisit subproblems in Chapter 6 exercise 6.

Obtain the ZIP directly from the author: https://www.danielzingaro.com/ltc/menu/code.html

From this directory, run:

```bash
python -m pip install nbformat
python import_author_exercises.py /path/to/ltc_code.zip /path/outside/repository/Teacher_Author_Exercises
```

This creates ten local companion notebooks and a SHA-256 manifest. It compiles the source and checks mapping coverage; it does not run all exercises or submit them to a judge. File-based exercises retain their original input/output contract. The public repository's existing independent teaching notebooks are not overwritten. The full author-code archive is deliberately not committed to this public repository because the supplied README does not state a redistribution license. Retain original attribution and confirm rights before publishing generated companions.
