"""Record completed experiments without turning finite evidence into a solution."""
import json
from pathlib import Path

root = Path(__file__).resolve().parent.parent
read = lambda name: json.loads((root / name).read_text(encoding='utf-8-sig'))
path = root / 'tasks/conjectures-goal-20261113.json'
state = read('tasks/conjectures-goal-20261113.json')
assert state['goal_achieved'] is False and state['full_solution_found'] is False
graph = read('erdos151-circulant-42-verification.json')
assert (graph['rawGraphs'], graph['representatives']) == (12392, 2220)
pattern = read('erdos423-pattern-2000000.json')
assert pattern['count'] == 1998381
spectral = [read(f'mdo-spectral-lp-{n}-131126.json') for n in (5, 6)]
assert all(r['completed'] == 250 and r['best_normalized_signed_gap'] < 0 for r in spectral)
independent = read('mdo-spectral-lp-verification.json')
assert len(independent['results']) == 2
tangent = [read(f'mdo-circle-tangent-{n}-131126.json') for n in (4, 5, 6)]
assert [r['completed'] for r in tangent] == [2000, 3000, 3000]
assert all(r['candidate'] is None and r['best_jet_separation'] < 1e-7 for r in tangent)
state['erdos151_circulant_check'] = {
    'vertices': 42, 'maximum_degree': 9, 'raw_graphs': 12392, 'representatives': 2220,
    'family': 'Circulants with at most four opposite jump pairs, plus an optional half-turn.',
    'result': 'Every representative has a saved 10-set avoiding all maximal cliques of size at least two.',
    'verification': 'Independent integer-bit-mask enumeration of every clique in every witness and every raw jump set.',
    'files': ['erdos151-circulant-search.py', 'erdos151-circulant-42.json',
              'erdos151-verify-circulants.mjs', 'erdos151-circulant-42-verification.json'],
    'ramsey_bridge': 'H(42)=10: R(3,10)<=42 gives the lower bound; R(3,11)>=47 gives a 46-vertex triangle-free graph with alpha<=10, hence an induced 42-vertex example.',
    'ramsey_source': 'https://www.cs.rit.edu/~spr/PUBL/e3k12.pdf, Table 1 and preceding paragraph, p.5.',
    'degree_argument': 'The neighborhood of a vertex contains no maximal clique, since every clique in it extends by that vertex. Hence beta(G)>=Delta(G). All remaining 42-vertex circulants of degree>=10 also satisfy the bound.',
    'scope': 'Every 42-vertex circulant satisfies Erdős 151, combining the finite degree<=9 enumeration with the degree argument. Other graph families and the full conjecture are unresolved.'}
state['erdos151_random_route_obstruction'] = {
    'result': 'Dense random-graph maximal-clique hypergraph heuristics ignore the deterministically clique-free neighborhoods. Since beta(G)>=Delta(G), only graphs with maximum degree below H(n) can be counterexamples.',
    'warning': 'No random-graph disproof, relevant tail estimate or new universal lower bound was proved.'}
state['erdos423_pattern_check'] = {
    'limit': pattern['limit'], 'terms': pattern['count'], 'holes': pattern['limit'] - pattern['count'],
    'files': ['erdos423-pattern-check.mjs', 'erdos423-pattern-2000000.json'],
    'checks': 'Exact first 20 terms and agreement of independent membership algorithms through 500.',
    'result': 'Finite binary-kernel signatures grow rapidly; no simple finite-state recurrence identified.',
    'scope': 'No density proof, no proof of nonautomaticity and no computational-range novelty claim.'}
state['mdo_lp_and_circle_search'] = {
    'spectral_runs': [{k: v for k, v in r.items() if k != 'best_case'} for r in spectral],
    'saved_cases_independently_recomputed': independent,
    'tangent_runs': tangent,
    'tangent_reduction': 'At a common-circle background, rotate all permutation products to real c_sigma and the determinant to real c. Let g_sigma and g be the imaginary radial derivatives. A strict separation lambda*c+g.r > max_sigma(lambda*c_sigma+g_sigma.r) yields an actual MOC counterexample under sufficiently small radial perturbation, using normal phase*(epsilon*lambda+i). No such separator was found.',
    'files': ['mdo-spectral-lp.py', 'mdo-spectral-lp-verify.py', 'mdo-circle-tangent.py'],
    'scope': 'Finite floating-point experiments only, with fixed unitaries. No positive candidate, completeness, global-optimality or universal proof.'}
