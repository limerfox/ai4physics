(* e_b_minkowski.wls
   Exact electromagnetic field in Minkowski spacetime obtained from the Rindler
   field by transforming the tensor F_{mu nu} with the Jacobian matrix.
   Units: c = 1, signature (+,-,-,-).
   Coordinates: Minkowski (t,x,y,z), Rindler (tau,rho,y,z),
                t = rho Sinh[tau], x = rho Cosh[tau], y = y, z = z.
   Conventions: F_{t i} = E_i, F_{i j} = -eps_{i j k} B_k (coordinate components);
                in Rindler F_{tau i} = E^R_i (coordinate components, no lapse).
   Run: wolframscript -file src/e_b_minkowski.wls
*)

Module[{c, s, ER, FR, Jf, Ji, Jp, detJf, detJp, FM, FMpaper, EM, BM, EMm, BMm,
        sub, back, id1, id2, id3, id4, maxwell},
 c = Cosh[\[Tau]]; s = Sinh[\[Tau]];

 (* ---------- 1. Rindler field, Eq. e_rindler ---------- *)
 ER = {(a \[Rho] - Cosh[\[Tau] - a \[Theta]]), a y, a z}/(\[Rho] Sinh[\[Tau] - a \[Theta]]^3);

 (* F^R: indices 1=tau, 2=rho, 3=y, 4=z; B^R = 0 *)
 FR = ConstantArray[0, {4, 4}];
 FR[[1, 2]] = ER[[1]]; FR[[2, 1]] = -ER[[1]];
 FR[[1, 3]] = ER[[2]]; FR[[3, 1]] = -ER[[2]];
 FR[[1, 4]] = ER[[3]]; FR[[4, 1]] = -ER[[3]];

 (* ---------- 2. Jacobians ---------- *)
 Jf = {{c \[Rho], s, 0, 0}, {s \[Rho], c, 0, 0}, {0, 0, 1, 0}, {0, 0, 0, 1}}; (* dx_M/dx_R *)
 Ji = Inverse[Jf];                                                          (* dx_R/dx_M *)
 Jp = {{c/\[Rho], -s/\[Rho], 0, 0}, {-s, c, 0, 0}, {0, 0, 1, 0}, {0, 0, 0, 1}}; (* paper Eq. jacobi_matrix *)

 detJf = FullSimplify[Det[Jf]];
 detJp = FullSimplify[Det[Jp]];
 Print["det(dx_M/dx_R) = ", detJf];
 Print["det(dx_R/dx_M) = ", detJp];
 Print["paper J (Eq. jacobi_matrix) == dx_R/dx_M : ", FullSimplify[Jp == Ji]];

 (* ---------- 3. Tensor law, coordinate convention ---------- *)
 (* F^M_{ab} = (J^-1)^s_a (J^-1)^r_b F^R_{sr} *)
 FM = Table[Sum[Ji[[\[Sigma], A]] Ji[[\[Rho]i, B]] FR[[\[Sigma], \[Rho]i]], {\[Sigma], 4}, {\[Rho]i, 4}], {A, 4}, {B, 4}];
 (* same law written with the paper's J: F^M = Transpose[Jp].F^R.Jp *)
 FMpaper = Transpose[Jp].FR.Jp;
 Print["F^M via paper J equals F^M via (J^-1) : ", FullSimplify[FMpaper == FM]];

 EM = FullSimplify[{FM[[1, 2]], FM[[1, 3]], FM[[1, 4]]}];
 BM = FullSimplify[{-FM[[3, 4]], FM[[2, 4]], -FM[[2, 3]]}];
 Print["E^M (Rindler coordinates) = ", EM];
 Print["B^M (Rindler coordinates) = ", BM];

 (* ---------- 4. Substitution to Minkowski coordinates ---------- *)
 sub = {Cosh[\[Tau]] -> x/\[Rho], Sinh[\[Tau]] -> t/\[Rho]};
 EMm = FullSimplify[TrigExpand[EM] /. sub /. \[Rho] -> Sqrt[x^2 - t^2], Assumptions -> {x > 0, x^2 > t^2, a > 0}];
 BMm = FullSimplify[TrigExpand[BM] /. sub /. \[Rho] -> Sqrt[x^2 - t^2], Assumptions -> {x > 0, x^2 > t^2, a > 0}];
 Print["E^M (Minkowski) = ", EMm];
 Print["B^M (Minkowski) = ", BMm];

 (* ---------- 5. Round trip F^M -> F^R ---------- *)
 back = Table[Sum[Jf[[\[Sigma], A]] Jf[[\[Rho]i, B]] FM[[\[Sigma], \[Rho]i]], {\[Sigma], 4}, {\[Rho]i, 4}], {A, 4}, {B, 4}];
 Print["round trip (back - F^R) = ", FullSimplify[back - FR]];

 (* ---------- 6. Substitution identities ---------- *)
 id1 = FullSimplify[Sinh[\[Tau] - a \[Theta]] - (t Cosh[a \[Theta]] - x Sinh[a \[Theta]])/\[Rho] /. {t -> \[Rho] Sinh[\[Tau]], x -> \[Rho] Cosh[\[Tau]]}];
 id2 = FullSimplify[Cosh[\[Tau] - a \[Theta]] - (x Cosh[a \[Theta]] - t Sinh[a \[Theta]])/\[Rho] /. {t -> \[Rho] Sinh[\[Tau]], x -> \[Rho] Cosh[\[Tau]]}];
 id3 = FullSimplify[\[Rho]^2 - (x^2 - t^2) /. {t -> \[Rho] Sinh[\[Tau]], x -> \[Rho] Cosh[\[Tau]]}];
 id4 = FullSimplify[\[Rho]^3 Sinh[\[Tau] - a \[Theta]]^3 - (t Cosh[a \[Theta]] - x Sinh[a \[Theta]])^3 /. {t -> \[Rho] Sinh[\[Tau]], x -> \[Rho] Cosh[\[Tau]]}];
 Print["identities = ", {id1, id2, id3, id4}];

 (* ---------- 7. Numeric cross-check against Eq. e_b_minkowski ---------- *)
 Module[{av = 1.3, th = 0.7, pts, errs},
  pts = {{0.4, 1.7, 0.3, -0.2}, {-1.1, 2.3, 0.9, 0.5}, {2.0, 2.6, -0.7, 1.1}, {-0.05, 0.9, 0.1, 0.05}};
  errs = Table[
    Module[{\[Tau]0, \[Rho]0, y0, z0, cc, ss, ER0, FR0, Jf0, Ji0, FM0, EM0, BM0, t0, x0, Eref, Bref},
     {\[Tau]0, \[Rho]0, y0, z0} = p;
     cc = Cosh[\[Tau]0]; ss = Sinh[\[Tau]0];
     ER0 = {(av \[Rho]0 - Cosh[\[Tau]0 - av th]), av y0, av z0}/(\[Rho]0 Sinh[\[Tau]0 - av th]^3);
     FR0 = ConstantArray[0., {4, 4}];
     FR0[[1, 2]] = ER0[[1]]; FR0[[2, 1]] = -ER0[[1]];
     FR0[[1, 3]] = ER0[[2]]; FR0[[3, 1]] = -ER0[[2]];
     FR0[[1, 4]] = ER0[[3]]; FR0[[4, 1]] = -ER0[[3]];
     Jf0 = {{cc \[Rho]0, ss, 0, 0}, {ss \[Rho]0, cc, 0, 0}, {0, 0, 1, 0}, {0, 0, 0, 1}};
     Ji0 = Inverse[Jf0];
     FM0 = Table[Sum[Ji0[[\[Sigma], A]] Ji0[[\[Rho]i, B]] FR0[[\[Sigma], \[Rho]i]], {\[Sigma], 4}, {\[Rho]i, 4}], {A, 4}, {B, 4}];
     EM0 = {FM0[[1, 2]], FM0[[1, 3]], FM0[[1, 4]]};
     BM0 = {-FM0[[3, 4]], FM0[[2, 4]], -FM0[[2, 3]]};
     t0 = \[Rho]0 ss; x0 = \[Rho]0 cc;
     Eref = EMm /. {a -> av, \[Theta] -> th, t -> t0, x -> x0, y -> y0, z -> z0};
     Bref = BMm /. {a -> av, \[Theta] -> th, t -> t0, x -> x0, y -> y0, z -> z0};
     Max[Abs[EM0 - Eref], Abs[BM0 - Bref]]], {p, pts}];
  Print["numeric max|Delta| = ", Max[errs]]];

 (* ---------- 8. Maxwell equations in Minkowski coordinates ---------- *)
 Module[{av = 1.3, thfun, Ef, Bf, pt, E1, E2, E3, B1, B2, B3, res},
  thfun[t_, x_, y_, z_] := (1/av) (ArcTanh[t/x] - ArcCosh[(av/(2 Sqrt[x^2 - t^2])) (x^2 - t^2 + y^2 + z^2 + 1/av^2)]);
  Ef[t_, x_, y_, z_] := Module[{th = thfun[t, x, y, z], Dn},
    Dn = (t Cosh[av th] - x Sinh[av th])^3;
    {av (x^2 - t^2) + t Sinh[av th] - x Cosh[av th], av x y, av x z}/Dn];
  Bf[t_, x_, y_, z_] := Module[{th = thfun[t, x, y, z], Dn},
    Dn = (t Cosh[av th] - x Sinh[av th])^3;
    {0, -av t z, av t y}/Dn];
  E1 = Ef[#1, #2, #3, #4][[1]] &; E2 = Ef[#1, #2, #3, #4][[2]] &; E3 = Ef[#1, #2, #3, #4][[3]] &;
  B1 = Bf[#1, #2, #3, #4][[1]] &; B2 = Bf[#1, #2, #3, #4][[2]] &; B3 = Bf[#1, #2, #3, #4][[3]] &;
  pt = {0.4, 1.7, 0.3, -0.2};
  res = Table[
    Module[{d, divE, dE, curlB, divB, dB, curlE},
     d[f_, i_] := (f @@ (pt + hh UnitVector[4, i]) - f @@ (pt - hh UnitVector[4, i]))/(2 hh);
     divE = d[E1, 2] + d[E2, 3] + d[E3, 4];
     dE = {d[E1, 1], d[E2, 1], d[E3, 1]};
     curlB = {d[B3, 3] - d[B2, 4], d[B1, 4] - d[B3, 2], d[B2, 2] - d[B1, 3]};
     divB = d[B1, 2] + d[B2, 3] + d[B3, 4];
     dB = {d[B1, 1], d[B2, 1], d[B3, 1]};
     curlE = {d[E3, 3] - d[E2, 4], d[E1, 4] - d[E3, 2], d[E2, 2] - d[E1, 3]};
     {hh, Max[Abs[dE - curlB]], Abs[divE], Abs[divB], Max[Abs[dB + curlE]]}],
    {hh, {10^-3, 10^-4, 10^-5}}];
  Print["Maxwell check {h, |d_t E - rot B|, |div E|, |div B|, |d_t B + rot E|} = ", res]];

 (* ---------- 9. Orthonormal-frame convention: derivation, not a check ---------- *)
 (* e_tau^hat = (1/rho) d_tau, e_rho^hat = d_rho, e_y^hat = d_y, e_z^hat = d_z.
    F_{a^ b^} = e_a^mu e_b^nu F_{mu nu}  =>  F_{tau^ rho^} = F_{tau rho}/rho:
    the orthonormal components are rho^{-1} times the coordinate ones.
    Hence, if the numbers in Eq. e_rindler were orthonormal components, the
    coordinate tensor would be rho times larger, and by linearity of the tensor
    law F^M would be rho times larger as well. *)
 Module[{eFrame, Fframe},
  eFrame = DiagonalMatrix[{1/\[Rho], 1, 1, 1}];
  Fframe = Table[Sum[eFrame[[A, \[Sigma]]] eFrame[[B, \[Rho]i]] FR[[\[Sigma], \[Rho]i]], {\[Sigma], 4}, {\[Rho]i, 4}], {A, 4}, {B, 4}];
  Print["orthonormal components: F_{tau^ rho^} / F_{tau rho} = ", FullSimplify[Fframe[[1, 2]]/FR[[1, 2]]]];
  Print["orthonormal components: F_{tau^ y^} / F_{tau y} = ", FullSimplify[Fframe[[1, 3]]/FR[[1, 3]]]];
  Print["orthonormal components: F_{tau^ z^} / F_{tau z} = ", FullSimplify[Fframe[[1, 4]]/FR[[1, 4]]]];
  Print["=> orthonormal reading of e_rindler would multiply F^M by rho (linearity of the tensor law)"]];
]
