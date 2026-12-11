import Std
import Std.Internal.Rat

/-!
# Erdős 829 — sums of two nonnegative cubes

Standalone companion to `reports/Erdős 829 novelty audit.md` at the workspace
root. Checked with Lean 4.19.0, using its standard library.

* Theorems below have kernel-checked proofs. Concrete examples use `decide`.
* In namespace `Statements`, definitions returning `Prop` record the target
  and manuscript results. Defining one does not supply a proof of it.
* The final notes identify research for which this file gives only prose.
-/

namespace Erdos829

abbrev Pair := Nat × Nat

def cubeSum (p : Pair) : Nat := p.1 ^ 3 + p.2 ^ 3

/-- Canonical orientation counts a positive pair only once. -/
def primitiveAt (n : Nat) (p : Pair) : Bool :=
  0 < p.1 && p.1 ≤ p.2 && cubeSum p == n && p.1.gcd p.2 == 1

private def coordinateRange (n : Nat) : Nat → Nat → List Nat
  | 0, _ => []
  | fuel+1, a =>
    if a^3 ≤ n then a :: coordinateRange n fuel (a+1) else []

private def coordinates (n : Nat) : List Nat := coordinateRange n (n+1) 0

/-- Ordered pairs, including zero and the diagonal. Every coordinate is ≤ n
when n > 0. The range also includes the unique pair for n = 0. -/
def pairs (n : Nat) : List Pair :=
  let cs := coordinates n
  cs.flatMap fun a => (cs.filter (fun b => a^3+b^3 == n)).map (fun b => (a,b))

def orderedCount (n : Nat) : Nat := (pairs n).length

def positiveCount (n : Nat) : Nat :=
  ((pairs n).filter (fun p => 0 < p.1 && p.1 ≤ p.2)).length

def primitiveCount (d q : Nat) : Nat :=
  let n := d * q ^ 3
  ((pairs n).filter (primitiveAt n)).length

def divisors (m : Nat) : List Nat :=
  (List.range (m+1)).filter (fun q => 0 < q && m % q == 0)

def occupied (d m : Nat) : List Nat :=
  (divisors m).filter (fun q => 0 < primitiveCount d q)

def denominatorCount (d m : Nat) : Nat := (occupied d m).length

def fiberSum (d m : Nat) : Nat :=
  ((divisors m).map (primitiveCount d)).sum

def CubeFree (d : Nat) : Prop := 0 < d ∧ ∀ t : Nat, 2 ≤ t → ¬ t ^ 3 ∣ d

def SquareFree (d : Nat) : Prop := 0 < d ∧ ∀ t : Nat, 2 ≤ t → ¬ t ^ 2 ∣ d

/-- The integral square identity, written without division or truncated
subtraction. Here (a,a+t) is the pair, s=2a+t is its sum, and t its difference. -/
theorem discriminant_identity (a t : Nat) :
    4 * (a ^ 3 + (a+t) ^ 3) = (2*a+t) * ((2*a+t)^2 + 3*t^2) := by
  have two (x : Nat) : 2*x = x+x := by omega
  have three (x : Nat) : 3*x = x+x+x := by omega
  have four (x : Nat) : 4*x = x+x+x+x := by omega
  simp only [two, three, four, Nat.pow_succ, Nat.pow_zero, Nat.one_mul, Nat.mul_add, Nat.add_mul]
  simp only [Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm]
  omega

/-- Recognize exactly the positive pairs with a given sum. The two linear
conditions encode positivity and parity without division. -/
theorem exact_sum_iff (n s : Nat) :
    (∃ a b : Nat, 0 < a ∧ a ≤ b ∧ a+b = s ∧ a^3+b^3 = n) ↔
    ∃ a t : Nat, 0 < a ∧ s = 2*a+t ∧ 4*n = s*(s^2+3*t^2) := by
  constructor
  · rintro ⟨a,b,ha,hab,hs,hn⟩
    let t := b-a
    have hb : b = a+t := by dsimp [t]; omega
    refine ⟨a,t,ha,by omega,?_⟩
    have h := discriminant_identity a t
    rw [← hn, hb]
    have hsum : s = 2*a+t := by omega
    simpa only [hsum] using h
  · rintro ⟨a,t,ha,hs,he⟩
    refine ⟨a,a+t,ha,by omega,by omega,?_⟩
    rw [hs] at he
    have h := discriminant_identity a t
    omega

/-- Dividing by the gcd gives a primitive pair and extracts a cube factor. -/
theorem remove_gcd (a b : Nat) (ha : 0 < a) :
    let g := a.gcd b
    (a/g).gcd (b/g) = 1 ∧ a^3+b^3 = g^3*((a/g)^3+(b/g)^3) := by
  dsimp only
  let g := a.gcd b
  have hga : g ∣ a := Nat.gcd_dvd_left a b
  have hgb : g ∣ b := Nat.gcd_dvd_right a b
  have hg : 0 < g := Nat.gcd_pos_of_pos_left b ha
  constructor
  · exact (Nat.gcd_div hga hgb).trans (Nat.div_self hg)
  · change a^3+b^3 = g^3*((a/g)^3+(b/g)^3)
    rw [Nat.mul_add, ← Nat.mul_pow, ← Nat.mul_pow,
      Nat.mul_div_cancel' hga, Nat.mul_div_cancel' hgb]

