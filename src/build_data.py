import qlib
import questions, params
import glob, importlib
for f in sorted(glob.glob("lessons_*.py")):
    importlib.import_module(f[:-3])
qlib.verify_and_dump("questions.json", "lessons.json")
