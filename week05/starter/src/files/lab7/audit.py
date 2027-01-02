"""Two separate questions: does the model in this folder give the scores of the report, and are they good enough?"""
import json
import os
import sys

sys.dont_write_bytecode = True
from evaluate import measure

if not os.path.exists("model.joblib"):
    sys.exit("no model.joblib in this folder")
with open("metrics.json") as file:
    report = json.load(file)
found = measure()
print(f"report says : {report['correct']}/360 correct, digit 8: {report['correct8']}/35")
print(f"this model  : {found['correct']}/360 correct, digit 8: {found['correct8']}/35")
print("same scores :", "YES" if report == found else "NO, this model is not the one in the report")
if report == found:
    good = found["accuracy"] >= 0.90 and found["recall8"] >= 0.80
    print("good enough :", "YES" if good else "NO, digit 8 must reach 80%" if found["accuracy"] >= 0.90 else "NO, accuracy must reach 90%")
