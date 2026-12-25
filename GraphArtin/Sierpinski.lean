import Mathlib

namespace RFT.GraphArtin

/--
Vertices of the level-m gasket are represented by integer barycentric
coordinates whose sum is 2^m.  This avoids floating-point coordinates and
retains the three distinguished outer corners.
-/
abbrev SGVertex := Nat × Nat × Nat

/-- An undirected edge is represented by its finite set of two endpoints. -/
abbrev SGEdge := Finset SGVertex

def sgEdge (a b : SGVertex) : SGEdge := {a, b}

/-- An elementary triangular face, with the inherited cyclic orientation. -/
abbrev SGFace := SGVertex × SGVertex × SGVertex

/-- Sum of the integer barycentric coordinates of a vertex. -/
def sgWeight (v : SGVertex) : Nat := v.1 + v.2.1 + v.2.2

/--
The three level-m copies inside level m+1.  The scale is encoded by the
integer shift 2^m in the corresponding barycentric coordinate.
-/
def sgCopy0 (m : Nat) (v : SGVertex) : SGVertex :=
  (2 ^ m + v.1, v.2.1, v.2.2)

def sgCopy1 (m : Nat) (v : SGVertex) : SGVertex :=
  (v.1, 2 ^ m + v.2.1, v.2.2)

def sgCopy2 (m : Nat) (v : SGVertex) : SGVertex :=
  (v.1, v.2.1, 2 ^ m + v.2.2)

