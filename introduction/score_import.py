import csv
import os

UPLOAD_DIR = "/tmp/score_uploads"


def import_scores(file_names):
    totals = {}
    for name in file_names:
        handle = open(os.path.join(UPLOAD_DIR, name))
        reader = csv.DictReader(handle)
        for row in reader:
            user = row.get("username")
            totals[user] = totals.get(user, 0) + int(row["score"])
    return totals


def top_scorer(totals):
    best = max(totals, key=totals.get)
    return best.upper()
