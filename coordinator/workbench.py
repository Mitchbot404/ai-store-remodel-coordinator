
"""Supervisor case dashboard. Submissions go through the existing authorized services."""
import json

import streamlit as st

from .analysis import CONFLICT_CODES, MISSING_CODES, TIMING_CODES, build_analysis_request, render_analysis
from .candidates import CandidateService, FailureProvider, build_request
from .dashboard import Evidence, audit_history, copy, decision_history, details, overview, review_flags, section, title, when
from .exceptions import STATUSES, inspect_case
from .models import ALLOWED_TRANSITIONS


QUESTION_FLAGS = {
    'CLARIFY_UNKNOWN': MISSING_CODES,
    'RECONCILE_CONFLICT': CONFLICT_CODES,
    'VERIFY_TIMING': TIMING_CODES,
    'REVIEW_FIXTURE_CONDITION': {'DAMAGED', 'OUTDATED'},
    'CLARIFY_LOCAL_WORK': {'NO_LOCAL_WORK'},
}


def candidate_content(candidate, case, evidence):
    package = candidate['package']
    identifier = candidate['candidate_id']
    meta = candidate.get('generation_metadata', {})
    provider = candidate['provider']
    if provider in {'mock', 'MockProvider', 'mock_bounded', 'MockAnalysisProvider'}:
        provenance = 'Deterministic mock'
    elif meta.get('invocation_mode') == 'live_response':
        provenance = 'Live model'
    else:
        provenance = 'External provider'
    copy(f'Current candidate {identifier} · {provenance} · {when(package["generated_at"])}')
    if meta:
        st.caption(f'Provider mode · {meta.get("invocation_mode", "Unknown")}   |   Model · {meta.get("model", "Unknown")}')
    if any(d.get('candidate_id') == identifier for d in case['decisions']):
        st.info('Previously evaluated. Earlier evaluations appear in the case history.')

    if 'analysis' in candidate:
        request = build_request(case, package['generated_at'])
        analysis = candidate['analysis']
        rendered = render_analysis(analysis, build_analysis_request(request))
        st.markdown('**Clarification questions**')
        for code, question in zip(analysis['question_codes'], rendered['questions']):
            copy(question)
            refs = [ref for flag in request['context']['flags'] if flag['code'] in QUESTION_FLAGS.get(code, ())
                    for ref in flag['source_refs']]
            if refs:
                st.html(evidence.links(refs))
        st.markdown('**Recommendations for supervisor review**')
        for recommendation in rendered['recommendations']:
            copy(recommendation)
        st.markdown('**CANDIDATE review focus**')
        for group in rendered['groups']:
            with st.expander(group['label']):
                for item in group['items']:
                    copy(item['text'])
                    if item.get('material_status'):
                        copy('Recorded source status · ' + item['material_status'])
                    st.html(evidence.links(item['source_refs']))
    else:
        st.markdown('**Proposed next step for review**')
        copy(package['candidate_next_step'])

    copy(package['uncertainty_note'])
    with st.expander('Candidate details and source citations'):
        status = json.loads(package['supported_status'])
        details({k: v for k, v in status.items() if k != 'source_observations'})
        for ref, material in status['source_observations'].items():
            copy('Recorded source status · ' + material)
            st.html(evidence.links([ref]))
        details({'structured missing or UNKNOWN fields': package['missing_fields'], 'conflicts': package['conflicts']})
        if 'analysis' in candidate:
            copy(package['candidate_next_step'])
        st.html(evidence.links(package['source_refs']))


def candidate_evaluation(store, task_id, candidate, evidence):
    identifier = candidate['candidate_id']
    with st.expander('Evaluate this candidate'):
        prefix = f'candidate-evaluation-{task_id}-{identifier}'
        outcome = st.selectbox('Candidate evaluation outcome', ['UNRESOLVED', 'APPROVED', 'CORRECTED', 'REJECTED'],
                               key=prefix + '-outcome')
        show_assessment = outcome in ('APPROVED', 'CORRECTED') or st.checkbox(
            'Include a reviewed status or proposed step', key=prefix + '-additional-' + outcome)
        with st.form(prefix + '-' + outcome):
            human_status = human_next = ''
            if show_assessment:
                human_status = st.text_area('Human-reviewed status')
                human_next = st.text_area('Human-reviewed proposed next step (not an operational approval)')
            rationale = st.text_area('Evaluation rationale / corrections / usefulness notes')
            refs = st.multiselect('Evaluation supporting sources', candidate['package']['source_refs'],
                                  format_func=evidence.label)
            if st.form_submit_button('Record candidate evaluation only'):
                try:
                    store.evaluate_candidate(task_id, identifier, outcome, human_status, human_next, rationale, refs)
                    st.rerun()
                except (ValueError, PermissionError) as error:
                    st.error(str(error))


