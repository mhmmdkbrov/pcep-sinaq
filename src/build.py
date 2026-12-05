import json, re
q = open("questions.json").read()
L = open("lessons.json").read()
P = json.load(open("plan_data.json"))  # 31-day plan: difficulty, topic, tip, sample code, task, sample output
import tr
t = (open("template.html").read().replace("__TRT__", json.dumps(tr.TEXT, ensure_ascii=False)).replace("__TRO__", json.dumps(tr.OPT, ensure_ascii=False)).replace("__QUESTIONS__", q).replace("__LESSONS__", L)
     .replace("__PLAN__", json.dumps(P, ensure_ascii=False)))
open("PCEP Sinaq.html", "w").write(t)
head, rest = t.split("<style>", 1)
style, body = rest.split("</style>", 1)
full = '<!doctype html>\n<html lang="az">\n<head>\n' + head + "<style>" + style + "</style>\n</head>\n<body>\n" + body + "\n</body>\n</html>\n"
open("PCEP-Sinaq-lokal.html", "w").write(full)
print(len(t)//1024, "KB")
