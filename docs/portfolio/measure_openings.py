"""Repeat the offline NFR-01 warm-case protocol. Prints CSV; writes only temporary data."""
import csv
import os
import secrets
import sys
import tempfile
from pathlib import Path
from time import perf_counter_ns

from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from coordinator.auth import Auth
from coordinator.scenarios import build_demo


def selector(app):
    return next(widget for widget in app.selectbox if widget.label == 'View task')


def main():
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as directory:
        database = Path(directory) / 'cases.sqlite3'
        os.environ.update(REMODEL_DB=str(database), CANDIDATE_PROVIDER='mock_bounded',
                          OPENAI_LIVE_ENABLED='no')
        password = secrets.token_urlsafe(23)
        tasks = build_demo(database, password)
        app = AppTest.from_file(str(ROOT / 'app.py'), default_timeout=15)
        app.session_state['token'] = Auth(database).login('SUPERVISOR', password)
        app.run()
        selector(app).select(tasks['S5']).run()
        writer = csv.writer(sys.stdout)
        writer.writerow(('cycle', 'scenario', 'seconds', 'correct_workbench', 'within_target'))
        for cycle in range(1, 5):
            for scenario in ('S1', 'S2', 'S3', 'S4', 'S5'):
                widget = selector(app)
                start = perf_counter_ns()
                try:
                    widget.select(tasks[scenario]).run()
                    elapsed = (perf_counter_ns() - start) / 1e9
                    correct = (not app.exception and selector(app).value == tasks[scenario]
                               and any('id="overview"' in e.proto.body
                                       and f'<h2>{scenario}:' in e.proto.body for e in app.get('html')))
                except Exception:
                    elapsed = (perf_counter_ns() - start) / 1e9
                    correct = False
                writer.writerow((cycle, scenario, elapsed, correct, correct and elapsed <= 3))


if __name__ == '__main__':
    main()
