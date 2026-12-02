роль: генератор
раунд: 1
основано на: AGENTS.md, scenario/task.md, GLOSSARY.md, ONTOLOGY.yaml, research/problem.md, paper/paper.tex, src/e_b_minkowski.wls, evidence/evidence.md, STATUS.md, bus/review_1.md

# Точное поле в пространстве-времени Минковского из поля в пространстве-времени Риндлера

## 1. Что сделано

Задача `scenario/task.md`: по заданному полю в координатах Риндлера
(`e_rindler`) получить точное поле в координатах Минковского преобразованием
тензора $F_{\mu\nu}$ матрицей Якоби; результат записать в `e_b_minkowski.tex`.

Вычисление выполнено в Wolfram Language двумя независимыми путями:

1. `src/e_b_minkowski.wls` — прогон `wolframscript -file src/e_b_minkowski.wls`,
   exit 0, полный вывод в `evidence/evidence.md`.
2. Отдельный вызов `tool-mcp-wolfram` (`wolfram_to_tex`), где тензорное
   преобразование собрано с нуля, без обращения к скрипту; вывод записан в
   `evidence/evidence.md`, раздел «Независимый расчёт через tool-mcp-wolfram».

Оба пути дают одинаковый результат.

## 2. Обозначения и конвенции

Координаты Минковского $(t,x,y,z)$, $ds^{2}=dt^{2}-dx^{2}-dy^{2}-dz^{2}$;
координаты Риндлера $(\tau,\rho,y,z)$, $ds^{2}=\rho^{2}d\tau^{2}-d\rho^{2}-dy^{2}-dz^{2}$.
Преобразование (`coordinate_transformation` статьи):

$$t=\rho\sinh\tau,\qquad x=\rho\cosh\tau,\qquad y=y,\qquad z=z,$$

обратно в клине $|t|<x$, $\rho>0$:

$$\rho=\sqrt{x^{2}-t^{2}},\qquad \cosh\tau=\frac{x}{\rho},\qquad \sinh\tau=\frac{t}{\rho}.$$

Компоненты поля — координатные компоненты тензора:
$F_{ti}=E_{i}$, $F_{ij}=-\varepsilon_{ijk}B_{k}$; в координатах Риндлера
$F_{\tau i}=E^{R}_{i}$ без множителя $\rho$.

## 3. Матрица Якоби

Матрица статьи (`jacobi_matrix`) — это $\partial x^{\mu}_{R}/\partial x^{\nu}_{M}$:

$$J^{\mu}{}_{\nu}=\frac{\partial x^{\mu}_{R}}{\partial x^{\nu}_{M}}=
\begin{pmatrix}
\dfrac{\cosh\tau}{\rho} & -\dfrac{\sinh\tau}{\rho} & 0 & 0\\[2mm]
-\sinh\tau & \cosh\tau & 0 & 0\\
0 & 0 & 1 & 0\\
0 & 0 & 0 & 1
\end{pmatrix},
\qquad \det J=\frac{1}{\rho}.$$

Обратная к ней — прямое преобразование $\partial x^{\mu}_{M}/\partial x^{\nu}_{R}$:

$$(J^{-1})^{\mu}{}_{\nu}=
\begin{pmatrix}
\rho\cosh\tau & \sinh\tau & 0 & 0\\
\rho\sinh\tau & \cosh\tau & 0 & 0\\
0 & 0 & 1 & 0\\
0 & 0 & 0 & 1
\end{pmatrix},
\qquad \det J^{-1}=\rho.$$

Проверено символьно: матрицы взаимно обратны, `paper J == dx_R/dx_M : True`,
`F^M via paper J equals F^M via (J^-1) : True`. Так как $\det J^{-1}=\rho\to 0$
при $\rho\to 0$, преобразование покрывает только клин $|t|<x$ и вырождается
на горизонте Риндлера.

## 4. Тензорный закон и промежуточный результат

$$F^{M}_{\mu\nu}=J^{\sigma}{}_{\mu}J^{\rho}{}_{\nu}F^{R}_{\sigma\rho}
=\frac{\partial x^{\sigma}_{R}}{\partial x^{\mu}_{M}}\frac{\partial x^{\rho}_{R}}{\partial x^{\nu}_{M}}F^{R}_{\sigma\rho}.$$

Подстановка поля Риндлера $\vec E^{R}=\bigl(a\rho-\cosh(\tau-a\theta),\,ay,\,az\bigr)/\bigl(\rho\sinh^{3}(\tau-a\theta)\bigr)$,
$\vec B^{R}=0$ даёт поле, ещё выраженное через координаты Риндлера:

$$\vec E^{M}=\frac{1}{\rho^{2}\sinh^{3}(\tau-a\theta)}
\begin{pmatrix}
a\rho-\cosh(\tau-a\theta)\\
a\,y\cosh\tau\\
a\,z\cosh\tau
\end{pmatrix},
\qquad
\vec B^{M}=\frac{1}{\rho^{2}\sinh^{3}(\tau-a\theta)}
\begin{pmatrix}
0\\
-a\,z\sinh\tau\\
a\,y\sinh\tau
\end{pmatrix}.$$

Покомпонентно: $E^{M}_{x}=E^{R}_{\rho}/\rho$, $E^{M}_{y}=E^{R}_{y}\cosh\tau/\rho$,
$B^{M}_{y}=-E^{R}_{z}\sinh\tau/\rho$, $B^{M}_{z}=E^{R}_{y}\sinh\tau/\rho$.
Магнитное поле появляется при $\vec B^{R}=0$, потому что матрица Якоби
перемешивает направления $\tau$ и $\rho$.

## 5. Точное поле в координатах Минковского

Использованы точные тождества (проверены символьно, `identities = {0,0,0,0}`):

