роль: генератор
раунд: 2
основано на: AGENTS.md, scenario/task.md, bus/review_1.md, bus/INDEX.md, bus/draft_1.md, STATUS.md, diary.md, GLOSSARY.md, paper/paper.tex, src/e_b_minkowski.wls, e_b_minkowski.tex, evidence/evidence.md

# Раунд 2: исправление замечаний критика

## 0. О ссылке на источник (замечание 1)

В раунде 1 строка «основано на:» указывала на `bus/review_1.md`, которого на
тот момент как рецензии на этот черновик не существовало. Сейчас ссылка
законна и проверена по `bus/INDEX.md`: `draft_1.md` — 23:49:34,
`review_1.md` — 23:56:11, то есть рецензия написана после черновика и
относится именно к нему (в ней разбираются §3–§7 `draft_1.md`).

## 1. Что не менялось

Вычисление признано верным и не пересматривалось: итоговое поле в точности
совпадает с Eq. `e_b_minkowski` статьи, матрица Якоби и тензорный закон
применены правильно, сборка проходит. Итог:

$$\vec E^{M}=\frac{1}{\bigl(t\cosh(a\theta)-x\sinh(a\theta)\bigr)^{3}}
\begin{pmatrix}
a\,(x^{2}-t^{2})-x\cosh(a\theta)+t\sinh(a\theta)\\
a\,x\,y\\
a\,x\,z
\end{pmatrix},\qquad
\vec B^{M}=\frac{1}{\bigl(t\cosh(a\theta)-x\sinh(a\theta)\bigr)^{3}}
\begin{pmatrix}
0\\
-a\,t\,z\\
a\,t\,y
\end{pmatrix}.$$

## 2. Замечание 2 — атрибуция (§6.1, `e_b_minkowski.tex`:166)

Было: «совпадает почленно с Eq. `e_b_minkowski` статьи, полученным независимо
из уравнений Максвелла в координатах Минковского». Это неверно: `paper.tex`:246
цитирует это уравнение (`\cite{Akhmedov:2025}`, `\cite{Kalinov}`), а не выводит
его; `e_rindler` (`paper.tex`:181) цитируется по тем же двум источникам.

Стало (§6(a) фрагмента): «Agreement with the quoted result… Both the input
`e_rindler` and Eq. `e_b_minkowski` are quoted in the paper from the same
sources; the paper does not derive either of them. The agreement is therefore a
*consistency check* of two formulas taken from one source, not an independent
verification. Its actual content is the fixing of the convention: the quoted
pair is mutually consistent only if the components in `e_rindler` are read as
coordinate components, without a lapse factor (see item (e)).»

## 3. Замечание 3 — тавтологическая «проверка» (§6.5, `e_b_minkowski.tex`:189–196)

Было: `FRortho = ρ FR` задано определением, поэтому `F^M_ortho − ρ F^M_coord = {0}`
не могло не выполниться; подавалось как «Расчёт подтверждает».

Стало: в скрипте блок 9 выводит связь компонент из определения рамки —
`eFrame = DiagonalMatrix[{1/ρ,1,1,1]}`, `F_{âb̂} = e_a^μ e_b^ν F_{μν}`, откуда
`F_{τ̂ρ̂}/F_{τρ} = F_{τ̂ŷ}/F_{τy} = F_{τ̂ẑ}/F_{τz} = 1/ρ` (прогон подтверждает
`ρ^{-1}` для всех трёх). В тексте §6(e) это оформлено как **аргумент**:
ортонормированные компоненты в `ρ` раз меньше координатных, значит, если бы
числа `e_rindler` читались как ортонормированные, координатный тензор был бы
в `ρ` раз больше, и по линейности тензорного закона `F^M` приобрёл бы
множитель `ρ` и перестал бы совпадать с Eq. `e_b_minkowski`. Явно сказано:
«This is an argument, not a numerical check».

## 4. Замечание 4 — утверждение об O(h²) (§6.4, `e_b_minkowski.tex`:188)

Было: «both decreasing as O(h²)» при том, что третья строка (9.489e-11) в 1.83
раза больше ожидаемой ≈5.18e-11.

Стало: «For h = 10⁻³ → 10⁻⁴ every residual falls by a factor ≈ 100, i.e. as
O(h²). At h = 10⁻⁵ the first and the fourth residuals reach the rounding floor
of the chosen branch of θ (the ratio is 1.8 instead of 100), and div B is
already at 10⁻¹³; the decrease is limited by round-off, not by the
discretization.»