def candidate_panel(service, store, task_id, case, evidence):
    section('candidate', 'CANDIDATE review')
    st.caption('Proposals for human review. Only the separate supervisor decision can authorize an operational change.')
    failure_key = 'candidate-error-' + task_id
    with st.expander('Generation options'):
        failure = st.checkbox('Simulate provider failure (synthetic test only)', key='simulate-' + task_id)
    if st.button('Generate CANDIDATE summary', key='generate-' + task_id):
        try:
            service.generate(task_id, FailureProvider() if failure else None)
            st.session_state.pop(failure_key, None)
        except Exception:
            st.session_state[failure_key] = 'Generation failed or was rejected. Manual operational review remains available.'
    if failure_key in st.session_state:
        st.error(st.session_state[failure_key])
    try:
        candidate = service.latest(task_id)
        if candidate is None:
            st.info('No candidate available. Review the original evidence or generate a candidate.')
        elif candidate.get('stale'):
            st.warning('Stale candidate. The case changed. Regenerate to evaluate the current evidence.')
        else:
            candidate_content(candidate, case, evidence)
            candidate_evaluation(store, task_id, candidate, evidence)
    except Exception:
        st.warning('Candidate unavailable or invalid. Continue with manual operational review.')


def operational_review(store, task_id, case, evidence, flags):
    state = case['workflow_state']
    if state == 'COMPLETED':
        st.info('Completed task. The review and audit history is available below.')
        return
    prefix = f'operation-{task_id}-{state}'
    decision = st.selectbox('Decision', ['APPROVED', 'CORRECTED', 'REJECTED', 'UNRESOLVED'], key=prefix + '-decision')
    approving = decision in ('APPROVED', 'CORRECTED')
    target = ''
    if approving:
        target = st.selectbox('Approved transition', [''] + sorted(ALLOWED_TRANSITIONS[state]),
                              format_func=lambda value: value or 'Keep current state', key=prefix + '-target')
    with st.form(f'{prefix}-{decision}-{target}'):
        owner = action = ''
        corrections = {}
        if approving:
            owner = st.text_input('Approved owner / team')
            action = st.text_input('Approved next action')
            material = st.text_input('Corrected material status (optional)')
            if material.strip():
                corrections['material_fixture_status'] = material
            if any(f['code'] in CONFLICT_CODES for f in flags):
                note = st.text_area('Conflict reconciliation rationale', help='Cite all conflicting sources and record the corrected material status to reconcile.')
                if note.strip():
                    corrections['conflict_resolution_note'] = note
        ref = None
        fields = ()
        if target == 'WORKAROUND_ACTIVE':
            fields = ('workaround_type', 'safety_approval_note', 'end_condition')
            refs = [s['source_id'] for s in case['sources'] if s.get('authorization_flag') == 'SYNTHETIC']
            ref = st.selectbox('Observation I verified supports the proposed workaround', refs, index=None,
                               format_func=evidence.label, help='Inspect the original observation. The selected source will be cited.')
        elif target == 'REASSIGNED':
            fields = ('destination_context', 'return_condition', 'local_work_exhausted')
        for field in fields:
            value = st.text_input(title(field))
            if value.strip():
                corrections[field] = value
        rationale = st.text_area('Rationale / condition verification')
        refs = st.multiselect('Supporting sources', list(evidence.numbers), format_func=evidence.label)
        if st.form_submit_button('Record human review', type='primary'):
            try:
                if ref:
                    corrections['workaround_evidence_ref'] = ref
                    refs = list(dict.fromkeys([*refs, ref]))
                store.review(task_id, state, decision, target, owner, action, rationale, refs, corrections)
                st.rerun()
            except (ValueError, PermissionError) as error:
                st.error(str(error))


def render_workbench(store, task_id, case):
    evidence = Evidence(case['sources'])
    service = CandidateService(store)
    flags = inspect_case(case)
    overview(case)
    review_flags(flags, evidence)
    candidate_panel(service, store, task_id, case, evidence)
    section('evidence', 'Original evidence')
    evidence.render()
    with st.expander('Add source observation'):
        with st.form('workbench-observation-' + task_id):
            note = st.text_area('New source observation')
            status = st.selectbox('Structured observation', [''] + list(STATUSES))
            if st.form_submit_button('Save observation'):
                try:
                    store.add_observation(task_id, 'Synthetic supervisor observation', note, status or None)
                    st.rerun()
                except (ValueError, PermissionError) as error:
                    st.error(str(error))
    section('decision', 'Supervisor decision')
    st.caption('Submitting this form records an operational decision under your signed-in identity.')
    operational_review(store, task_id, case, evidence, flags)
    section('history', 'Case history')
    reviews, versions, audit = st.tabs(['Human decisions', 'Candidate versions', 'Audit events'])
    with reviews:
        if not case['decisions']:
            st.caption('No human decisions recorded.')
        decision_history(case['decisions'], evidence)
    with versions:
        try:
            history = service.history(task_id)
            if not history:
                st.caption('No candidate versions recorded.')
            for item in history:
                copy(f'Candidate {item["candidate_id"]} · {when(item["generated_at"])}')
                details({'provider': item['provider'], 'context': 'Stale' if item['stale'] else 'Current',
                         'evaluation': 'Reviewed' if item['reviewed'] else 'Awaiting review'})
        except Exception:
            st.warning('Candidate history unavailable.')
    with audit:
        audit_history(case['audits'], evidence)
