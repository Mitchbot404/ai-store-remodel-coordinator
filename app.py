import os
from pathlib import Path
import streamlit as st
from coordinator.store import Store
from coordinator.auth import Auth, Role
from coordinator.exceptions import inspect_case, STATUSES
from coordinator.dashboard import Evidence, audit_history, decision_history, details, review_flags, stylesheet

st.set_page_config(page_title='Remodel Coordinator', layout='wide')
stylesheet()
path = Path(os.environ.get('REMODEL_DB', str(Path(__file__).parent / 'data' / 'prototype.sqlite3')))
path.parent.mkdir(parents=True, exist_ok=True)
auth = Auth(path)
try:
    actor, role = auth.identity(st.session_state.get('token'))
except PermissionError:
    st.title('Remodel coordinator')
    st.caption('Sign in to review task readiness and material blockers.')
    with st.form('login'):
        username = st.text_input('Username')
        password = st.text_input('Password', type='password')
        if st.form_submit_button('Sign in'):
            try:
                st.session_state.token = auth.login(username, password)
                st.rerun()
            except PermissionError as error:
                st.error(str(error))
    st.stop()
st.sidebar.header('Remodel coordinator')
st.sidebar.text(f'{actor} · {role.value}')
if st.sidebar.button('Sign out'):
    auth.logout(st.session_state.token)
    st.session_state.clear()
    st.rerun()
store = Store(path, st.session_state.token)
if role == Role.TECHNICAL:
    st.info('Technical role: maintain configuration and accounts through local administration. Operational records and approvals are unavailable.')
    st.stop()


st.title('Supervisor dashboard' if role == Role.SUPERVISOR else 'Task workspace')

if role in (Role.ASSOCIATE, Role.SUPERVISOR):
    intake = st.sidebar if role == Role.SUPERVISOR else st
    with intake.expander('Create remodel task', expanded=role != Role.SUPERVISOR):
        with st.form('task'):
            project = st.text_input('Synthetic project ID')
            area = st.text_input('Department / area')
            description = st.text_area('Task description')
            target = st.text_input('Target date or sequence marker')
            items = st.text_area('Required items (one per line; blank means none)')
            reporter = actor
            source = st.text_area('Source note (required when source material exists)')
            has_source = st.checkbox('Source material exists')
            if st.form_submit_button('Create task'):
                try:
                    if has_source and not source.strip():
                        raise ValueError('Record the available source information.')
                    store.create_task(project, area, description, target, [x for x in items.splitlines() if x.strip()], reporter, source_note=source)
                    st.success('Task created.')
                except ValueError as error:
                    st.error(str(error))

tasks = store.tasks()
if not tasks:
    st.info('Create a synthetic task to begin.')
else:
    names = {t["task_id"]: f"{t['department_area']} - {t['description']} ({t['task_id'][:8]})" for t in tasks}
    task_id = st.selectbox('View task', list(names), format_func=names.get)
    case = store.case(task_id)
    if role == Role.SUPERVISOR and case['blockers']:
        from coordinator.workbench import render_workbench
        render_workbench(store, task_id, case)
        st.stop()
    st.subheader(f"Current state: {case['workflow_state']}")
    details(case['task'])
    evidence = Evidence(case['sources'])
    flags = inspect_case(case)
    review_flags(flags, evidence)
    if any(f['blocking'] for f in flags):
        st.error('Review required: use the permitted UNDER_REVIEW path. Consequential changes are blocked until context is complete and conflicts are reconciled.')
    if not case['blockers'] and role in (Role.ASSOCIATE, Role.SUPERVISOR):
        with st.form('blocker'):
            kind = st.text_input('Blocker type')
            condition = st.text_area('Observed condition')
            material = st.text_input('Material / fixture status', value='UNKNOWN')
            st.caption(f'Reporter: {actor}')
            source_type = st.text_input('Source type', value='Synthetic observation')
            note = st.text_area('Supporting source note')
            if st.form_submit_button('Report blocker'):
                try:
                    store.report_blocker(task_id, kind, condition, actor, source_type, note, material)
                    st.rerun()
                except ValueError as error:
                    st.error(str(error))
    else:
        approved = [d for d in case['decisions'] if d.get('scope') != 'CANDIDATE_EVALUATION' and d['decision_type'] in ('APPROVED', 'CORRECTED')]
        latest = approved[-1] if approved else {}
        st.write('Owner:', latest.get('approved_owner', 'UNASSIGNED'), 'Next action:', latest.get('approved_next_action', 'UNASSIGNED'))
        for blocker in case['blockers']:
            details(blocker)
    st.subheader('Original evidence')
    evidence.render()
    with st.expander('Audit history'):
        audit_history(case['audits'], evidence)

    with st.form('observation'):
        update_type = st.text_input('Update source type', value='Synthetic material update')
        update_note = st.text_area('New source observation')
        update_status = st.selectbox('Structured material observation (optional)', [''] + list(STATUSES))
        if st.form_submit_button('Add observation'):
            try:
                store.add_observation(task_id, update_type, update_note, update_status or None)
                st.rerun()
            except (ValueError, PermissionError) as error:
                st.error(str(error))
    if case['decisions']:
        st.subheader('Human review history')
        decision_history(case['decisions'], evidence)
