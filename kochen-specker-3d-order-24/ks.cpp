// Exhaustive search for 3D Kochen-Specker candidate graphs of order n.
// Own minimal CDCL solver (no external code) with two lazy checks:
//   1. symmetry: reject graphs whose adjacency matrix is not lex-greatest
//      (pairs ordered column by column) among all relabelings, SMS-style;
//   2. 010-colourability: every colouring found yields a blocking clause.
// Usage: ks <n>              all candidates of order n
//        ks <n> sqfree       only C4-free + symmetry (self-test vs OEIS A006786)
//        ks <n> cubes <k>    print every surviving assignment of the first k columns
//        ks <n> cube <bits>  all candidates extending one such assignment
// A final argument "crit" keeps only edge-critical candidates (G - e is
// colourable for every edge e) and prunes with that: as soon as the edges set
// so far are non-colourable, the graph must be exactly a minimal core.
// A final argument "forbid" reads minunemb.pat (see mkpat.py) from the current
// directory and rejects any graph containing one of those patterns as a subgraph.
// Prints one line per candidate: edge bits in order (0,1),(0,2),(1,2),(0,3)...
#include <algorithm>
#include <chrono>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
using namespace std;

static int n, nVars, nEdge;
static int evar[32][32], tvar[32][32][32];
static vector<int> eu, ev; // endpoints of edge var
static vector<signed char> val; // per var: -1 unassigned, 0, 1
static vector<int> lvl, reasonOf, trail, trailLim;
static size_t qhead = 0;
struct Watch { int ci, blocker; };
static vector<vector<int>> clauses;
static vector<vector<Watch>> watches;
static vector<int> lbdOf;     // 0 = permanent clause, >0 = deletable (learnt or symmetry)
static vector<int> freeIds;
static int cubeVars = 0;      // cubes mode: stop once the first cubeVars edges are assigned
static vector<char> seen;
static bool exhausted = false;
static long long nConfl = 0, nSym = 0, nCol = 0, nDec = 0, nSol = 0, nBudget = 0, nCrit = 0;
static bool crit = false;
static long long nPat = 0;
static vector<vector<unsigned>> pats; // per pattern, per vertex: mask of earlier neighbours

static inline int pos(int v) { return 2 * v; }
static inline int neg(int v) { return 2 * v + 1; }
static inline int lval(int l) { int v = val[l >> 1]; return v < 0 ? -1 : v ^ (l & 1); }
static inline int level() { return (int)trailLim.size(); }

