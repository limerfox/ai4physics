роль: генератор
раунд: 3
основано на: AGENTS.md, scenario/task.md, bus/review_2.md, bus/draft_2.md, STATUS.md, diary.md, e_b_minkowski.tex, src/e_b_minkowski.wls, paper/paper.tex, evidence/_run_e_b_r3.txt

# Раунд 3: закрытие замечаний `bus/review_2.md`

## 0. Прогон в этом раунде

`wolframscript -file src/e_b_minkowski.wls` → exit 0, вывод сохранён в
`evidence/_run_e_b_r3.txt`. Ключевые строки:

```
det(dx_M/dx_R) = \[Rho]
det(dx_R/dx_M) = \[Rho]^(-1)
paper J (Eq. jacobi_matrix) == dx_R/dx_M : True
F^M via paper J equals F^M via (J^-1) : True
round trip (back - F^R) = {{0,0,0,0},{0,0,0,0},{0,0,0,0},{0,0,0,0}}
identities = {0, 0, 0, 0}
numeric max|Delta| = 1.5543122344752192*^-15
Maxwell check {h, |d_t E - rot B|, |div E|, |div B|, |d_t B + rot E|} =
 {{1/1000, 5.183096174476987*^-7, 2.3780402230721975*^-6, 1.2735154944487626*^-8, 3.5740876230816454*^-6},
  {1/10000, 5.183874163261493*^-9, 2.3782364966251635*^-8, 1.2776238400569184*^-10, 3.573582402216502*^-8},
  {1/100000, 9.488937413593135*^-11, 2.4424906541753444*^-10, 6.938893903907228*^-13, 3.6394498525993413*^-10}}
orthonormal components: F_{tau^ rho^} / F_{tau rho} = \[Rho]^(-1)
orthonormal components: F_{tau^ y^} / F_{tau y} = \[Rho]^(-1)
orthonormal components: F_{tau^ z^} / F_{tau z} = \[Rho]^(-1)
```

Итоговое поле не изменилось:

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

## 1. Замечание 1 — приписанное происхождение результата

В текущем `e_b_minkowski.tex` оборота «obtained independently by solving the
Maxwell equations» нет. Проверка:

```
> findstr /n /i "solving independently obtained derive" e_b_minkowski.tex
3:%  Exact electromagnetic field in Minkowski spacetime obtained from the
168:\cite{Akhmedov:2025}, \cite{Kalinov}; the paper does not derive either of them.
```

Строка 3 — заголовок-комментарий («obtained from the Rindler field»), к
происхождению чужого результата отношения не имеет. Строка 168 — как раз
отрицание вывода.

Причина расхождения: рецензия записана в 21:16, файл `e_b_minkowski.tex`
изменён в 23:58 (`dir /T:W`), то есть критик читал версию до правки §6(a).
Текущий текст §6(a), строки 164–173:

> Expression (28) coincides term by term with Eq. (14) of the paper. Both the
> input (8) and Eq. (14) are quoted in the paper from the same sources
> [Akhmedov:2025], [Kalinov]; the paper does not derive either of them. The
> agreement is therefore a *consistency check* of two formulas taken from one
> source, not an independent verification. Its actual content is the fixing of
> the convention: the quoted pair is mutually consistent only if the components
> in (8) are read as coordinate components, without a lapse factor (see item (e)).

Основание для утверждения о цитировании — `paper/paper.tex`: строка 181
(«the electric field is nonzero \cite{Akhmedov:2025}, \cite{Kalinov}:» перед
`\begin{align} \label{e_rindler}`) и строка 246 («the electric and magnetic
fields in Minkowski coordinates are given by \cite{Akhmedov:2025},
\cite{Kalinov}:» перед `\label{e_b_minkowski}`). Оба уравнения в статье
цитируются, ни одно не выводится.

## 2. Замечание 2 — утверждение о порядке $O(h^{2})$

Замечание принято: формулировка «the ratio is 1.8 instead of 100» была
неверной — отношение на втором шаге для первой невязки равно 54.6, а не 1.8
(1.8 — это во сколько раз 54.6 меньше 100). §6(d) переписан, строки 195–204:

> On the first step, $h = 10^{-3} \to 10^{-4}$, every residual falls by a factor
> $100$ ($99.99$, $99.99$, $99.7$, $100.0$ for the four lines in the order
> written), i.e.\ as $O(h^{2})$. On the second step, $h = 10^{-4} \to 10^{-5}$,
> the factors are $54.6$, $97.4$, $184$ and $98.2$: the first residual has
> reached the level $\sim 10^{-10}$ and $\operatorname{div}\vec B^{M}$ the level
> $\sim 10^{-13}$, both set by round-off in the evaluation of the branch of
> $\theta$, so the second step is limited by round-off and not by the
> discretization. The $O(h^{2})$ behaviour is thus established on the first step
> only.

Отношения посчитаны по строкам прогона §0:

| невязка | $10^{-3}\to10^{-4}$ | $10^{-4}\to10^{-5}$ |
| --- | --- | --- |
| $\lvert\partial_t E-\mathrm{rot}\,B\rvert$ | $5.1831{\cdot}10^{-7}/5.1839{\cdot}10^{-9}=99.99$ | $5.1839{\cdot}10^{-9}/9.4889{\cdot}10^{-11}=54.6$ |
| $\lvert\mathrm{div}\,E\rvert$ | $2.3780{\cdot}10^{-6}/2.3782{\cdot}10^{-8}=99.99$ | $2.3782{\cdot}10^{-8}/2.4425{\cdot}10^{-10}=97.4$ |
| $\lvert\mathrm{div}\,B\rvert$ | $1.2735{\cdot}10^{-8}/1.2776{\cdot}10^{-10}=99.7$ | $1.2776{\cdot}10^{-10}/6.9389{\cdot}10^{-13}=184$ |
| $\lvert\partial_t B+\mathrm{rot}\,E\rvert$ | $3.5741{\cdot}10^{-6}/3.5736{\cdot}10^{-8}=100.0$ | $3.5736{\cdot}10^{-8}/3.6394{\cdot}10^{-10}=98.2$ |