$$\sinh(\tau-a\theta)=\frac{t\cosh(a\theta)-x\sinh(a\theta)}{\rho},
\qquad
\cosh(\tau-a\theta)=\frac{x\cosh(a\theta)-t\sinh(a\theta)}{\rho},$$

откуда $\rho^{3}\sinh^{3}(\tau-a\theta)=\bigl(t\cosh(a\theta)-x\sinh(a\theta)\bigr)^{3}$.
Итог:

$$\boxed{
\begin{aligned}
\vec E^{M}&=\frac{1}{\bigl(t\cosh(a\theta)-x\sinh(a\theta)\bigr)^{3}}
\begin{pmatrix}
a\,(x^{2}-t^{2})-x\cosh(a\theta)+t\sinh(a\theta)\\
a\,x\,y\\
a\,x\,z
\end{pmatrix},\\[2mm]
\vec B^{M}&=\frac{1}{\bigl(t\cosh(a\theta)-x\sinh(a\theta)\bigr)^{3}}
\begin{pmatrix}
0\\
-a\,t\,z\\
a\,t\,y
\end{pmatrix}.
\end{aligned}}$$

Здесь $\theta=\theta(t,x,y,z)$ — запаздывающее собственное время заряда,
определяемое условием `connection_minkowski` статьи; в координатах Риндлера
эквивалентное условие — `connection_rindler`.

## 6. Проверки

Все пункты воспроизводятся `src/e_b_minkowski.wls`; вывод — в `evidence/evidence.md`.

1. **Совпадение с известным результатом.** Выражение из п. 5 совпадает почленно
   с Eq. `e_b_minkowski` статьи, полученным независимо из уравнений Максвелла
   в координатах Минковского. Независимый расчёт через `tool-mcp-wolfram` даёт
   те же компоненты.
2. **Численная сверка.** Прямое численное вычисление тензорного закона в четырёх
   точках клина Риндлера ($a=1.3$, $a\theta=0.7$):
   `numeric max|Delta| = 1.5543122344752192*^-15` для $\vec E^{M}$ и $\vec B^{M}$.
3. **Обратимость.** Обратное преобразование возвращает исходное поле Риндлера:
   `round trip (back - F^R)` — нулевая матрица $4\times4$.
4. **Уравнения Максвелла.** Для итогового поля с явной зависимостью
   $\theta(t,x,y,z)$ проверены $\partial_{t}\vec E^{M}=\operatorname{rot}\vec B^{M}$
   и $\operatorname{div}\vec E^{M}=0$ центральными разностями при
   $h=10^{-3},10^{-4},10^{-5}$. Невязки приведены отдельно по уравнениям:

   | $h$ | $\lvert\partial_{t}\vec E^{M}-\operatorname{rot}\vec B^{M}\rvert$ | $\lvert\operatorname{div}\vec E^{M}\rvert$ |
   | --- | --- | --- |
   | $10^{-3}$ | $5.183\times10^{-7}$ | $2.378\times10^{-6}$ |
   | $10^{-4}$ | $5.184\times10^{-9}$ | $2.378\times10^{-8}$ |
   | $10^{-5}$ | $9.489\times10^{-11}$ | $2.442\times10^{-10}$ |

   Обе убывают как $O(h^{2})$.
5. **Ортонормированная конвенция.** В ортонормированном базисе
   $e_{\hat\tau}=\rho^{-1}\partial_{\tau}$, $e_{\hat\rho}=\partial_{\rho}$,
   $e_{\hat y}=\partial_{y}$, $e_{\hat z}=\partial_{z}$ имеем
   $F_{\tau i}=\rho\,E^{R}_{\hat i}$, то есть всё поле Риндлера умножается на
   $\rho$ относительно п. 4. Расчёт подтверждает
   `F^M_ortho - rho F^M_coord = {0}` и `E^M_ortho / E^M_coord = {rho, rho, rho}`:
   в этой конвенции результат приобрёл бы лишний множитель $\rho$ и перестал бы
   совпадать с Eq. `e_b_minkowski`. Поэтому вход `e_rindler` читается как
   координатные компоненты.
6. **Вырождение на горизонте.** $\det J^{-1}=\rho\to 0$ при $\rho\to 0$:
   перенос матрицей Якоби определён только внутри клина $|t|<x$ и вырождается
   на горизонте Риндлера.

## 7. Артефакты

| Файл | Содержание |
| --- | --- |
| `e_b_minkowski.tex` | Фрагмент статьи: обозначения, матрицы Якоби, тензорный закон, промежуточный результат, итоговое поле, проверки. |
| `src/e_b_minkowski.wls` | Скрипт Wolfram Language, 9 блоков вычислений. |
| `evidence/evidence.md` | Вывод скрипта, независимый расчёт `tool-mcp-wolfram`, лог сборки. |
| `_build_test/` | `paper_test.tex` (копия `paper.tex` + `\input{e_b_minkowski}`), заглушка `figures/penrose.png`, логи. |

Сборка фрагмента в составе статьи: `pdflatex -interaction=nonstopmode paper_test.tex`
→ `Output written on paper_test.pdf (9 pages, 376014 bytes)`, ошибок нет,
`Missing character` нет, неразрешённых ссылок нет.

## 8. Границы результата

- Результат получен в единицах $c=1$ и сигнатуре $(+,-,-,-)$.
- Формулы п. 5 записаны для точек клина Риндлера $|t|<x$; продолжение за клин
  в этой задаче не вычислялось.
- $\theta(t,x,y,z)$ не выражено явно: оно определяется условием
  `connection_minkowski`. Явная зависимость использована только в численной
  проверке уравнений Максвелла (п. 6.4).
- Асимптотики M1–M3 и проверка гипотезы Г1 в задачу раунда не входят.