/-- The finite counting step in A + B. It applies to any list of fiber sizes. -/
theorem count_fibers (sizes : List Nat) (K : Nat) (hk : ∀ x ∈ sizes, x ≤ K) :
    (sizes.filter (fun x => 0 < x)).length ≤ sizes.sum ∧
    sizes.sum ≤ (sizes.filter (fun x => 0 < x)).length * K := by
  induction sizes with
  | nil => simp
  | cons x xs ih =>
    have ⟨h₁,h₂⟩ := ih (fun z hz => hk z (by simp [hz]))
    have hx := hk x (by simp)
    cases x with
    | zero => simpa using And.intro h₁ h₂
    | succ x =>
      simp [List.filter_cons, Nat.succ_mul] at *
      omega

/-- Four distinct unordered positive pairs at the square-free seed used in
the construction. Checking these coordinates does not enumerate the fiber. -/
def fourAt (n : Nat) : Prop :=
  ∃ ps : List Pair, ps.length = 4 ∧ ps.Nodup ∧ ∀ p ∈ ps, primitiveAt n p = true

theorem four_pair_seed : fourAt 2724248230569896697541 := by
  let ps : List Pair := [(10230894,11824693),(8518752,12818077),
    (3515718,13891669),(7975069,13039368)]
  refine ⟨ps, rfl, by decide, ?_⟩
  intro p hp
  simp [ps] at hp
  rcases hp with h | h | h | h <;> subst p <;> decide

theorem taxicab_counts : orderedCount 1729 = 4 ∧ positiveCount 1729 = 2 ∧
    primitiveCount 1729 1 = 2 ∧ occupied 1729 1 = [1] := by decide

theorem distinct_denominator_example : positiveCount 4104 = 2 ∧
    occupied 19 6 = [2, 3] ∧ fiberSum 19 6 = 2 := by decide

/-- The finite enumerator is complete, including the zero case. -/
private theorem mem_coordinateRange (n fuel a x : Nat) :
    x ∈ coordinateRange n fuel a ↔ a ≤ x ∧ x < a+fuel ∧ x^3 ≤ n := by
  induction fuel generalizing a with
  | zero => simp [coordinateRange]; omega
  | succ fuel ih =>
    by_cases h : a^3 ≤ n
    · simp only [coordinateRange, if_pos h, List.mem_cons, ih]
      constructor
      · rintro (rfl | ⟨_,_,_⟩) <;> omega
      · rintro ⟨_,_,_⟩
        by_cases x = a <;> omega
    · simp only [coordinateRange, if_neg h, List.not_mem_nil, false_iff, not_and]
      intro hax _
      exact fun hxn => h (Nat.le_trans (Nat.pow_le_pow_left hax 3) hxn)

theorem mem_pairs (n a b : Nat) : (a,b) ∈ pairs n ↔ a^3+b^3 = n := by
  have hc (x : Nat) : x ∈ coordinates n ↔ x^3 ≤ n := by
    rw [coordinates, mem_coordinateRange]
    have hx := Nat.le_pow (a := x) (b := 3) (by decide)
    omega
  simp [pairs, hc]
  omega

theorem fiber_bounds (d m K : Nat)
    (h : ∀ q ∈ divisors m, primitiveCount d q ≤ K) :
    denominatorCount d m ≤ fiberSum d m ∧ fiberSum d m ≤ denominatorCount d m * K := by
  have hs := count_fibers ((divisors m).map (primitiveCount d)) K (by
    intro x hx
    obtain ⟨q,hq,rfl⟩ := List.mem_map.mp hx
    exact h q hq)
  simpa [fiberSum, denominatorCount, occupied, List.filter_map, Function.comp_def] using hs

/-- Multiplying a primitive pair by g reverses the reduction in `remove_gcd`. -/
theorem scale_primitive (a b g : Nat) (h : a.gcd b = 1) :
    (g*a).gcd (g*b) = g ∧ (g*a)^3+(g*b)^3 = g^3*(a^3+b^3) := by
  simp [Nat.gcd_mul_left, h, Nat.mul_pow, Nat.mul_add]

