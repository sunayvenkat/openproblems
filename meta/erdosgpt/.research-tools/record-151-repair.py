"""Persist the completed 41-vertex search and the filters it revealed."""
import json
from pathlib import Path

root = Path(__file__).resolve().parent.parent
read = lambda name: json.loads((root / name).read_text(encoding='utf-8-sig'))
path = root / 'tasks/conjectures-goal-20261113.json'
state = read('tasks/conjectures-goal-20261113.json')
run = read('erdos151-ramsey-repair-141126151.json')
verification = read('erdos151-repair-verification.json')
colors = read('erdos151-five-color-filter.json')
obstruction = read('erdos151-edge-deletion-obstruction.json')
assert run['accepted'] == run['distinct_graphs'] == 5000
assert run['candidate'] is None and not run['unknown_graphs']
assert verification['endpoints_checked'] == 20 and verification['all_valid']
assert len(colors['records']) == 20
assert all(r['status'] == 'five_coloring' for r in colors['records'])
assert obstruction['beta'] == 6 and len(obstruction['deletions']) == 30
assert all(r['beta'] == 7 for r in obstruction['deletions'])
state['erdos151_ramsey_repair'] = {
    'n': 41, 'target': 10, 'restarts': run['restarts'], 'steps': run['accepted'],
    'distinct_graphs': run['distinct_graphs'], 'solver_calls': run['solver_calls'],
    'source': 'https://cs.indstate.edu/ge/RAMSEY/g.3.11.46',
    'ramsey_threshold_source': 'https://arxiv.org/abs/2401.00392',
    'threshold': 'R(3,10)<=41 ensures H(41)>=10. A verified beta<=9 graph would therefore refute the full conjecture.',
    'result': 'No numerical infeasibility candidate or unknown case. All 20 final graphs have independently verified 10-set witnesses and proper five-colorings.',
    'verification': verification,
    'scope': 'Finite randomized search, not an exhaustive result for all graphs on 41 vertices. Independent integer verification covers the 20 saved endpoints, not every intermediate graph.',
    'files': ['erdos151-exoo46.txt', 'erdos151-ramsey-repair.py',
              'erdos151-ramsey-repair-141126151.json', 'erdos151-repair-verify.py',
              'erdos151-repair-verification.json', 'erdos151-five-color-check.py',
              'erdos151-five-color-filter.json'],
    'implementation_audit': 'An initial weighted-objective run was intentionally stopped after three completed restarts. Seed filtering was moved before graph construction and the solver was changed to feasibility. An endpoint-check omission was fixed, and the corrected deterministic 5000-step run was completed. Duplicate preliminary runs are not added to the distinct-graph total.'}
state['erdos151_structural_reductions'] = {
    'spanner_criterion': 'If G has a spanning triangle-free subgraph R containing an edge from every maximal clique of G of size>=2, then beta(G)>=alpha(R)>=H(n).',
    'five_color_case': 'Every graph with a proper coloring in {0,...,4} has such an R: keep edges whose color difference is +/-1 mod5, then add all maximal edges (edges in no triangle). A triangle has three distinct colors, which cannot all be mutually nonadjacent in C5, so every clique of size>=3 is hit. The lifted C5 has no triangle, and adding an edge in no G-triangle creates no triangle. Thus every five-colorable graph satisfies the conjecture.',
    'one_triangle_case': 'Graphs with at most one triangle satisfy the conjecture. Delete one edge of the unique triangle. The result R is triangle-free and still hits that triangle and every other maximal clique, which is an unchanged edge.',
    'first_counterexample_order': 'Vertex deletion cannot increase beta: every clique-free set in G-v remains clique-free in G. Hence if n is the least order of any counterexample, H(n)>H(n-1), so n is a Ramsey threshold R(3,H(n)), and beta(G)=H(n)-1.',
    'invalid_elimination_lemma': 'It is false that every graph containing triangles has a triangle edge whose deletion does not increase beta. The explicitly constructed icosahedron has beta=6, whereas every one-edge deletion has beta=7.',
    'obstruction_file': 'erdos151-edge-deletion-obstruction.json',
    'obstruction_verifier': 'erdos151-edge-deletion-check.py',
    'future_filter': 'A counterexample must require at least six colors and have no triangle-free spanning subgraph hitting all maximal cliques. These are necessary filters only. The proper five-colorings were checked for the 20 saved endpoints, not all 5000 intermediate graphs.',
    'status': 'Partial reductions and an auxiliary-lemma counterexample; no solution of the full target and no novelty claim.'}
state['latest_continuation'] = {
    'date_local': '2026-11-13', 'full_solution_found': False, 'goal_status': 'active',
    'progress_classification': 'Finite counterexample search completed with saved witnesses; exact obstruction to triangle-edge elimination and a five-color sufficient condition change the next search action. No full target resolution.',
    'all_launched_processes_completed_or_intentionally_stopped': True,
    'external_submission_made': False,
    'do_not_repeat': 'The corrected 5000-graph Ramsey repair walk at seed141126151; all 20 endpoints are five-colorable. Do not continue similar unfiltered graph walks without first leaving the triangle-free-spanner sufficient class.'}
assert state['full_solution_found'] is False and state['goal_achieved'] is False
path.write_text(json.dumps(state, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
assert read('tasks/conjectures-goal-20261113.json')['latest_continuation']['goal_status'] == 'active'
notes_path = root / 'marcus-goal-state.txt'
notes = notes_path.read_text(encoding='utf-8')
marker = '151 RAMSEY REPAIR AND STRUCTURAL FILTERS'
if marker not in notes:
    notes += '\n' + marker + '''
Goal still active; no full solution. R(3,10)<=41 is verified from
https://arxiv.org/abs/2401.00392, so beta<=9 on41 vertices would suffice.
Exoo46 adjacency was read at https://cs.indstate.edu/ge/RAMSEY/g.3.11.46
and saved in erdos151-exoo46.txt; symmetry and triangle-freeness checked.
Corrected erdos151-ramsey-repair.py completed20*250 steps:5000 distinct
graphs,4932 feasibility calls,no candidate,no unknown. Final20 graphs
all have saved10-set witnesses, independently checked by enumerating every
subset of each witness with integer adjacency masks. All20 also have
proper5-colorings, verified in erdos151-five-color-filter.json.
The preliminary stopped/unchecked-endpoint runs duplicate portions of the
corrected walk and are not additional5000-graph results.
Five-color theorem: lift red C5 edges through a proper5-coloring; this
spanning subgraph is triangle-free and meets every clique of size>=3.
Add all maximal edges; these lie in no G-triangle and cannot create a
triangle. Independent sets in the resulting R are clique-free in G, so
beta(G)>=alpha(R)>=H(n). Thus counterexamples require at least6 colors
and, more strongly, no such triangle-free maximal-clique-hitting spanner.
This condition is not claimed sufficient for a counterexample.
At most one triangle is likewise handled by deleting a triangle edge.
Minimum counterexample order must be a Ramsey jump, since beta(G-v)<=beta(G).
Auxiliary monotone triangle-edge elimination is FALSE: the12-vertex
icosahedron has beta6, and deleting any of its30 edges gives beta7.
erdos151-edge-deletion-check.py proves this by exact enumeration of all
subsets of every graph; data in erdos151-edge-deletion-obstruction.json.
Do not pursue that elimination lemma again or claim the icosahedron
refutes151. These are partial results, with no independently checked novelty.
All processes were completed or intentionally stopped. No external submission.
'''
notes_path.write_text(notes, encoding='utf-8')
print('Recorded 41-vertex finite search and structural filters; full goal unresolved.')