state['recent_literature_transfer_audit'] = {
    'repository': 'https://github.com/openai/math/tree/main/preprints',
    'claims_read': {
        'The joint Dickman law for consecutive integers': 'Two adjacent integers only; it does not supply an arbitrary-length smooth block for Erdős 389.',
        'Short Egyptian fractions': 'O(log log b) terms with unrestricted denominators; no direct proof of the restricted-denominator excess in Erdős 295.',
        'Primitive roots for every admissible integer base': 'At least c_a*x/(log x)^2 in dyadic intervals, not the positive prime-relative density required by the catalog Artin target.',
        'Cycle-clique Ramsey numbers': 'Regime m>=n; it does not give R(C4,K_n)=O(n^(2-c)) as n grows.',
        'Weighted Dilation Graphs, Smooth Shifted Primes, and Totient Fibers': 'Large fibers and smooth shifted primes; no implication to minimum inverse-totient ratio or exact LIS extremality proved here.'},
    'verification': 'Abstracts/theorem statements read for relevance only. These large proofs were not independently audited or imported as a resolution.'}
state['latest_continuation'] = {
    'date_local': '2026-11-13', 'full_solution_found': False, 'goal_status': 'active',
    'progress_classification': 'Exact finite graph witnesses, finite sequence evidence and new structured MOC search; no full target resolution.',
    'all_launched_processes_completed': True, 'external_submission_made': False,
    'do_not_repeat': 'The 2220 circulants; sequence binary-kernel test through 2e6; 250 spectral LP restarts each in dimensions 5 and 6; circle tangent tests 2000/3000/3000 in dimensions 4/5/6.'}
path.write_text(json.dumps(state, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
assert read('tasks/conjectures-goal-20261113.json')['full_solution_found'] is False

notes_path = root / 'marcus-goal-state.txt'
notes = notes_path.read_text(encoding='utf-8-sig')
if notes.startswith('ACTIVE GOAL, fixed selection:'):
    notes = '\n'.join([
        'ACTIVE GOAL: completely solve one target from conjectures.io; the user permits any problem.',
        'Full goal remains unachieved. No full proof or counterexample has been obtained.',
        'Old fixed-Marcus selection language below is historical, not a current user constraint.',
        'The user does not require Lean formalization.'] + notes.splitlines()[4:]) + '\n'
marker = 'CONTINUATION: CIRCULANTS, SEQUENCE KERNELS AND MOC TANGENTS'
if marker not in notes:
    notes += '\n' + marker + '''
No complete solution; goal active. See tasks/conjectures-goal-20261113.json.
Erdos151: 12392 raw circulants on42 vertices, 2220 unit-equivalence
representatives with degree<=9, all have exactly checked valid 10-set
witnesses. Independent BigInt verifier checks every clique in each set.
H(42)=10 follows from R(3,10)<=42 and R(3,11)>=47 in primary Goedgebeur--
Radziszowski Table1. Thus this finite family satisfies151, not all graphs.
Erdos423: exact membership through2000000 gives1998381 terms and1619holes;
rapidly growing finite binary-kernel signatures reveal no simple automaton.
No density proof, nonautomaticity proof or larger-range record claimed.
MOC: mdo-spectral-lp.py completed250 restarts each in orders5 and6,
with Fourier/random unitaries and additionally Paley conference in order6.
Best signed normalized gaps -0.021207667776473416 and -0.04104022857195464.
Saved cases independently checked by Leibniz determinants and a separate hull.
Initial separation assertion failed at default LP tolerance; tighter solver
tolerance and direct checks passed for all accepted runs. No failing output
was included in the totals. No counterexample or universal theorem.
Common-circle tangent LP uses a first-order convex-hull separation as a
sufficient counterexample test, then checks any candidate at finite epsilon.
2000/3000/3000 samples in orders4/5/6 found no separation above roundoff.
No first-order positivity theorem is proved. All launched processes ended.
New OpenAI math preprint abstracts screened: joint Dickman is two-point,
short Egyptian fractions has unrestricted denominators, Artin gives
infinitude not positive relative density, and cycle-clique uses m>=n.
These do not directly solve the corresponding catalog targets. The full
papers were not independently verified. Do not import a stronger theorem.
'''
extra_marker = '151 DEGREE COROLLARY AND RANDOM-GRAPH OBSTRUCTION'
if extra_marker not in notes:
    notes += '\n' + extra_marker + '''
Every neighborhood contains no maximal clique: any contained clique extends
by its center. Thus beta>=Delta. Degree>=10 handles every other circulant
on42 vertices, so together with the exact enumeration all42-vertex
circulants satisfy151. This is a finite-order class, not the full target.
The same elementary bound invalidates the dense-random-graph heuristic:
maximal-clique hyperedges have exceptional large independent neighborhoods.
No random-graph disproof or new asymptotic theorem was obtained.
'''
notes_path.write_text(notes, encoding='utf-8')
print('Recorded completed finite experiments; no full solution, goal active.')