/-- Cube-freeness puts every common scale g of a representation inside m. -/
theorem cube_divisor_of_core {g d m : Nat} (hg : 0 < g) (hd : CubeFree d)
    (h : g^3 ∣ d*m^3) : g ∣ m := by
  let k := g.gcd m
  have hk : 0 < k := Nat.gcd_pos_of_pos_left m hg
  have hkg : k * (g/k) = g := Nat.mul_div_cancel' (Nat.gcd_dvd_left g m)
  have h' : g^3 ∣ d*k^3 := by
    have h' := Nat.dvd_mul_gcd_iff_dvd_mul.mpr h
    simpa [k, Nat.pow_gcd_pow] using h'
  have h'' : k^3*(g/k)^3 ∣ k^3*d := by
    rwa [← Nat.mul_pow, hkg, Nat.mul_comm (k^3) d]
  have cut := Nat.dvd_of_mul_dvd_mul_left (Nat.pow_pos hk) h''
  have hpos : 0 < g/k := Nat.div_gcd_pos_of_pos_left m hg
  have hlt : ¬ 2 ≤ g/k := fun hge => hd.2 _ hge cut
  have hsmall : g/k = 1 := by omega
  have hkeq : k = g := by simpa [hsmall] using hkg
  have hkm : k ∣ m := Nat.gcd_dvd_right g m
  rwa [← hkeq]