static void enqueue(int l, int r) {
  int v = l >> 1;
  val[v] = !(l & 1); lvl[v] = level(); reasonOf[v] = r; trail.push_back(l);
}
static void backtrack(int L) {
  if (level() <= L) return;
  for (size_t i = trail.size(); i-- > (size_t)trailLim[L];) val[trail[i] >> 1] = -1;
  trail.resize(trailLim[L]); trailLim.resize(L); qhead = trail.size();
}
static int attach(const vector<int>& c, int lbd = 0) {
  int id;
  if (freeIds.empty()) { id = (int)clauses.size(); clauses.push_back(c); lbdOf.push_back(lbd); }
  else { id = freeIds.back(); freeIds.pop_back(); clauses[id] = c; lbdOf[id] = lbd; }
  watches[c[0]].push_back({id, c[1]}); watches[c[1]].push_back({id, c[0]});
  return id;
}
static int lbd(const vector<int>& c) { // number of distinct decision levels
  static vector<int> stamp; static int tick = 0;
  if (stamp.size() < trailLim.size() + 2) stamp.resize(trailLim.size() + 64, 0);
  tick++;
  int r = 0;
  for (int l : c) if (val[l >> 1] >= 0 && stamp[lvl[l >> 1]] != tick) { stamp[lvl[l >> 1]] = tick; r++; }
  return r + 1;
}
// Drop the worse half of the deletable clauses, then rebuild all watch lists.
static void reduceDB() {
  vector<int> cand;
  for (int ci = 0; ci < (int)clauses.size(); ci++) {
    vector<int>& c = clauses[ci];
    if (c.empty() || lbdOf[ci] <= 2 || c.size() <= 3) continue;
    if (lval(c[0]) == 1 && reasonOf[c[0] >> 1] == ci) continue; // locked as a reason
    cand.push_back(ci);
  }
  sort(cand.begin(), cand.end(), [](int a, int b) {
    return lbdOf[a] != lbdOf[b] ? lbdOf[a] > lbdOf[b] : clauses[a].size() > clauses[b].size();
  });
  for (size_t i = 0; i < cand.size() / 2; i++) { clauses[cand[i]].clear(); freeIds.push_back(cand[i]); }
  for (auto& w : watches) w.clear();
  for (int ci = 0; ci < (int)clauses.size(); ci++) {
    vector<int>& c = clauses[ci];
    if (c.empty()) continue;
    watches[c[0]].push_back({ci, c[1]}); watches[c[1]].push_back({ci, c[0]});
  }
}
static int propagate() { // returns conflicting clause or -1
  while (qhead < trail.size()) {
    int fl = trail[qhead++] ^ 1; // literal that just became false
    vector<Watch>& ws = watches[fl];
    size_t i = 0, j = 0;
    for (; i < ws.size(); i++) {
      if (lval(ws[i].blocker) == 1) { ws[j++] = ws[i]; continue; }
      int ci = ws[i].ci;
      vector<int>& c = clauses[ci];
      if (c[0] == fl) swap(c[0], c[1]);
      if (lval(c[0]) == 1) { ws[j++] = {ci, c[0]}; continue; }
      bool moved = false;
      for (size_t k = 2; k < c.size(); k++)
        if (lval(c[k]) != 0) { swap(c[1], c[k]); watches[c[1]].push_back({ci, c[0]}); moved = true; break; }
      if (moved) continue;
      ws[j++] = {ci, c[0]};
      if (lval(c[0]) == 0) {
        for (i++; i < ws.size(); i++) ws[j++] = ws[i];
        ws.resize(j); qhead = trail.size();
        return ci;
      }
      enqueue(c[0], ci);
    }
    ws.resize(j);
  }
  return -1;
}
static void analyze(int ci, vector<int>& learnt, int& bt) { // first UIP
  learnt.assign(1, 0);
  int pathC = 0, p = -1;
  size_t idx = trail.size();
  do {
    for (int q : clauses[ci]) {
      if (q == p) continue;
      int v = q >> 1;
      if (!seen[v] && lvl[v] > 0) {
        seen[v] = 1;
        if (lvl[v] >= level()) pathC++; else learnt.push_back(q);
      }
    }
    while (!seen[trail[--idx] >> 1]) {}
    p = trail[idx]; ci = reasonOf[p >> 1]; seen[p >> 1] = 0; pathC--;
  } while (pathC > 0);
  learnt[0] = p ^ 1;
  // local minimization: drop a literal whose reason is covered by the rest
  vector<int> all(learnt.begin() + 1, learnt.end());
  size_t w = 1;
  for (size_t k = 1; k < learnt.size(); k++) {
    int r = reasonOf[learnt[k] >> 1];
    bool redundant = r >= 0;
    if (redundant)
      for (int q : clauses[r])
        if (q != (learnt[k] ^ 1) && !seen[q >> 1] && lvl[q >> 1] > 0) { redundant = false; break; }
    if (!redundant) learnt[w++] = learnt[k];
  }
  learnt.resize(w);
  for (int q : all) seen[q >> 1] = 0;
  bt = 0;
  size_t mi = 1;
  for (size_t k = 1; k < learnt.size(); k++)
    if (lvl[learnt[k] >> 1] > bt) { bt = lvl[learnt[k] >> 1]; mi = k; }
  if (learnt.size() > 1) swap(learnt[1], learnt[mi]);
}
static void handleConflict(int ci) {
  nConfl++;
  if (level() == 0) { exhausted = true; return; }
  vector<int> learnt; int bt;
  analyze(ci, learnt, bt);
  int l = lbd(learnt);
  backtrack(bt);
  if (learnt.size() == 1) enqueue(learnt[0], -1);
  else enqueue(learnt[0], attach(learnt, l));
}
// Add a clause at any point of the search, restoring solver invariants.
static void addClause(vector<int> c, bool deletable = false) {
  sort(c.begin(), c.end());
  c.erase(unique(c.begin(), c.end()), c.end());
  vector<int> d;
  for (size_t i = 0; i < c.size(); i++) {
    if (i + 1 < c.size() && c[i + 1] == (c[i] ^ 1)) return; // tautology
    int x = lval(c[i]);
    if (x >= 0 && lvl[c[i] >> 1] == 0) { if (x == 1) return; else continue; }
    d.push_back(c[i]);
  }
  if (d.empty()) { exhausted = true; return; }
  if (d.size() == 1) { backtrack(0); enqueue(d[0], -1); return; }
  auto key = [](int l) { return lval(l) != 0 ? (1 << 30) : lvl[l >> 1]; };
  sort(d.begin(), d.end(), [&](int a, int b) { return key(a) > key(b); });
  int nf = 0;
  for (int l : d) nf += lval(l) != 0;
  int lb = deletable ? lbd(d) : 0;
  if (nf >= 2) { attach(d, lb); return; }
  if (nf == 1) {
    int L = lvl[d[1] >> 1];
    if (lval(d[0]) == 1 && lvl[d[0] >> 1] <= L) { attach(d, lb); return; }
    backtrack(L);
    enqueue(d[0], attach(d, lb));
    return;
  }
  backtrack(lvl[d[0] >> 1]);
  handleConflict(attach(d, lb));
}

