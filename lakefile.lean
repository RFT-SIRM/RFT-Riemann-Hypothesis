import Lake
open Lake DSL

package rftGraphArtin where
  version := v!"0.1.0"

require mathlib from git
  "https://github.com/leanprover-community/mathlib4" @
  "58f6e1abecd1dd1ec62c854c5c1d0aa266502bcf"

lean_lib GraphArtin