/-- Each copy map is injective on vertex coordinates. -/
theorem sgCopy0_injective (m : Nat) : Function.Injective (sgCopy0 m) := by
  intro x y h
  rcases x with ⟨x0, x1, x2⟩
  rcases y with ⟨y0, y1, y2⟩
  simp [sgCopy0] at h
  rcases h with ⟨h0, h1, h2⟩
  have h0' : x0 = y0 := by omega
  simp [h0', h1, h2]

theorem sgCopy1_injective (m : Nat) : Function.Injective (sgCopy1 m) := by
  intro x y h
  rcases x with ⟨x0, x1, x2⟩
  rcases y with ⟨y0, y1, y2⟩
  simp [sgCopy1] at h
  rcases h with ⟨h0, h1, h2⟩
  have h1' : x1 = y1 := by omega
  simp [h0, h1', h2]

theorem sgCopy2_injective (m : Nat) : Function.Injective (sgCopy2 m) := by
  intro x y h
  rcases x with ⟨x0, x1, x2⟩
  rcases y with ⟨y0, y1, y2⟩
  simp [sgCopy2] at h
  rcases h with ⟨h0, h1, h2⟩
  have h2' : x2 = y2 := by omega
  simp [h0, h1, h2']

/-- Each copy map sends level-m barycentric coordinates to level m+1. -/
theorem sgCopy0_weight (m : Nat) (v : SGVertex)
    (hv : sgWeight v = 2 ^ m) :
    sgWeight (sgCopy0 m v) = 2 ^ (m + 1) := by
  rcases v with ⟨a, b, c⟩
  simp [sgWeight, sgCopy0] at hv ⊢
  rw [pow_succ]
  omega

theorem sgCopy1_weight (m : Nat) (v : SGVertex)
    (hv : sgWeight v = 2 ^ m) :
    sgWeight (sgCopy1 m v) = 2 ^ (m + 1) := by
  rcases v with ⟨a, b, c⟩
  simp [sgWeight, sgCopy1] at hv ⊢
  rw [pow_succ]
  omega

theorem sgCopy2_weight (m : Nat) (v : SGVertex)
    (hv : sgWeight v = 2 ^ m) :
    sgWeight (sgCopy2 m v) = 2 ^ (m + 1) := by
  rcases v with ⟨a, b, c⟩
  simp [sgWeight, sgCopy2] at hv ⊢
  rw [pow_succ]
  omega

/--
The first and second child copies meet only at their shared midpoint.
The level hypotheses are stated explicitly so this lemma also applies
to arbitrary subsets of a level-m simplex.
-/
theorem sgCopy01_intersection (m : Nat) (x y : SGVertex)
    (hx : sgWeight x = 2 ^ m) (hy : sgWeight y = 2 ^ m)
    (h : sgCopy0 m x = sgCopy1 m y) :
    sgCopy0 m x = (2 ^ m, 2 ^ m, 0) := by
  rcases x with ⟨x0, x1, x2⟩
  rcases y with ⟨y0, y1, y2⟩
  simp [sgWeight, sgCopy0, sgCopy1] at hx hy h
  rcases h with ⟨h0, h1, h2⟩
  have hzero : x0 = 0 ∧ y1 = 0 ∧ x2 = 0 := by omega
  rcases hzero with ⟨hx0, hy1, hx2⟩
  have hx1 : x1 = 2 ^ m := by omega
  simp [sgCopy0, hx0, hx1, hx2]

/-- The first and third child copies meet only at their shared midpoint. -/
theorem sgCopy02_intersection (m : Nat) (x y : SGVertex)
    (hx : sgWeight x = 2 ^ m) (hy : sgWeight y = 2 ^ m)
    (h : sgCopy0 m x = sgCopy2 m y) :
    sgCopy0 m x = (2 ^ m, 0, 2 ^ m) := by
  rcases x with ⟨x0, x1, x2⟩
  rcases y with ⟨y0, y1, y2⟩
  simp [sgWeight, sgCopy0, sgCopy2] at hx hy h
  rcases h with ⟨h0, h1, h2⟩
  have hzero : x0 = 0 ∧ x1 = 0 ∧ y2 = 0 := by omega
  rcases hzero with ⟨hx0, hx1, hy2⟩
  have hx2 : x2 = 2 ^ m := by omega
  simp [sgCopy0, hx0, hx1, hx2]

/-- The second and third child copies meet only at their shared midpoint. -/
theorem sgCopy12_intersection (m : Nat) (x y : SGVertex)
    (hx : sgWeight x = 2 ^ m) (hy : sgWeight y = 2 ^ m)
    (h : sgCopy1 m x = sgCopy2 m y) :
    sgCopy1 m x = (0, 2 ^ m, 2 ^ m) := by
  rcases x with ⟨x0, x1, x2⟩
  rcases y with ⟨y0, y1, y2⟩
  simp [sgWeight, sgCopy1, sgCopy2] at hx hy h
  rcases h with ⟨h0, h1, h2⟩
  have hzero : x0 = 0 ∧ x1 = 0 ∧ y2 = 0 := by omega
  rcases hzero with ⟨hx0, hx1, hy2⟩
  have hx2 : x2 = 2 ^ m := by omega
  simp [sgCopy1, hx0, hx1, hx2]

/-- Map an edge by applying a child embedding to both endpoints. -/
def mapSGEdge (f : SGVertex → SGVertex) (e : SGEdge) : SGEdge :=
  e.image f

/-- Map a face by applying a child embedding to its three vertices. -/
def mapSGFace (f : SGVertex → SGVertex) (t : SGFace) : SGFace :=
  (f t.1, f t.2.1, f t.2.2)

/-- The unrefined graph: one triangle with its three vertices and edges. -/
def sgBaseVertices : Finset SGVertex :=
  {(1, 0, 0), (0, 1, 0), (0, 0, 1)}

def sgBaseEdges : Finset SGEdge :=
  {sgEdge (1, 0, 0) (0, 1, 0),
   sgEdge (0, 1, 0) (0, 0, 1),
   sgEdge (0, 0, 1) (1, 0, 0)}

/--
Finite vertex, edge, and face sets of the standard recursive gasket.
At each step the parent consists of three embedded copies, with their
shared vertices identified by coordinate equality.
-/
def sgVertices : Nat → Finset SGVertex
  | 0 => sgBaseVertices
  | m + 1 =>
      (sgVertices m).image (sgCopy0 m) ∪
        ((sgVertices m).image (sgCopy1 m) ∪
          (sgVertices m).image (sgCopy2 m))

def sgEdges : Nat → Finset SGEdge
  | 0 => sgBaseEdges
  | m + 1 =>
      (sgEdges m).image (mapSGEdge (sgCopy0 m)) ∪
        ((sgEdges m).image (mapSGEdge (sgCopy1 m)) ∪
          (sgEdges m).image (mapSGEdge (sgCopy2 m)))

/-!
The face list keeps the child-major traversal order of the pinned graph
construction: all faces in copy 0, then copy 1, then copy 2.  The cyclic
order inside each face is inherited from the child.
-/
def sgFacesOrdered : Nat → List SGFace
  | 0 => [((1, 0, 0), (0, 1, 0), (0, 0, 1))]
  | m + 1 =>
      ((sgFacesOrdered m).map (mapSGFace (sgCopy0 m))) ++
        ((sgFacesOrdered m).map (mapSGFace (sgCopy1 m))) ++
          ((sgFacesOrdered m).map (mapSGFace (sgCopy2 m)))

/-- The unordered finite set underlying the ordered face traversal. -/
def sgFaces (m : Nat) : Finset SGFace := (sgFacesOrdered m).toFinset

/-- Number of entries in the ordered face traversal at level m. -/
theorem sgFacesOrdered_length (m : Nat) :
    (sgFacesOrdered m).length = 3 ^ m := by
  induction m with
  | zero => simp [sgFacesOrdered]
  | succ m ih =>
      calc
        (sgFacesOrdered (m + 1)).length = 3 ^ m + 3 ^ m + 3 ^ m := by
          simp [sgFacesOrdered, ih]
          omega
        _ = 3 ^ (m + 1) := by
          rw [pow_succ]
          omega

/-- The source assigns the non-commuting axis by the global face index mod 3. -/
def sgFaceAxis (faceIndex : Nat) : Nat := faceIndex % 3

theorem sgFaceAxis_lt_three (faceIndex : Nat) : sgFaceAxis faceIndex < 3 := by
  exact Nat.mod_lt _ (by decide)

/-- Every positive-level child block has length divisible by three. -/
theorem sgThreePow_mod_three (m : Nat) (hm : 0 < m) :
    3 ^ m % 3 = 0 := by
  cases m with
  | zero => omega
  | succ m => simp [pow_succ]

/--
At every positive parent level, the face-index axis is inherited unchanged
inside each child block because each preceding block has length 3^m.
-/
theorem sgFaceAxis_childBlock (m child localIndex : Nat)
    (hm : 0 < m) :
    sgFaceAxis (child * 3 ^ m + localIndex) = sgFaceAxis localIndex := by
  unfold sgFaceAxis
  have hpow := sgThreePow_mod_three m hm
  rw [Nat.add_mod, Nat.mul_mod, hpow]
  simp

/-- The distinguished flux edge of an oriented face is its first side. -/
def sgFaceFluxEdge (face : SGFace) : SGEdge :=
  sgEdge face.1 face.2.1

/-- Every level-m graph vertex has barycentric coordinate sum 2^m. -/
theorem sgVertices_weight (m : Nat) (v : SGVertex)
    (hv : v ∈ sgVertices m) : sgWeight v = 2 ^ m := by
  induction m generalizing v with
  | zero =>
      rcases v with ⟨a, b, c⟩
      simp only [sgVertices, sgBaseVertices,
        Finset.mem_insert, Finset.mem_singleton] at hv
      rcases hv with h | h | h <;> simp_all [sgWeight]
  | succ m ih =>
      simp only [sgVertices, Finset.mem_union, Finset.mem_image] at hv
      rcases hv with h0 | h12
      · rcases h0 with ⟨w, hw, rfl⟩
        exact sgCopy0_weight m w (ih w hw)
      · rcases h12 with h1 | h2
        · rcases h1 with ⟨w, hw, rfl⟩
          exact sgCopy1_weight m w (ih w hw)
        · rcases h2 with ⟨w, hw, rfl⟩
          exact sgCopy2_weight m w (ih w hw)


/-- The three unoriented sides of one elementary triangular face. -/
def sgFaceEdges (face : SGFace) : Finset SGEdge :=
  {sgEdge face.1 face.2.1,
   sgEdge face.2.1 face.2.2,
   sgEdge face.2.2 face.1}

/-- Union of the edge sets of an ordered list of elementary faces. -/
def sgFaceEdgesList : List SGFace → Finset SGEdge
  | [] => ∅
  | face :: faces => sgFaceEdges face ∪ sgFaceEdgesList faces

/-- Mapping a face maps precisely its three unoriented sides. -/
theorem sgFaceEdges_map (f : SGVertex → SGVertex) (face : SGFace) :
    sgFaceEdges (mapSGFace f face) =
      (sgFaceEdges face).image (mapSGEdge f) := by
  rcases face with ⟨a, b, c⟩
  simp [sgFaceEdges, mapSGFace, mapSGEdge, sgEdge]

/-- Edge union distributes over concatenation of ordered face lists. -/
theorem sgFaceEdgesList_append (faces₁ faces₂ : List SGFace) :
    sgFaceEdgesList (faces₁ ++ faces₂) =
      sgFaceEdgesList faces₁ ∪ sgFaceEdgesList faces₂ := by
  induction faces₁ with
  | nil =>
      simp [sgFaceEdgesList]
  | cons face rest ih =>
      simp only [List.cons_append, sgFaceEdgesList]
      rw [ih]
      exact (Finset.union_assoc _ _ _).symm

/-- Mapping every face in a list maps the union of all its sides. -/
theorem sgFaceEdgesList_map (f : SGVertex → SGVertex)
    (faces : List SGFace) :
    sgFaceEdgesList (faces.map (mapSGFace f)) =
      (sgFaceEdgesList faces).image (mapSGEdge f) := by
  induction faces with
  | nil =>
      simp [sgFaceEdgesList]
  | cons face rest ih =>
      simp [sgFaceEdgesList, sgFaceEdges_map, ih, Finset.image_union]

/--
Every graph edge in the recursively defined finite graph is a side of
at least one face in the source-ordered leaf-face traversal, and every
such face side is a graph edge.  This is a coverage identity; pairwise
disjointness of the face-edge sets is a separate theorem gate.
-/
theorem sgEdges_eq_sgFaceEdgesList (m : Nat) :
    sgEdges m = sgFaceEdgesList (sgFacesOrdered m) := by
  induction m with
  | zero =>
      simp [sgEdges, sgBaseEdges, sgFacesOrdered, sgFaceEdgesList,
        sgFaceEdges, sgEdge]
  | succ m ih =>
      simp only [sgEdges, sgFacesOrdered, sgFaceEdgesList_append,
        sgFaceEdgesList_map, ih]
      exact (Finset.union_assoc _ _ _).symm

/-- Every individual face side, including its distinguished flux edge,
belongs to the graph edge family at that level. -/
theorem sgFaceEdges_subset_list (face : SGFace) (faces : List SGFace)
    (hface : face ∈ faces) :
    sgFaceEdges face ⊆ sgFaceEdgesList faces := by
  induction faces with
  | nil =>
      simp at hface
  | cons head tail ih =>
      simp only [List.mem_cons] at hface
      rcases hface with h | h
      · subst face
        exact Finset.subset_union_left
      · exact Finset.Subset.trans (ih h) Finset.subset_union_right

theorem sgFaceFluxEdge_mem_graph (m : Nat) (face : SGFace)
    (hface : face ∈ sgFacesOrdered m) :
    sgFaceFluxEdge face ∈ sgEdges m := by
  rw [sgEdges_eq_sgFaceEdgesList]
  apply sgFaceEdges_subset_list face (sgFacesOrdered m) hface
  simp [sgFaceEdges, sgFaceFluxEdge]


/-- Three vertices of an oriented triangular face are pairwise distinct. -/
def sgFaceVerticesDistinct (face : SGFace) : Prop :=
  face.1 ≠ face.2.1 ∧ face.2.1 ≠ face.2.2 ∧ face.2.2 ≠ face.1

/-- An injective vertex map preserves nondegeneracy of a triangular face. -/
theorem sgFaceVerticesDistinct_map (f : SGVertex → SGVertex)
    (hf : Function.Injective f) (face : SGFace)
    (hface : sgFaceVerticesDistinct face) :
    sgFaceVerticesDistinct (mapSGFace f face) := by
  rcases face with ⟨a, b, c⟩
  change a ≠ b ∧ b ≠ c ∧ c ≠ a at hface
  rcases hface with ⟨hab, hbc, hca⟩
  change f a ≠ f b ∧ f b ≠ f c ∧ f c ≠ f a
  exact ⟨fun h => hab (hf h), fun h => hbc (hf h), fun h => hca (hf h)⟩

/--
Every ordered leaf face at every level has three distinct vertices.
The proof follows the recursive child-map construction and uses only
injectivity of the three coordinate embeddings.
-/
theorem sgFacesOrdered_nondegenerate (m : Nat) (face : SGFace)
    (hface : face ∈ sgFacesOrdered m) :
    sgFaceVerticesDistinct face := by
  induction m generalizing face with
  | zero =>
      simp only [sgFacesOrdered, List.mem_singleton] at hface
      subst face
      norm_num [sgFaceVerticesDistinct]
  | succ m ih =>
      change face ∈
        (((sgFacesOrdered m).map (mapSGFace (sgCopy0 m)) ++
          (sgFacesOrdered m).map (mapSGFace (sgCopy1 m))) ++
          (sgFacesOrdered m).map (mapSGFace (sgCopy2 m))) at hface
      rcases List.mem_append.mp hface with h01 | h2
      · rcases List.mem_append.mp h01 with h0 | h1
        · obtain ⟨childFace, hchild, hEq⟩ := List.mem_map.mp h0
          rw [← hEq]
          exact sgFaceVerticesDistinct_map (sgCopy0 m)
            (sgCopy0_injective m) childFace (ih childFace hchild)
        · obtain ⟨childFace, hchild, hEq⟩ := List.mem_map.mp h1
          rw [← hEq]
          exact sgFaceVerticesDistinct_map (sgCopy1 m)
            (sgCopy1_injective m) childFace (ih childFace hchild)
      · obtain ⟨childFace, hchild, hEq⟩ := List.mem_map.mp h2
        rw [← hEq]
        exact sgFaceVerticesDistinct_map (sgCopy2 m)
          (sgCopy2_injective m) childFace (ih childFace hchild)

/-- A nondegenerate triangular face has exactly three distinct sides. -/
theorem sgFaceEdges_card_of_vertices_distinct (face : SGFace)
    (hface : sgFaceVerticesDistinct face) :
    (sgFaceEdges face).card = 3 := by
  rcases face with ⟨a, b, c⟩
  change a ≠ b ∧ b ≠ c ∧ c ≠ a at hface
  rcases hface with ⟨hab, hbc, hca⟩
  have hAB_BC : sgEdge a b ≠ sgEdge b c := by
    intro h
    have hmem : a ∈ sgEdge b c := by
      simpa [h] using (show a ∈ sgEdge a b by simp [sgEdge])
    simpa [sgEdge, hab, hca.symm] using hmem
  have hAB_CA : sgEdge a b ≠ sgEdge c a := by
    intro h
    have hmem : b ∈ sgEdge c a := by
      simpa [h] using (show b ∈ sgEdge a b by simp [sgEdge])
    simpa [sgEdge, hbc, hab.symm] using hmem
  have hBC_CA : sgEdge b c ≠ sgEdge c a := by
    intro h
    have hmem : b ∈ sgEdge c a := by
      simpa [h] using (show b ∈ sgEdge b c by simp [sgEdge])
    simpa [sgEdge, hbc, hab.symm] using hmem
  have hOuter :
      sgEdge a b ∉ insert (sgEdge b c) ({sgEdge c a} : Finset SGEdge) := by
    simp only [Finset.mem_insert, Finset.mem_singleton]
    exact fun h => h.elim hAB_BC hAB_CA
  have hInner : sgEdge b c ∉ ({sgEdge c a} : Finset SGEdge) := by
    simp only [Finset.mem_singleton]
    exact hBC_CA
  change (insert (sgEdge a b)
      (insert (sgEdge b c) ({sgEdge c a} : Finset SGEdge))).card = 3
  rw [Finset.card_insert_of_notMem hOuter]
  rw [Finset.card_insert_of_notMem hInner]
  simp

/-- Every ordered leaf face contributes exactly three distinct sides. -/
theorem sgFacesOrdered_faceEdges_card (m : Nat) (face : SGFace)
    (hface : face ∈ sgFacesOrdered m) :
    (sgFaceEdges face).card = 3 :=
  sgFaceEdges_card_of_vertices_distinct face
    (sgFacesOrdered_nondegenerate m face hface)


/-- Select one of the three vertices of an oriented triangular face. -/
def sgFaceVertex (face : SGFace) (i : Fin 3) : SGVertex :=
  if i.val = 0 then face.1 else if i.val = 1 then face.2.1 else face.2.2

/-- Face-vertex selection commutes with an injective or non-injective vertex map. -/
theorem sgFaceVertex_map (f : SGVertex → SGVertex) (face : SGFace) (i : Fin 3) :
    sgFaceVertex (mapSGFace f face) i = f (sgFaceVertex face i) := by
  fin_cases i <;> simp [sgFaceVertex, mapSGFace]

/-- Every vertex of an ordered level-m leaf face has barycentric weight 2^m. -/
theorem sgFacesOrdered_vertex_weight (m : Nat) (face : SGFace)
    (hface : face ∈ sgFacesOrdered m) (i : Fin 3) :
    sgWeight (sgFaceVertex face i) = 2 ^ m := by
  induction m generalizing face with
  | zero =>
      simp only [sgFacesOrdered, List.mem_singleton] at hface
      subst face
      fin_cases i <;> norm_num [sgFaceVertex, sgWeight]
  | succ m ih =>
      change face ∈
        (((sgFacesOrdered m).map (mapSGFace (sgCopy0 m)) ++
          (sgFacesOrdered m).map (mapSGFace (sgCopy1 m))) ++
          (sgFacesOrdered m).map (mapSGFace (sgCopy2 m))) at hface
      rcases List.mem_append.mp hface with h01 | h2
      · rcases List.mem_append.mp h01 with h0 | h1
        · obtain ⟨childFace, hchild, hEq⟩ := List.mem_map.mp h0
          rw [← hEq, sgFaceVertex_map]
          exact sgCopy0_weight m (sgFaceVertex childFace i) (ih childFace hchild i)
        · obtain ⟨childFace, hchild, hEq⟩ := List.mem_map.mp h1
          rw [← hEq, sgFaceVertex_map]
          exact sgCopy1_weight m (sgFaceVertex childFace i) (ih childFace hchild i)
      · obtain ⟨childFace, hchild, hEq⟩ := List.mem_map.mp h2
        rw [← hEq, sgFaceVertex_map]
        exact sgCopy2_weight m (sgFaceVertex childFace i) (ih childFace hchild i)

/-- Tags for the three half-scale child copies. -/
inductive SGChild
  | zero
  | one
  | two
  deriving DecidableEq

/-- The embedding associated with a child-copy tag. -/
def sgChildCopy (m : Nat) : SGChild → SGVertex → SGVertex
  | .zero => sgCopy0 m
  | .one => sgCopy1 m
  | .two => sgCopy2 m

/-- The unique midpoint shared by a pair of distinct child copies. -/
def sgChildMidpoint (m : Nat) : SGChild → SGChild → SGVertex
  | .zero, .one => (2 ^ m, 2 ^ m, 0)
  | .one, .zero => (2 ^ m, 2 ^ m, 0)
  | .zero, .two => (2 ^ m, 0, 2 ^ m)
  | .two, .zero => (2 ^ m, 0, 2 ^ m)
  | .one, .two => (0, 2 ^ m, 2 ^ m)
  | .two, .one => (0, 2 ^ m, 2 ^ m)
  | _, _ => (0, 0, 0)

/--
Two different child copies of level-m simplex points can only meet at
their prescribed common midpoint. This packages the three pairwise
intersection lemmas for all six ordered pairs of distinct children.
-/
theorem sgChildCopy_intersection (m : Nat) (i j : SGChild) (hij : i ≠ j)
    (x y : SGVertex)
    (hx : sgWeight x = 2 ^ m) (hy : sgWeight y = 2 ^ m)
    (h : sgChildCopy m i x = sgChildCopy m j y) :
    sgChildCopy m i x = sgChildMidpoint m i j := by
  cases i <;> cases j
  · exact False.elim (hij rfl)
  · simpa [sgChildCopy, sgChildMidpoint] using
      sgCopy01_intersection m x y hx hy h
  · simpa [sgChildCopy, sgChildMidpoint] using
      sgCopy02_intersection m x y hx hy h
  · have hmid := sgCopy01_intersection m y x hy hx h.symm
    calc
      sgCopy1 m x = sgCopy0 m y := h
      _ = (2 ^ m, 2 ^ m, 0) := hmid
  · exact False.elim (hij rfl)
  · simpa [sgChildCopy, sgChildMidpoint] using
      sgCopy12_intersection m x y hx hy h
  · have hmid := sgCopy02_intersection m y x hy hx h.symm
    calc
      sgCopy2 m x = sgCopy0 m y := h
      _ = (2 ^ m, 0, 2 ^ m) := hmid
  · have hmid := sgCopy12_intersection m y x hy hx h.symm
    calc
      sgCopy2 m x = sgCopy1 m y := h
      _ = (0, 2 ^ m, 2 ^ m) := hmid
  · exact False.elim (hij rfl)

end RFT.GraphArtin
