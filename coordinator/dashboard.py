
"""Read-only presentation of the authorized case. Escape record text before HTML rendering."""
import json
from datetime import datetime
from html import escape
from pathlib import Path

import streamlit as st


def safe(value):
    return escape(str(value), quote=True)


def title(value):
    return str(value).replace('_', ' ').capitalize()


def when(value):
    if not value:
        return 'Time unknown'
    try:
        return datetime.fromisoformat(value.replace('Z', '+00:00')).isoformat(sep=' ', timespec='seconds')
    except ValueError:
        return value


def stylesheet():
    css = Path(__file__).with_suffix('.css').read_text(encoding='utf-8')
    st.html(f'<style>{css}</style>')


def section(anchor, heading):
    st.html(f'<h2 class="case-section" id="{anchor}">{safe(heading)}</h2>')


def copy(value):
    st.html(f'<div class="case-copy">{safe(value)}</div>')


def field_list(fields):
    rows = []
    for label, value in fields.items():
        if label == 'supported_status' and isinstance(value, str):
            try:
                value = json.loads(value)
            except ValueError:
                pass
        if isinstance(value, dict):
            display = field_list(value)
        elif isinstance(value, list):
            display = '<br>'.join(field_list(v) if isinstance(v, dict) else safe(v) for v in value) or 'None recorded'
        else:
            display = safe(value if value not in (None, '') else 'None recorded')
        display_label = title(label) if label.islower() and label.replace('_', '').isalpha() else label
        rows.append(f'<dt>{safe(display_label)}</dt><dd>{display}</dd>')
    return '<dl>' + ''.join(rows) + '</dl>'


def details(fields):
    st.html('<div class="case-details">' + field_list(fields) + '</div>')


class Evidence:
    """Number sources within the selected case and link citations to full original notes."""

    def __init__(self, sources):
        self.sources = sources
        self.numbers = {s['source_id']: n for n, s in enumerate(sources, 1)}

    def label(self, ref):
        return f'Source {self.numbers[ref]} · ' + self.sources[self.numbers[ref] - 1]['source_type']

    def links(self, refs):
        items = []
        for ref in dict.fromkeys(refs):
            number = self.numbers.get(ref)
            if number is None:
                items.append(f'Unavailable reference ({safe(ref)})')
            else:
                items.append(f'<a href="#case-source-{number}">Source {number}</a>')
        return '<span class="case-links">' + ' '.join(items) + '</span>'

    def render(self):
        if not self.sources:
            st.caption('No source observations recorded.')
        for source in self.sources:
            ref = source['source_id']
            meta = {k: source[k] for k in ('source_id', 'authorization_flag') if k in source}
            st.html(
                f'<article class="case-source" id="case-source-{self.numbers[ref]}" tabindex="-1">'
                f'<strong>{safe(self.label(ref))}</strong>'
                f'<div>{safe(when(source["captured_at"]))} · {safe(source["submitted_by"])}</div>'
                f'<p class="case-copy">{safe(source["supported_fields_or_note"])}</p>'
                f'<div>Recorded material status · {safe(source.get("material_status") or "Unclassified")}</div>'
                f'<details class="case-details"><summary>Source details</summary>{field_list(meta)}</details></article>'
            )


def overview(case):
    task, blocker = case['task'], case['blockers'][0]
    approved = next((d for d in reversed(case['decisions']) if d.get('scope') != 'CANDIDATE_EVALUATION'
                     and d['decision_type'] in ('APPROVED', 'CORRECTED')), {})
    cells = {'Recorded workflow': title(case['workflow_state']), 'Approved owner': approved.get('approved_owner', 'Unassigned'),
             'Approved next action': approved.get('approved_next_action', 'Awaiting supervisor decision')}
    grid = ''.join(f'<div><b>{label}</b>{safe(value)}</div>' for label, value in cells.items())
    st.html(f'<section class="case-hero" id="overview"><small>{safe(task["department_area"])}</small>'
            f'<h2>{safe(task["description"])}</h2><p>Reported blocker · {safe(blocker["observed_condition"])}</p>'
            f'<div class="case-grid">{grid}</div></section>')
    destinations = [('exceptions', 'Review flags'), ('candidate', 'Candidate'), ('evidence', 'Original evidence'),
                    ('decision', 'Supervisor decision'), ('history', 'History')]
    st.html('<nav class="case-nav" aria-label="Case sections">' +
            ''.join(f'<a href="#{key}">{label}</a>' for key, label in destinations) + '</nav>')
    copy('Recorded material status · ' + blocker['material_fixture_status'] +
         '   |   Target or sequence · ' + when(task['target_date_or_sequence']))
    with st.expander('Task and blocker details'):
        details(task)
        details(blocker)


def review_flags(flags, evidence):
    section('exceptions', 'Exceptions and uncertainty')
    st.caption('Flags cover structured fields. Original notes can contain additional uncertainty.')
    if not flags:
        st.caption('No structured exception flagged.')
    for flag in flags:
        st.html(f'<div class="case-flag"><b>{safe(title(flag["code"]))}</b>'
                f'<div>{safe(flag["message"])}</div>{evidence.links(flag["source_refs"])}</div>')


def decision_history(decisions, evidence):
    for item in reversed(decisions):
        candidate = item.get('scope') == 'CANDIDATE_EVALUATION'
        scope = f'Candidate {item["candidate_id"]} evaluation' if candidate else 'Operational review'
        st.write(f'**{scope} · {title(item["decision_type"])}**')
        copy(when(item['decided_at']) + ' · ' + item['reviewer_id'])
        copy(item['rationale_note'])
        if item['approved_transition']:
            copy('Approved transition · ' + item['approved_transition'])
        st.html(evidence.links(item.get('source_refs', [])))
        with st.expander(f'{scope} details · {when(item["decided_at"])}'):
            details(item)


def audit_history(audits, evidence):
    for event in reversed(audits):
        st.write('**' + title(event['action']) + '**')
        copy(when(event['timestamp']) + ' · ' + event['actor_id'])
        prev, current = event['prior_state'], event['new_state']
        copy(f'{prev} → {current}' if prev and prev != current else f'Recorded state · {current}')
        st.html(evidence.links(event['source_refs']))
        st.html('<details class="case-details"><summary>Audit reference</summary>' +
                field_list({'event_id': event['event_id']}) + '</details>')