// --- symmetry: find injective pi with pi(G) > G for every completion --------
static int pi_[32];
static bool usedv[32];
static long long symNodes, symBudget;
static vector<int> symReason;
static bool symDfs(int m) {
  if (m == n) return false;
  if (++symNodes > symBudget) return false;
  for (int x = 0; x < n; x++) {
    if (usedv[x]) continue;
    size_t rs = symReason.size();
    int res = 0; // 1 = strictly greater found, -1 = prune
    for (int i = 0; i < m && res == 0; i++) {
      int va = evar[i][m], vb = evar[pi_[i]][x];
      if (va == vb) continue;
      int a = val[va], b = val[vb];
      if (a == 0 && b == 1) { symReason.push_back(pos(va)); symReason.push_back(neg(vb)); res = 1; }
      else if (b == 1) symReason.push_back(neg(vb)); // a is 1 or unassigned
      else if (a == 0) symReason.push_back(pos(va)); // b is 0 or unassigned
      else res = -1;
    }
    if (res == 1) return true;
    if (res == 0) {
      pi_[m] = x; usedv[x] = true;
      bool f = symDfs(m + 1);
      usedv[x] = false;
      if (f) return true;
    }
    symReason.resize(rs);
  }
  return false;
}
static bool symCheck(vector<int>& cl, long long budget) {
  symNodes = 0; symBudget = budget; symReason.clear();
  memset(usedv, 0, sizeof usedv);
  bool f = symDfs(0);
  if (symNodes > symBudget) nBudget++;
  if (f) cl = symReason;
  return f;
}

// --- 010-colouring of a fully assigned graph --------------------------------
static unsigned adjm[32];
static unsigned ones, zeros;
static bool colDfs(int v) {
  if (v == n) return true;
  if (!(adjm[v] & ones)) {
    ones |= 1u << v;
    if (colDfs(v + 1)) return true;
    ones &= ~(1u << v);
  }
  unsigned z = adjm[v] & zeros;
  bool ok = true;
  for (unsigned t = z; t && ok; t &= t - 1) {
    int a = 0; while (!((t >> a) & 1)) a++;
    if (adjm[a] & z) ok = false; // triangle v,a,b all 0
  }
  if (ok) {
    zeros |= 1u << v;
    if (colDfs(v + 1)) return true;
    zeros &= ~(1u << v);
  }
  return false;
}
static void loadAdj() { // graph of the edges currently true
  for (int i = 0; i < n; i++) {
    adjm[i] = 0;
    for (int j = 0; j < n; j++) if (i != j && val[evar[i][j]] == 1) adjm[i] |= 1u << j;
  }
}
// Is adjm colourable? Tries the previous colouring first.
static bool colourNow() {
  bool ok = true;
  for (int v = 0; v < n && ok; v++) {
    if (ones >> v & 1) { if (adjm[v] & ones) ok = false; continue; }
    unsigned z = adjm[v] & ~ones;
    for (unsigned t = z; t && ok; t &= t - 1) {
      int a = 0; while (!((t >> a) & 1)) a++;
      if (adjm[a] & z) ok = false;
    }
  }
  if (ok) { zeros = ((1u << n) - 1) & ~ones; return true; }
  ones = zeros = 0;
  return colDfs(0);
}
// adjm is non-colourable: shrink it to a minimal non-colourable edge set,
// trying to drop the latest edges first. Leaves the core in adjm and C.
static void core(vector<int>& C) {
  C.clear();
  for (int e = nEdge - 1; e >= 0; e--) {
    if (val[e] != 1) continue;
    int u = eu[e], v = ev[e];
    adjm[u] &= ~(1u << v); adjm[v] &= ~(1u << u);
    ones = zeros = 0;
    if (colDfs(0)) { adjm[u] |= 1u << v; adjm[v] |= 1u << u; C.push_back(e); }
  }
  ones = zeros = 0;
}
static bool colourable(vector<int>& cl) {
  loadAdj();
  ones = zeros = 0;
  if (!colDfs(0)) return false;
  cl.clear();
  for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) {
    if ((ones >> i & 1) && (ones >> j & 1)) cl.push_back(pos(evar[i][j]));
    if ((zeros >> i & 1) && (zeros >> j & 1))
      for (int k = j + 1; k < n; k++) if (zeros >> k & 1) cl.push_back(pos(tvar[i][j][k]));
  }
  return true;
}