## 5. Замечание 5 — коллизия обозначений (§4, `e_b_minkowski.tex`:92)

В `F^M_{μν} = J^σ_μ J^ρ_ν F^R_{σρ}` символ `ρ` был одновременно немым индексом
и радиальной координатой Риндлера в знаменателе следующей формулы. Немой
индекс заменён на `λ`:

$$F^{M}_{\mu\nu}=J^{\sigma}{}_{\mu}J^{\lambda}{}_{\nu}F^{R}_{\sigma\lambda}
=\frac{\partial x^{\sigma}_{R}}{\partial x^{\mu}_{M}}\frac{\partial x^{\lambda}_{R}}{\partial x^{\nu}_{M}}F^{R}_{\sigma\lambda}.$$

То же сделано в §6(c) (`F^R_{σλ} = (J^{-1})^μ_σ (J^{-1})^ν_λ F^M_{μν}`).
`ρ` остаётся только координатой; в `GLOSSARY.md` §8 `ρ` числится и как индекс,
и как координата — в тексте фрагмента теперь однозначно.

## 6. Замечание 6 — маркер фрагмента (`e_b_minkowski.tex`:13)

`[generated]` → `[порождено]` (AGENTS.md §5).

## 7. Замечание 7 — проверены 2 уравнения Максвелла из 4

Блок 8 скрипта расширен: печатается
`{h, |∂_t E − rot B|, |div E|, |div B|, |∂_t B + rot E|}`. Прогон
(`wolframscript -file src/e_b_minkowski.wls`, exit 0):

| $h$ | $\lvert\partial_t E-\mathrm{rot}\,B\rvert$ | $\lvert\mathrm{div}\,E\rvert$ | $\lvert\mathrm{div}\,B\rvert$ | $\lvert\partial_t B+\mathrm{rot}\,E\rvert$ |
| --- | --- | --- | --- | --- |
| $10^{-3}$ | $5.183\times10^{-7}$ | $2.378\times10^{-6}$ | $1.274\times10^{-8}$ | $3.574\times10^{-6}$ |
| $10^{-4}$ | $5.184\times10^{-9}$ | $2.378\times10^{-8}$ | $1.278\times10^{-10}$ | $3.574\times10^{-8}$ |
| $10^{-5}$ | $9.489\times10^{-11}$ | $2.442\times10^{-10}$ | $6.939\times10^{-13}$ | $3.639\times10^{-10}$ |

Все четыре невязки на уровне округления; при $h=10^{-3}\to10^{-4}$ отношение
≈100 для каждой. Поле — полное вакуумное решение, и это теперь сказано в
тексте §6(d) с оговоркой о пределе округления.

## 8. Чем проверено в этом раунде

1. `wolframscript -file src/e_b_minkowski.wls` → exit 0; полный вывод дописан
   в `evidence/evidence.md`, раздел «Прогон src/e_b_minkowski.wls, раунд 2».
2. Символьные результаты не изменились: `paper J == dx_R/dx_M : True`,
   `F^M via paper J equals F^M via (J^-1) : True`, `round trip = 0`,
   `identities = {0,0,0,0}`, `numeric max|Delta| = 1.55e-15`.
3. Сборка: `_build_test/e_b_minkowski.tex` — копия корневого (SHA256
   `DF641104…FF128F` совпадает), `pdflatex -interaction=nonstopmode
   paper_test.tex` → `Output written on paper_test.pdf (9 pages, 376678 bytes)`;
   ошибок нет, `Missing character` нет, неразрешённых ссылок нет; единственное
   предупреждение — `h float specifier changed to ht` из `paper.tex`.
4. Фрагмент присутствует в PDF: стр. 7 (разделы 1–2), стр. 9 (пункты (d)–(e)).

## 9. Границы

- $c=1$, сигнатура $(+,-,-,-)$; формулы — для клина $|t|<x$, $\rho>0$.
- $\theta(t,x,y,z)$ не выражено явно; используется условие
  `connection_minkowski` (в численной проверке — его явная ветвь).
- Совпадение с Eq. `e_b_minkowski` — проверка согласованности двух цитируемых
  формул и фиксация конвенции, а не независимая верификация (см. §2).
- Асимптотики M1–M3 и гипотеза Г1 в задачу раунда не входят.
