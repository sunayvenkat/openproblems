import Erdos143Extension.Basic
import FormalConjectures.ErdosProblems.«143»
import TaskSupport

namespace Erdos143Extension

/- This bridge is conditional until FullExtensionTheorem has a closed proof. -/
theorem refutes_catalog_of_full_extension (h : FullExtensionTheorem) :
    ¬ (fcTypeOfName% "Erdos143.erdos_143.parts.ii") := by
  intro hconjecture
  obtain ⟨G, hDense, _, hG⟩ := h (fun _ => 1) (by intro n; norm_num)
  obtain ⟨θ, hθ⟩ := hDense.nonempty
  obtain ⟨_, A, hA⟩ := hG θ hθ
  have hseparated : Erdos143.WellSeparatedSet A := by
    refine ⟨?_, hA.infinite, hA.countable, ?_⟩
    · intro x hx
      have hgt := hA.above_two hx
      change 1 < x
      change 2 < x at hgt
      linarith
    · intro x hx y hy hxy k hk
      exact (hA.separated x hx y hy hxy k hk).le
  have hnot : ¬ Summable (fun x : A => 1 / ((x : ℝ) * Real.log (x : ℝ))) := by
    simpa only [weight] using hA.heavy.not_summable hA.above_two
  exact hnot (hconjecture A hseparated)

end Erdos143Extension