// --- forbidden subgraphs ------------------------------------------------------
static int phi[32];
static bool patDfs(const vector<unsigned>& back, size_t i, unsigned used) {
  if (i == back.size()) return true;
  unsigned cand = ((1u << n) - 1) & ~used;
  for (unsigned t = back[i]; t; t &= t - 1) {
    int j = 0; while (!((t >> j) & 1)) j++;
    cand &= adjm[phi[j]];
  }
  for (; cand; cand &= cand - 1) {
    int x = 0; while (!((cand >> x) & 1)) x++;
    phi[i] = x;
    if (patDfs(back, i + 1, used | 1u << x)) return true;
  }
  return false;
}
// Does the graph of true edges contain a forbidden pattern? If so cl forbids that copy.
static bool forbidden(vector<int>& cl) {
  static unsigned last[32]; // graph at the last negative answer
  loadAdj();
  if (!memcmp(adjm, last, sizeof adjm)) return false;
  for (auto& back : pats)
    if (patDfs(back, 0, 0)) {
      cl.clear();
      for (size_t i = 0; i < back.size(); i++)
        for (unsigned t = back[i]; t; t &= t - 1) {
          int j = 0; while (!((t >> j) & 1)) j++;
          cl.push_back(neg(evar[phi[i]][phi[j]]));
        }
      return true;
    }
  memcpy(last, adjm, sizeof adjm);
  return false;
}