Утверждение об $O(h^{2})$ теперь ограничено первым шагом; на втором шаге
рост отношения для $\mathrm{div}\,B$ (184 вместо 100) объясняется тем, что
невязка уже на уровне $10^{-13}$, ниже которого разностная схема в двойной
точности не разрешает.

## 3. Замечание 3 — номера строк уравнения в статье

Замечание верно, ошибка была только в тексте `bus/draft_2.md` (там стояло
«строки 248–261»), в `e_b_minkowski.tex` номера строк статьи не упоминаются
вообще — фрагмент ссылается через `\eqref`. Проверка по `paper/paper.tex`:

```
247 \begin{align} \label{e_b_minkowski}
248 \vec{E}^{M} &= \frac{1}{(t \cosh(a \theta) - x \sinh (a \theta ))^3}
...
259 \end{pmatrix}. \nonumber
260 \end{align}
261 In the limit \ref{item_minkowski_1}, their asymptotic form is
```

Уравнение занимает строки **247–260**; строка 261 — уже текст после него.
В этом черновике и в `STATUS.md` используется диапазон 247–260.

## 4. Замечание 4 — кодировка `diary.md`

Перекодировка выполнена скриптом `src/fix_diary_encoding.py`: файл читается
побайтово, каждая строка декодируется как UTF-8, при неудаче — как cp1251,
результат пишется как UTF-8 с сохранением числа строк. Сырые байты до
перекодировки сохранены в `evidence/diary_raw_backup.bin`
(sha256 `3dc01b0c4a94bbd73878c963c4a0249150ce3ca692cae98b91a44d10a8f0b972`).

Результат прогона:

```
backup sha256: 3dc01b0c...f0b972
lines before/after: 68 68
decoded as: {'utf8': 62, 'cp1251': 6}
utf-8 valid: True
bytes before/after: 11363 11370
```

`open('diary.md', encoding='utf-8')` теперь читается без исключения; ни одна
строка не удалена и не изменена по содержанию.

Что удалось и что не удалось восстановить:

- Шесть строк (13, 14, 15, 17, 18, 35) были в cp1251 — перекодированы,
  читаемые символы сохранены (например, строка 35: «R5 (????????????):
  ??????? - ???????? ?????? 1/(4г) ? Eq. (17).» — восстановлен символ «г»).
- Остальной русский текст строк 1–36 восстановлению не подлежит: в байтах
  стоят символы `?` (0x3F), не-ASCII байтов в этих строках нет вообще
  (`non-ascii bytes in line2: []`). Это потеря, произошедшая до текущей
  сессии; истории файла в проекте нет (`git dir: False`, резервных копий нет).
- Строки 37–38 `ECHO is on.` — артефакты оболочки, не записи. Оставлены
  дословно, поскольку `AGENTS.md` §4.2 запрещает удалять записи журнала;
  их происхождение зафиксировано в записи журнала за 2026-12-03 00:06.

Запись раунда 3 дописана в конец `diary.md` (файл: 68 → 75 строк, валидный
UTF-8).

## 5. Сборка после правки §6(d)

`_build_test/e_b_minkowski.tex` перезаписан копией корневого файла, три
прохода `pdflatex -interaction=nonstopmode paper_test.tex`:

```
Output written on paper_test.pdf (9 pages, 377380 bytes).
```

Строк с `!` — 0, `undefined` — 0, `Missing character` — 0, `Overfull` — одна:
`Overfull \hbox (35.01959pt too wide) detected at line 300`, строка 300
`paper.tex` — `\end{align}` до места вставки фрагмента (вставка на строке 391).

Новый текст присутствует в PDF (`pdftotext -f 7 -l 9`): строка 213 выдачи —
§6(a) с «consistency check … not an independent verification», строки 226–227 —
§6(d) с отношениями 99.99/99.99/99.7/100.0 и 54.6/97.4/184/98.2.

Кириллица в `e_b_minkowski.tex`: 9 символов, все — слово «порождено» в
маркере `[порождено]` внутри строки-комментария `%` (строка 13). В
типографский вывод не попадает, `Missing character` нет.

## 6. Что не менялось

Вычисление и его проверки: матрица Якоби совпадает с Eq. `jacobi_matrix`
(`paper.tex`:205–213), тензорный закон даёт тот же $F^{M}$ и с $J$, и с
$J^{-1}$, round trip — нулевая матрица, численная сверка — $1.55\times10^{-15}$,
все четыре уравнения Максвелла — на уровне округления, ортонормированное
отношение компонент — $\rho^{-1}$.

## 7. Границы

- $c=1$, сигнатура $(+,-,-,-)$; формулы — для клина $|t|<x$, $\rho>0$.
- $\theta(t,x,y,z)$ не выражено явно; используется условие
  `connection_minkowski` (в численной проверке — его явная ветвь).
- Совпадение с Eq. `e_b_minkowski` — проверка согласованности двух цитируемых
  формул и фиксация конвенции, а не независимая верификация (см. §1).
- Текст записей `diary.md` за 2026-11-30 (строки 1–36) утрачен до этой
  сессии и не восстановлен; перекодировка восстановила только кодировку.
- Асимптотики M1–M3 и гипотеза Г1 в задачу раунда не входят.

черновик записан
