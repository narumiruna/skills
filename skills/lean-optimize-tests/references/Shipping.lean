namespace Shipping

-- Deterministic, isolated calls return (fee, free-shipping badge) or fail.
-- Shipping is free for totals of 10 or more. Do not assume a quote obeys this rule.
abbrev Quote := Nat → Option (Nat × Bool)

def below (q : Quote) := q 9 = some (5, false)
def responds (q : Quote) := (q 10).isSome = true
def fee (q : Quote) := (q 10).map Prod.fst = some 0
def badge (q : Quote) := (q 10).map Prod.snd = some true
def combined (q : Quote) := q 10 = some (0, true)
def above (q : Quote) := q 11 = some (0, true)

theorem subsumption (q : Quote) : fee q → responds q := by
  unfold fee responds
  cases q 10 <;> simp

theorem merge (q : Quote) : combined q ↔ fee q ∧ badge q := by
  unfold combined fee badge
  cases q 10 <;> simp [Prod.ext_iff]

theorem reduction (q : Quote) :
    (below q ∧ combined q ∧ above q) ↔
    (below q ∧ responds q ∧ fee q ∧ badge q ∧ above q) := by
  rw [merge]
  constructor
  · rintro ⟨lo, ⟨f, b⟩, hi⟩
    exact ⟨lo, subsumption q f, f, b, hi⟩
  · rintro ⟨lo, _, f, b, hi⟩
    exact ⟨lo, ⟨f, b⟩, hi⟩

-- Use concrete implementations only as witnesses, not as the domain of the proofs.
def freeFrom (threshold : Nat) : Quote := fun n =>
  if n ≥ threshold then some (0, true) else some (5, false)

theorem canPass : below (freeFrom 10) ∧ combined (freeFrom 10) ∧ above (freeFrom 10) := by
  unfold below combined above
  decide

-- Changing ≥ 10 to > 10 escapes both neighboring inputs.
theorem boundaryMatters :
    below (freeFrom 11) ∧ above (freeFrom 11) ∧ ¬ combined (freeFrom 11) := by
  unfold below above combined
  decide

-- Only the full run selects fee and badge. The PR filter selects these three checks.
def quick (q : Quote) := below q ∧ responds q ∧ above q

def missingAtTen : Quote := fun n =>
  if n = 10 then none else freeFrom 10 n

-- The full-suite reduction holds, but dropping responds lets a broken PR run pass.
theorem quickRegression :
    (below missingAtTen ∧ above missingAtTen) ∧ ¬ quick missingAtTen := by
  unfold quick below above responds
  decide

-- Keep responds in both runs and merge only the checks selected together.
theorem preserveBothProfiles (q : Quote) (full : Bool) :
    (quick q ∧ (full = true → combined q)) ↔
    (quick q ∧ (full = true → fee q ∧ badge q)) := by
  rw [merge]

-- The fee runs first. A missing badge result means the second check did not run.
def report (q : Quote) (failFast : Bool) : Bool × Option Bool :=
  let result := q 10
  let feeOK := result.map Prod.fst == some 0
  (feeOK, if failFast && !feeOK then none else some (result.map Prod.snd == some true))

theorem sameVerdict (q : Quote) (failFast : Bool) :
    report q failFast = (true, some true) ↔ combined q := by
  unfold report combined
  cases q 10 with
  | none => simp
  | some pair =>
    rcases pair with ⟨amount, shown⟩
    cases amount <;> simp

theorem hiddenFailure :
    report (freeFrom 11) false = (false, some false) ∧
    report (freeFrom 11) true = (false, none) := by
  decide

-- Separate CI decision: below, fee alone, combined, and above are runnable options.
-- Costs and weights are illustrative. The two checks of the fee at 10 earn credit once.
def cost (lo f both hi : Bool) : Nat :=
  (if lo then 2 else 0) + (if f then 2 else 0) +
  (if both then 3 else 0) + (if hi then 3 else 0)

def value (lo f both hi : Bool) : Nat :=
  (if lo then 4 else 0) + (if f || both then 5 else 0) +
  (if both then 2 else 0) + (if hi then 3 else 0)

-- This proves optimality for the fixed costs above, not a wall-clock guarantee.
theorem bestForFive :
    cost true false true false ≤ 5 ∧ value true false true false = 11 ∧
    ∀ lo f both hi : Bool, cost lo f both hi ≤ 5 → value lo f both hi ≤ 11 := by
  decide

#print axioms subsumption
#print axioms merge
#print axioms reduction
#print axioms canPass
#print axioms boundaryMatters
#print axioms quickRegression
#print axioms preserveBothProfiles
#print axioms sameVerdict
#print axioms hiddenFailure
#print axioms bestForFive

end Shipping