int main(int argc, char** argv) {
  if (argc < 2) { fprintf(stderr, "usage: ks <n> [sqfree | cubes <k> | cube <bits>]\n"); return 1; }
  n = atoi(argv[1]);
  bool sqfree = argc > 2 && !strcmp(argv[2], "sqfree");
  if (argc > 3 && !strcmp(argv[2], "cubes")) { int k = atoi(argv[3]); cubeVars = k * (k - 1) / 2; }
  const char* cube = argc > 3 && !strcmp(argv[2], "cube") ? argv[3] : "";
  crit = !strcmp(argv[argc - 1], "crit");
  if (!strcmp(argv[argc - 1], "forbid")) {
    FILE* f = fopen("minunemb.pat", "r");
    if (!f) { fprintf(stderr, "minunemb.pat not found\n"); return 1; }
    int k, m;
    while (fscanf(f, "%d %d", &k, &m) == 2) {
      vector<unsigned> back(k, 0);
      for (int i = 0, a, b; i < m && fscanf(f, "%d %d", &a, &b) == 2; i++) back[b] |= 1u << a;
      pats.push_back(back);
    }
    fclose(f);
  }
  if (n < 1 || n > 30) { fprintf(stderr, "n out of range\n"); return 1; }
  auto t0 = chrono::steady_clock::now();
  for (int j = 0; j < n; j++) for (int i = 0; i < j; i++) {
    evar[i][j] = evar[j][i] = nVars++; eu.push_back(i); ev.push_back(j);
  }
  nEdge = nVars;
  if (!sqfree)
    for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) for (int k = j + 1; k < n; k++)
      tvar[i][j][k] = nVars++;
  val.assign(nVars, -1); lvl.assign(nVars, 0); reasonOf.assign(nVars, -1);
  seen.assign(nVars, 0); watches.resize(2 * nVars);

  // C4-free: three 4-cycles on each 4-set
  for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++)
    for (int c = b + 1; c < n; c++) for (int d = c + 1; d < n; d++) {
      addClause({neg(evar[a][b]), neg(evar[b][c]), neg(evar[c][d]), neg(evar[d][a])});
      addClause({neg(evar[a][b]), neg(evar[b][d]), neg(evar[d][c]), neg(evar[c][a])});
      addClause({neg(evar[a][c]), neg(evar[c][b]), neg(evar[b][d]), neg(evar[d][a])});
    }
  if (!sqfree) {
    for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) for (int k = j + 1; k < n; k++) {
      int t = tvar[i][j][k];
      addClause({neg(t), pos(evar[i][j])}); addClause({neg(t), pos(evar[i][k])});
      addClause({neg(t), pos(evar[j][k])});
      addClause({pos(t), neg(evar[i][j]), neg(evar[i][k]), neg(evar[j][k])});
    }
    for (int v = 0; v < n; v++) {
      vector<int> c; // v lies in a triangle
      for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) {
        if (i == v || j == v) continue;
        int x[3] = {v, i, j}; sort(x, x + 3);
        c.push_back(pos(tvar[x[0]][x[1]][x[2]]));
      }
      addClause(c);
      for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) { // degree >= 3
        if (a == v || b == v) continue;
        vector<int> d;
        for (int u = 0; u < n; u++) if (u != v && u != a && u != b) d.push_back(pos(evar[v][u]));
        addClause(d);
      }
    }
  }

  for (int e = 0; cube[e]; e++) addClause({cube[e] == '1' ? pos(e) : neg(e)});

  long long nextReduce = 4000;
  while (!exhausted) {
    int ci = propagate();
    if (ci >= 0) { handleConflict(ci); continue; }
    if (nConfl >= nextReduce) { reduceDB(); nextReduce = nConfl + 4000 + nConfl / 10; }
    int nxt = -1;
    for (int e = 0; e < nEdge; e++) if (val[e] < 0) { nxt = e; break; }
    vector<int> cl;
    if (!pats.empty() && forbidden(cl)) { nPat++; addClause(cl); continue; }
    if (symCheck(cl, nxt < 0 ? (1LL << 62) : 20000)) { nSym++; addClause(cl, true); continue; }
    if (cubeVars && (nxt < 0 || nxt >= cubeVars)) { // emit and block this prefix
      nSol++;
      for (int e = 0; e < cubeVars; e++) { putchar('0' + val[e]); cl.push_back(val[e] ? neg(e) : pos(e)); }
      putchar('\n');
      addClause(cl);
      continue;
    }
    if (crit) {
      static unsigned critAdj[32]; static bool critValid = false; // last edge set proved critical
      loadAdj();
      bool isCrit = critValid && !memcmp(adjm, critAdj, sizeof adjm);
      if (!isCrit && !colourNow()) {
        vector<int> C; core(C);
        vector<char> inC(nEdge, 0); int deg[32] = {0}, f = -1; bool low = false;
        for (int e : C) { inC[e] = 1; deg[eu[e]]++; deg[ev[e]]++; }
        for (int v = 0; v < n; v++) low |= deg[v] < 3;
        // a proper supergraph of the core is not critical; the core itself fails min degree if low
        if (!low) for (int e = 0; e < nEdge; e++) if (val[e] == 1 && !inC[e] && (f < 0 || lvl[e] < lvl[f])) f = e;
        if (low || f >= 0) {
          cl.clear();
          for (int e : C) cl.push_back(neg(e));
          if (f >= 0) cl.push_back(neg(f));
          nCrit++; addClause(cl, true);
          continue;
        }
        loadAdj(); memcpy(critAdj, adjm, sizeof adjm); critValid = isCrit = true;
      }
      if (isCrit && nxt >= 0) { // the graph must be exactly this edge set
        nDec++; trailLim.push_back((int)trail.size()); enqueue(neg(nxt), -1);
        continue;
      }
      if (isCrit) {
        nSol++;
        cl.clear();
        for (int e = 0; e < nEdge; e++) { putchar('0' + val[e]); if (val[e]) cl.push_back(neg(e)); }
        putchar('\n');
        addClause(cl);
        continue;
      }
    }
    if (nxt < 0) {
      if (!sqfree && colourable(cl)) { nCol++; addClause(cl); continue; }
      nSol++;
      cl.clear();
      for (int e = 0; e < nEdge; e++) { putchar('0' + val[e]); cl.push_back(val[e] ? neg(e) : pos(e)); }
      putchar('\n');
      addClause(cl);
      continue;
    }
    nDec++;
    trailLim.push_back((int)trail.size());
    enqueue(pos(nxt), -1);
  }
  double sec = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
  fprintf(stderr, "n=%d solutions=%lld time=%.2fs decisions=%lld conflicts=%lld symClauses=%lld "
                  "colClauses=%lld symBudgetHits=%lld clauses=%zu critClauses=%lld patClauses=%lld\n",
          n, nSol, sec, nDec, nConfl, nSym, nCol, nBudget, clauses.size(), nCrit, nPat);
  return 0;
}