/-- Both directions of the divisor decomposition for individual positive pairs. -/
theorem representation_iff_layer {a b d m : Nat} (ha : 0 < a) (hd : CubeFree d) :
    a^3+b^3 = d*m^3 ↔ ∃ g q u v : Nat,
    m = g*q ∧ a = g*u ∧ b = g*v ∧ u.gcd v = 1 ∧ u^3+v^3 = d*q^3 := by
  constructor
  · intro h
    let g := a.gcd b
    have hg : 0 < g := Nat.gcd_pos_of_pos_left b ha
    have ⟨hcop,hscale⟩ := remove_gcd a b ha
    have hdiv : g^3 ∣ d*m^3 := ⟨_, h.symm.trans hscale⟩
    have hgm : g ∣ m := cube_divisor_of_core hg hd hdiv
    have hmq : g*(m/g) = m := Nat.mul_div_cancel' hgm
    refine ⟨g,m/g,a/g,b/g,hmq.symm,(Nat.mul_div_cancel' (Nat.gcd_dvd_left a b)).symm,
      (Nat.mul_div_cancel' (Nat.gcd_dvd_right a b)).symm,hcop,?_⟩
    apply Nat.eq_of_mul_eq_mul_left (Nat.pow_pos hg (n := 3))
    calc
      g^3*((a/g)^3+(b/g)^3) = d*m^3 := hscale.symm.trans h
      _ = d*(g*(m/g))^3 := congrArg (fun z => d*z^3) hmq.symm
      _ = g^3*(d*(m/g)^3) := by rw [Nat.mul_pow]; ac_rfl
  · rintro ⟨g,q,u,v,rfl,rfl,rfl,_,huv⟩
    rw [Nat.mul_pow, Nat.mul_pow, Nat.mul_pow, ← Nat.mul_add, huv]
    ac_rfl

/-- A list of disjoint fibers is duplicate-free if its label recovers the index. -/
private theorem nodup_flat_fibers {xs : List α} (hs : xs.Nodup) (f : α → List β)
    (label : β → α) (hf : ∀ i ∈ xs, (f i).Nodup)
    (hl : ∀ i ∈ xs, ∀ b ∈ f i, label b = i) : (xs.flatMap f).Nodup :=
  List.pairwise_flatMap.mpr ⟨hf, hs.imp_of_mem fun hi hj hij x hx y hy hxy =>
    hij ((hl _ hi x hx).symm.trans (hxy ▸ hl _ hj y hy))⟩

private theorem pairs_nodup (n : Nat) : (pairs n).Nodup := by
  have hc (fuel a : Nat) : (coordinateRange n fuel a).Nodup := by
    induction fuel generalizing a with
    | zero => simp [coordinateRange]
    | succ fuel ih =>
      by_cases h : a^3 ≤ n
      · simp only [coordinateRange, if_pos h, List.nodup_cons]
        exact ⟨fun hm => by have := (mem_coordinateRange ..).mp hm; omega, ih _⟩
      · simp [coordinateRange,h]
  apply nodup_flat_fibers (hc (n+1) 0) _ Prod.fst
  · intro a _
    exact ((hc (n+1) 0).filter _).map _ (fun x y h he => h (congrArg Prod.snd he))
  · intro a _ p hp
    obtain ⟨b,_,rfl⟩ := List.mem_map.mp hp
    rfl

private def positivePairs (n : Nat) := (pairs n).filter (fun p => 0 < p.1 && p.1 ≤ p.2)
private def primitivePairs (d q : Nat) := (pairs (d*q^3)).filter (primitiveAt (d*q^3))
private def scalePair (g : Nat) (p : Pair) : Pair := (g*p.1,g*p.2)

private theorem mem_primitive (d q u v : Nat) :
    (u,v) ∈ primitivePairs d q ↔
      0 < u ∧ u ≤ v ∧ u.gcd v = 1 ∧ u^3+v^3 = d*q^3 := by
  simp only [primitivePairs, List.mem_filter, mem_pairs, primitiveAt, cubeSum,
    Bool.and_eq_true, decide_eq_true_eq, beq_iff_eq]
  simp [and_assoc, and_left_comm, and_comm]

private theorem mem_positive (n a b : Nat) :
    (a,b) ∈ positivePairs n ↔ 0 < a ∧ a ≤ b ∧ a^3+b^3 = n := by
  simp only [positivePairs,List.mem_filter,mem_pairs,Bool.and_eq_true,decide_eq_true_eq]
  simp [and_assoc, and_left_comm, and_comm]

private theorem divisor_spec {q m : Nat} (hm : 0 < m) :
    q ∈ divisors m ↔ 0 < q ∧ q ∣ m := by
  simp only [divisors,List.mem_filter,List.mem_range,Bool.and_eq_true,decide_eq_true_eq,
    beq_iff_eq,← Nat.dvd_iff_mod_eq_zero]
  exact ⟨And.right, fun h => ⟨Nat.lt_succ_of_le (Nat.le_of_dvd hm h.2), h⟩⟩

private theorem count_nodup {α : Type} [DecidableEq α] {xs : List α} (h : xs.Nodup) (x : α) :
    xs.count x = if x ∈ xs then 1 else 0 := by
  induction xs with
  | nil => simp
  | cons y ys ih =>
    have ⟨hn, hd⟩ := List.nodup_cons.mp h
    by_cases he : y = x
    · subst y
      simp [List.count_eq_zero_of_not_mem hn]
    · simp [List.count_cons_of_ne he, ih hd, Ne.symm he]

/-- Exact counting identity for the unordered positive count, proved by a
bijection. In the q-th list the gcd recovers m/q, hence also q. -/
theorem positive_eq_fiberSum {d m : Nat} (hd : CubeFree d) (hm : 0 < m) :
    positiveCount (d*m^3) = fiberSum d m := by
  let part (q : Nat) := (primitivePairs d q).map (scalePair (m/q))
  let expanded := (divisors m).flatMap part
  have gpos {q : Nat} (hq : q ∈ divisors m) : 0 < m/q := by
    have ⟨hp,hdiv⟩ := (divisor_spec hm).mp hq
    exact Nat.div_pos (Nat.le_of_dvd hm hdiv) hp
  have hrecover {q : Nat} (hq : q ∈ divisors m) (p : Pair) (hp : p ∈ part q) :
      m / (p.1.gcd p.2) = q := by
    obtain ⟨⟨u,v⟩,huv,rfl⟩ := List.mem_map.mp hp
    have hc := ((mem_primitive d q u v).mp huv).2.2.1
    have hgcd := (scale_primitive u v (m/q) hc).1
    change m / ((m/q*u).gcd (m/q*v)) = q
    rw [hgcd]
    exact Nat.div_eq_of_eq_mul_right (gpos hq)
      (Nat.div_mul_cancel ((divisor_spec hm).mp hq).2).symm
  have hn : expanded.Nodup := by
    apply nodup_flat_fibers (List.nodup_range.filter _) part (fun p => m/(p.1.gcd p.2))
    · intro q hq
      apply ((pairs_nodup (d*q^3)).filter _).map
      intro a b hab he
      apply hab
      exact Prod.ext (Nat.eq_of_mul_eq_mul_left (gpos hq) (congrArg Prod.fst he))
        (Nat.eq_of_mul_eq_mul_left (gpos hq) (congrArg Prod.snd he))
    · exact fun _ hq p hp => hrecover hq p hp
  have same (p : Pair) : p ∈ positivePairs (d*m^3) ↔ p ∈ expanded := by
    obtain ⟨a,b⟩ := p
    rw [mem_positive]
    change _ ↔ (_,_) ∈ (divisors m).flatMap part
    rw [List.mem_flatMap]
    constructor
    · rintro ⟨ha,hab,hs⟩
      obtain ⟨g,q,u,v,hmq,hau,hbv,hc,he⟩ := (representation_iff_layer ha hd).mp hs
      have hg : 0 < g := by cases g <;> simp_all
      have hq : 0 < q := by cases q <;> simp_all
      have hdiv : q ∣ m := ⟨g, hmq.trans (Nat.mul_comm ..)⟩
      have hmg := Nat.div_eq_of_eq_mul_left hq hmq
      refine ⟨q,(divisor_spec hm).mpr ⟨hq,hdiv⟩,List.mem_map.mpr ⟨(u,v),?_,?_⟩⟩
      · apply (mem_primitive ..).mpr
        have hu : 0 < u := by cases u <;> simp_all
        exact ⟨hu,Nat.le_of_mul_le_mul_left (hau ▸ hbv ▸ hab) hg,hc,he⟩
      · simp [scalePair,hmg,hau,hbv]
    · rintro ⟨q,hq,hp⟩
      obtain ⟨⟨u,v⟩,huv,he⟩ := List.mem_map.mp hp
      have ⟨hu,huvle,hc,hcube⟩ := (mem_primitive ..).mp huv
      have hau : m/q*u = a := congrArg Prod.fst he
      have hbv : m/q*v = b := congrArg Prod.snd he
      rw [← hau, ← hbv]
      refine ⟨Nat.mul_pos (gpos hq) hu,Nat.mul_le_mul_left _ huvle,?_⟩
      apply (representation_iff_layer (Nat.mul_pos (gpos hq) hu) hd).mpr
      exact ⟨m/q,q,u,v,(Nat.div_mul_cancel ((divisor_spec hm).mp hq).2).symm,rfl,rfl,hc,hcube⟩
  have hperm : (positivePairs (d*m^3)).Perm expanded := by
    apply List.perm_iff_count.mpr
    intro p
    have hpos : (positivePairs (d*m^3)).Nodup := (pairs_nodup _).filter _
    simp only [count_nodup hpos p, count_nodup hn p, same p]
    by_cases hp : p ∈ expanded <;> simp [hp]
  simpa [positiveCount,positivePairs,expanded,part,primitivePairs,fiberSum,primitiveCount]
    using hperm.length_eq

private theorem length_le_cover {α : Type} [DecidableEq α] {xs ys : List α}
    (hx : xs.Nodup) (cover : ∀ a ∈ xs, a ∈ ys) : xs.length ≤ ys.length := by
  induction xs generalizing ys with
  | nil => simp
  | cons a xs ih =>
    have ⟨ha,ht⟩ := List.nodup_cons.mp hx
    have hay := cover a (by simp)
    have perm := List.perm_cons_erase hay
    have h := ih ht (ys := ys.erase a) (by
      intro x hxs
      have hy := perm.mem_iff.mp (cover x (by simp [hxs]))
      rcases List.mem_cons.mp hy with rfl | h
      · exact False.elim (ha hxs)
      · exact h)
    have hl := perm.length_eq
    simp only [List.length_cons] at *
    omega

/-- Orienting pairs costs a factor of two. The coordinate axes add at most two. -/
theorem ordered_le_positive (n : Nat) : orderedCount n ≤ 2*positiveCount n + 2 := by
  have uniqueAxis : ∃ t : Nat, ∀ x : Nat, x^3 = n → x = t := by
    by_cases h : ∃ t : Nat, t^3 = n
    · obtain ⟨t,ht⟩ := h
      exact ⟨t,fun _ hx => (Nat.pow_left_inj (by decide : 3 ≠ 0)).mp (hx.trans ht.symm)⟩
    · exact ⟨0,fun x hx => False.elim (h ⟨x,hx⟩)⟩
  obtain ⟨t,ht⟩ := uniqueAxis
  let ps := positivePairs n
  let cover := ps ++ ps.map Prod.swap ++ [(0,t),(t,0)]
  have h : (pairs n).length ≤ cover.length := by
    apply length_le_cover (pairs_nodup _)
    rintro ⟨a,b⟩ hp
    have eqn := (mem_pairs ..).mp hp
    simp only [cover,List.mem_append,List.mem_map,List.mem_cons,List.not_mem_nil,or_false]
    by_cases ha : a = 0
    · subst a
      have hb := ht b (by simpa using eqn)
      exact Or.inr (Or.inl (by simp [hb]))
    by_cases hb : b = 0
    · subst b
      have ha' := ht a (by simpa using eqn)
      exact Or.inr (Or.inr (by simp [ha']))
    by_cases hab : a ≤ b
    · exact Or.inl (Or.inl ((mem_positive ..).mpr ⟨by omega,hab,eqn⟩))
    · exact Or.inl (Or.inr ⟨(b,a),(mem_positive ..).mpr
        ⟨by omega,by omega,by simpa [Nat.add_comm] using eqn⟩,rfl⟩)
  change (pairs n).length ≤ 2*ps.length+2
  simp [cover] at h
  omega

theorem exists_cubeFree_core (n : Nat) (hn : 0 < n) :
    ∃ d m : Nat, CubeFree d ∧ 0 < m ∧ n = d*m^3 := by
  induction n using Nat.strongRecOn with
  | ind n ih =>
    by_cases hc : CubeFree n
    · exact ⟨n,1,hc,by decide,by simp⟩
    have hw : ∃ t : Nat, 2 ≤ t ∧ t^3 ∣ n := Classical.byContradiction fun h =>
      hc ⟨hn, fun t ht hdiv => h ⟨t,ht,hdiv⟩⟩
    obtain ⟨t,ht,j,hj⟩ := hw
    have hjpos : 0 < j := by cases j <;> simp_all
    have ht3 := Nat.le_pow (a := t) (b := 3) (by decide)
    have hjlt : j < n := by
      have := Nat.mul_lt_mul_of_pos_right (show 1 < t^3 by omega) hjpos
      simpa [hj] using this
    obtain ⟨d,m,hd,hm,he⟩ := ih j hjlt hjpos
    exact ⟨d,t*m,hd,Nat.mul_pos (by omega) hm,by rw [hj,he,Nat.mul_pow]; ac_rfl⟩

/-- Rational reconstruction on the prescribed core M. Congruent cross-products
below M are equal as integers. Taking gcds recovers each reduced coordinate. -/
theorem reconstruct_at_core {a b c e M : Nat}
    (hab : a.gcd b = 1) (hce : c.gcd e = 1)
    (h₁ : a*e < M) (h₂ : c*b < M) (hr : (a*e)%M = (c*b)%M) :
    (a,b) = (c,e) := by
  rw [Nat.mod_eq_of_lt h₁, Nat.mod_eq_of_lt h₂] at hr
  have hac : a = c := calc
    a = (a*c).gcd (a*e) := by simp [Nat.gcd_mul_left, hce]
    _ = (c*a).gcd (c*b) := by rw [hr, Nat.mul_comm a c]
    _ = c := by simp [Nat.gcd_mul_left, hab]
  have heb : e = b := calc
    e = (a*e).gcd (b*e) := by simp [Nat.gcd_mul_right, hab]
    _ = (c*b).gcd (e*b) := by rw [hr, Nat.mul_comm b e]
    _ = b := by simp [Nat.gcd_mul_right, hce]
  exact Prod.ext hac heb.symm

/-! ## Rational points used to state the two elliptic findings

The short Weierstrass equation is y²=x³−432d². The identity is the point at
infinity. Rational inputs to the research statements are required to have
canonical reduced coordinates. The chord and tangent formulas suffice here to
state integer multiples and independence. No abstract group-law proof is assumed
or declared. -/

abbrev Q := Std.Internal.Rat

inductive Point where
  | infinity
  | affine (x y : Q)
  deriving DecidableEq

def ratNat (n : Nat) : Q := Std.Internal.mkRat (Int.ofNat n) 1

def onCurve (d : Nat) : Point → Prop
  | .infinity => True
  | .affine x y =>
    x = Std.Internal.mkRat x.num x.den ∧ y = Std.Internal.mkRat y.num y.den ∧
    y*y = x*x*x - 432 * ratNat d * ratNat d

def addPoint : Point → Point → Point
  | .infinity, p | p, .infinity => p
  | .affine x y, .affine u v =>
    if x = u ∧ y = -v then .infinity else
    let slope := if x = u then 3*x*x/(2*y) else (v-y)/(u-x)
    let w := slope*slope-x-u
    .affine w (slope*(x-w)-y)

def multiple (p : Point) : Nat → Point
  | 0 => .infinity
  | n+1 => addPoint (multiple p n) p

def numerator : Point → Nat
  | .infinity => 0
  | .affine x _ => x.num.natAbs

def Prime (p : Nat) : Prop := 2 ≤ p ∧ ∀ t : Nat, t ∣ p → t = 1 ∨ t = p

def newAt (p : Point) (n prime : Nat) : Prop :=
  Prime prime ∧ prime ∣ numerator (multiple p n) ∧
  ∀ j : Nat, 0 < j → j < n → ¬ prime ∣ numerator (multiple p j)

/-- The known exceptional point on the core 7 maps to (84,756). -/
theorem numerator_exception :
    let p := Point.affine 84 756
    onCurve 7 p ∧ numerator (multiple p 1) = 84 ∧
    numerator (multiple p 2) = 28 ∧ ∀ r, ¬ newAt p 2 r := by
  dsimp only
  refine ⟨by unfold onCurve; decide, by decide, by decide, ?_⟩
  intro r hr
  have h : r ∣ 28 := hr.2.1
  exact hr.2.2 1 (by decide) (by decide) (Nat.dvd_trans h (show 28 ∣ 84 by decide))

def independentFour (d : Nat) : Prop :=
  ∃ pts : Fin 4 → Point, (∀ i, onCurve d (pts i)) ∧
    ∀ u v : Fin 4 → Nat,
      (List.finRange 4).foldl (fun acc i => addPoint acc (multiple (pts i) (u i))) .infinity =
      (List.finRange 4).foldl (fun acc i => addPoint acc (multiple (pts i) (v i))) .infinity →
      u = v

/-! ## Statements of the open target and manuscript results

Powers of `1 + Nat.log2 (2*X)` express fixed logarithmic powers up to absolute
multiplicative constants. The numerical limsup coefficients use natural-log
units instead. We use H_n = 1 + 1/2 + … + 1/n, with H_0=0, and H_floor(H_n)
for iterated log. The bounded additive errors disappear on the limsup scale.
This equivalence of asymptotic formulations is explained here, not formalized.
-/
def harmonic : Nat → Q
  | 0 => 0
  | n+1 => harmonic n + 1 / ratNat (n+1)

/-- Uniform limsup upper bound, formulated for each positive rational epsilon. -/
def logCoefficient (arg count : Nat → Nat → Nat) (domain : Nat → Nat → Prop) (c : Q) : Prop :=
  ∀ k : Nat, ∃ N₀ : Nat, ∀ d m : Nat, domain d m → N₀ ≤ arg d m →
    harmonic (count d m) * harmonic (harmonic (arg d m)).floor.toNat ≤
      (c + 1 / ratNat (k+1)) * harmonic (arg d m)

abbrev logSize (n : Nat) := Nat.log2 (2*n) + 1

/-- At least as many distinct integers satisfying f as appear in the witness list. -/
def witnessesUpTo (f : Nat → Prop) (X : Nat) (ns : List Nat) : Prop :=
  ns.Nodup ∧ ∀ n ∈ ns, 0 < n ∧ n ≤ X ∧ f n

namespace Statements

def Erdos829 : Prop :=
  ∃ K C : Nat, ∀ X n : Nat, 0 < n → n ≤ X → orderedCount n ≤ K * logSize X ^ C

def EstimateA : Prop :=
  ∃ K C : Nat, ∀ X d q : Nat, CubeFree d → 0 < q → d*q^3 ≤ X →
    primitiveCount d q ≤ K * logSize X ^ C

def EstimateB : Prop :=
  ∃ K C : Nat, ∀ X d m : Nat, CubeFree d → 0 < m → d*m^3 ≤ X →
    denominatorCount d m ≤ K * logSize X ^ C

def allCountCoefficient : Prop :=
  logCoefficient (fun n _ => n) (fun n _ => orderedCount n)
    (fun n m => 0 < n ∧ m = 1) (312418 / 1000000)

def occupiedCountCoefficient : Prop :=
  logCoefficient (fun d m => d*m^3) denominatorCount
    (fun d m => CubeFree d ∧ 0 < m) (165 / 1000)

def fourPositiveFamily : Prop :=
  ∃ K X₀ : Nat, ∀ X ≥ X₀, ∃ ns, witnessesUpTo fourAt X ns ∧ logSize X ^ 3 ≤ K * ns.length

def squareFreeRankFourFamily : Prop :=
  ∃ K Y₀ : Nat, ∀ Y ≥ Y₀, ∃ ds, witnessesUpTo (fun d => SquareFree d ∧ independentFour d) Y ds ∧
    Y ≤ K * ds.length ^ 15

def sharpNumeratorBound : Prop :=
  ∀ (d : Nat) (p : Point), CubeFree d → onCurve d p →
    (∀ j : Nat, 0 < j → multiple p j ≠ .infinity) →
    ∀ n : Nat, 3 ≤ n → ∃ r : Nat, newAt p n r ∧ r % 3 = 1 ∧ ¬ r ∣ 6*d

/-- Classification of the exceptional second numerator on positive cube-free
cores, up to sign on the Mordell model (swapping Fermat coordinates). -/
def secondNumeratorClassification : Prop :=
  ∀ (d : Nat) (p : Point), CubeFree d → onCurve d p →
    (∀ j : Nat, 0 < j → multiple p j ≠ .infinity) →
    ((∀ r : Nat, ¬ newAt p 2 r) ↔
      d = 7 ∧ (p = .affine 84 756 ∨ p = .affine 84 (-756)))

/-- Positive distinct-denominator refinement of the rank-eleven lower bound. -/
def manyDenominators : Prop :=
  ∃ d K : Nat, CubeFree d ∧ ∀ Z : Nat, ∃ m : Nat, 0 < m ∧ Z ≤ m ∧
    logSize (d*m^3) ^ 11 ≤ K * denominatorCount d m ^ 13

/-- Pointwise square exclusion on the specified common-prime-power family. -/
def commonPrimePowerExclusion : Prop :=
  ∀ (k A T ℓ v : Nat) (slopes : List Nat), 0 < k → Prime ℓ → 0 < v → T = ℓ^v →
    slopes.Nodup → slopes.length = 3*k → (∀ a ∈ slopes, 1 ≤ a ∧ a ≤ A) →
    let ps := slopes.map (fun a => 1+12*a*T)
    let N := ps.foldl (· * ·) 1
    (∀ p ∈ ps, Prime p) → (∃ P : Nat, ∀ p ∈ ps, P ≤ p ∧ p ≤ 2*P) →
    (4*k+8)*(256*(3*k)*A)^(2*k) < T →
    ¬ ∃ s z : Nat, s ∣ N ∧ N < s^3 ∧ s^3 ≤ 4*N ∧ 4*N = s*(s^2+3*z^2)

/-- Total over distinct completions Q of one prescribed core, rather than a
maximum for a particular Q. Lists encode finite sets without repetitions. -/
def balancedCompletions : Prop :=
  ∀ (Y k : Nat) (core completions : List Nat), 4 < Y → 0 < k →
    let admissible := fun p : Nat => Prime p ∧ p % 3 = 1 ∧ Y ≤ p ∧ p ≤ 2*Y
    core.Nodup → core.length = 3*k → (∀ p ∈ core, admissible p) →
    completions.Nodup →
    (∀ Qval ∈ completions, ∃ qs : List Nat, qs.Nodup ∧ qs.length = k ∧
      (∀ p ∈ qs, admissible p ∧ p ∉ core) ∧ Qval = qs.foldl (· * ·) 1) →
    let M := core.foldl (· * ·) 1
    2 * (completions.map (fun q => primitiveCount (M*q) 1)).sum ≤ 27^k-1

end Statements

/-- The A+B counting implication for the denominator sum, with exponent A+B. -/
theorem fiberSum_polylog (hA : Statements.EstimateA) (hB : Statements.EstimateB) :
    ∃ K C : Nat, ∀ X d m : Nat, CubeFree d → 0 < m → d*m^3 ≤ X →
      fiberSum d m ≤ K * logSize X ^ C := by
  obtain ⟨Ka,A,ha⟩ := hA
  obtain ⟨Kb,B,hb⟩ := hB
  refine ⟨Kb*Ka,B+A,?_⟩
  intro X d m hd hm hX
  have bound (q : Nat) (hq : q ∈ divisors m) : primitiveCount d q ≤ Ka * logSize X ^ A := by
    have h := List.mem_filter.mp hq
    have hqle := List.mem_range.mp h.1
    have hqpos : 0 < q := by
      have htest := h.2
      simp at htest
      exact htest.1
    apply ha X d q hd hqpos
    exact Nat.le_trans (Nat.mul_le_mul_left d (Nat.pow_le_pow_left (by omega) 3)) hX
  have h := (fiber_bounds d m _ bound).2
  apply Nat.le_trans h
  rw [Nat.pow_add]
  simpa only [Nat.mul_comm, Nat.mul_left_comm, Nat.mul_assoc] using
    Nat.mul_le_mul_right (Ka * logSize X ^ A) (hb X d m hd hm hX)

/-- The original open question is equivalent to the conjunction of A and B.
This proves the reduction, without asserting any of the three open bounds. -/
theorem erdos829_iff_A_and_B :
    Statements.Erdos829 ↔ Statements.EstimateA ∧ Statements.EstimateB := by
  constructor
  · rintro ⟨K,C,h⟩
    constructor
    · refine ⟨K,C,?_⟩
      intro X d q hd hq hX
      exact Nat.le_trans (List.filter_sublist.length_le)
        (h X (d*q^3) (Nat.mul_pos hd.1 (Nat.pow_pos hq)) hX)
    · refine ⟨K,C,?_⟩
      intro X d m hd hm hX
      have member_le_sum (xs : List Nat) (x : Nat) (hx : x ∈ xs) : x ≤ xs.sum := by
        induction xs with
        | nil => simp at hx
        | cons y ys ih =>
          rcases List.mem_cons.mp hx with rfl | hmem
          · simp
          · have := ih hmem; simp only [List.sum_cons]; omega
      have hocc := (fiber_bounds d m (fiberSum d m) (by
        intro q hq
        exact member_le_sum _ _ (List.mem_map.mpr ⟨q,hq,rfl⟩))).1
      rw [← positive_eq_fiberSum hd hm] at hocc
      have hpos : positiveCount (d*m^3) ≤ orderedCount (d*m^3) := List.filter_sublist.length_le
      exact Nat.le_trans hocc (Nat.le_trans hpos
        (h X _ (Nat.mul_pos hd.1 (Nat.pow_pos hm)) hX))
  · rintro ⟨ha,hb⟩
    obtain ⟨K,C,h⟩ := fiberSum_polylog ha hb
    refine ⟨2*K+2,C,?_⟩
    intro X n hn hX
    obtain ⟨d,m,hd,hm,rfl⟩ := exists_cubeFree_core n hn
    have hpos := h X d m hd hm hX
    rw [← positive_eq_fiberSum hd hm] at hpos
    have ho := ordered_le_positive (d*m^3)
    have hL : 0 < logSize X ^ C := Nat.pow_pos (Nat.zero_lt_succ _)
    rw [Nat.add_mul, Nat.mul_assoc]
    omega

/-!
Further items from the novelty audit (mathematical summaries only):

* A single-log upper bound holds for every multiplier on a set of at least
  99.999% relative density among positive cube-free cores. The signed 11/13
  lower-bound exponent was already in Stewart. The fixed-twist refinement
  counts positive, distinct reduced denominators.
* The manuscript's growing-moment ranges are k ≤ b log log X for each fixed
  b < 2.13389 (unordered full count) and b < 4 (occupied denominators).
* Simultaneous graph, cubic, ninth-division ideal, and eighteenth-power tests
  together with the two signed spherical inequalities can leave exponentially
  many candidates on inputs with zero primitive pairs. Some occupied split
  families nevertheless admit a constant bound by coupling the tests.
* For the 18-prime, 2,887-digit input in the square-exclusion note, the external
  verifier reports 7,289 divisors in the real window, 131 local survivors at
  primes dividing 6N and zero global squares. These are external computations.

Sources: the project reports “Four primitive sums of two positive cubes”,
“Four independent points on cubic twists”, “Coupling constraints for Estimate A”,
“Occupied denominators in Estimate B”, and “Erdős 829 novelty audit”.
-/

end Erdos829
