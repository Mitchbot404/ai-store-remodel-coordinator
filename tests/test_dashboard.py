
"""Offline checks for what the supervisor actually sees in the Phase 6B dashboard."""
import json
from html import unescape
from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

from coordinator.auth import Auth
from coordinator.dashboard import Evidence
from coordinator.scenarios import build_demo
from coordinator.store import Store

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope='module')
def scenario_db(tmp_path_factory):
    path = tmp_path_factory.mktemp('dashboard') / 'examples.sqlite3'
    ids = build_demo(path, 'disposable-ui-fixture')
    return path, ids


def as_role(scenario_db, role, monkeypatch):
    path, ids = scenario_db
    monkeypatch.setenv('REMODEL_DB', str(path))
    token = Auth(path).login(role, 'disposable-ui-fixture')
    app = AppTest.from_file(str(ROOT / 'app.py'))
    app.session_state['token'] = token
    return app.run(), Store(path, token), ids


def widget(elements, label):
    return next(item for item in elements if item.label == label)


def html_text(app):
    return '\n'.join(e.proto.body for e in app.get('html'))


@pytest.mark.parametrize('role', ['ASSOCIATE', 'SUPPORT', 'TECHNICAL'])
def test_role_views_exclude_supervisor_controls(scenario_db, monkeypatch, role):
    app, _, _ = as_role(scenario_db, role, monkeypatch)
    assert not app.exception
    assert not {'Record human review', 'Generate CANDIDATE summary', 'Record candidate evaluation only'} & {
        b.label for b in app.button}
    if role == 'TECHNICAL':
        assert not app.selectbox and 'Fixture truck' not in html_text(app)


def test_decision_form_depends_on_outcome_and_transition(scenario_db, monkeypatch):
    app, store, ids = as_role(scenario_db, 'SUPERVISOR', monkeypatch)
    key = ids['S5']
    case = store.case(key)
    store.review(key, 'BLOCKED', 'APPROVED', 'UNDER_REVIEW', 'Team', 'Check destination',
                 'Follow up', [case['sources'][0]['source_id']])
    widget(app.selectbox, 'View task').select(key).run()
    baseline = store.case(key)
    widget(app.selectbox, 'Approved transition').select('REASSIGNED').run()
    assert {'Destination context', 'Return condition', 'Local work exhausted'} <= {e.label for e in app.text_input}
    assert 'Safety approval note' not in {e.label for e in app.text_input}
    widget(app.selectbox, 'Decision').select('REJECTED').run()
    assert 'Approved transition' not in {e.label for e in app.selectbox}
    assert 'Approved owner / team' not in {e.label for e in app.text_input}
    assert store.case(key) == baseline and not app.exception


@pytest.mark.parametrize('case_id', ['S1', 'S2', 'S3', 'S4', 'S5'])
@pytest.mark.parametrize('live', [False, True], ids=['archived-mock', 'archived-live'])
def test_archived_choices_and_originals_render_together(case_id, live):
    base = ROOT / 'evaluation'
    case = next(row['case'] for row in json.loads((base / 'cases.json').read_bytes())['cases'] if row['id'] == case_id)
    file = 'live-run-03.json' if live else 'mock-bounded.json'
    rows = json.loads((base / 'results' / file).read_bytes())['attempts' if live else 'results']
    row = next(r for r in rows if r['case_id'] == case_id)
    candidate = dict(candidate_id='archived', provider='openai' if live else 'mock_bounded',
                     analysis=row['raw_bounded_choices' if live else 'analysis'], package=row['package'],
                     generation_metadata=row['metadata'])
    script = """
import streamlit as st
from coordinator.workbench import candidate_content
from coordinator.dashboard import Evidence
case = st.session_state['case']
evidence = Evidence(case['sources'])
candidate_content(st.session_state['candidate'], case, evidence)
evidence.render()
"""
    app = AppTest.from_string(script)
    app.session_state['candidate'] = candidate
    app.session_state['case'] = case
    app.run()
    assert not app.exception
    html = unescape(html_text(app))
    assert ('Live model' if live else 'Deterministic mock') in html
    for idx, source in enumerate(case['sources'], 1):
        assert f'href="#case-source-{idx}"' in html and f'id="case-source-{idx}"' in html
        assert source['supported_fields_or_note'] in html
    assert html.count(row['package']['candidate_next_step']) == 1
    if live:
        for phrase in row['display']['questions'] + row['display']['recommendations']:
            assert phrase in html


def test_source_markup_is_literal_and_unknown_reference_has_no_link():
    app = AppTest.from_string("""
from coordinator.dashboard import Evidence
Evidence([{'source_id':'original','source_type':'Observation','submitted_by':'Support',
           'captured_at':'UNKNOWN','supported_fields_or_note':'<b>untrusted</b>'}]).render()
""").run()
    assert '&lt;b&gt;untrusted&lt;/b&gt;' in html_text(app)
    assert '<b>untrusted</b>' not in html_text(app)
    assert 'href=' not in Evidence([]).links(['missing'])
