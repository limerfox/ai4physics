# Рецензия

<!-- Поля повторяют форму рецензии конференции курса на OpenReview.
     Подсказки стоят в комментариях: их не видно в готовом тексте, проверка их не считает.
     Проверка файла: python check_review.py <файл>. -->

## Краткое изложение

<!-- Три–пять предложений своими словами: какая задача поставлена, каким методом решена,
     как проверен результат, каков главный вывод. Автор статьи должен согласиться
     с этим изложением. -->
In this article, the authors investigate the estimation of the maximum possible error in the reconstruction of real-valued signals defined on graphs with a finite set of vertices. They formulate and prove theorems establishing that the minimax error depends solely on whether or not the restriction of the set of observed coordinates to a linear real subspace is injective. The authors also consider the applicability of the theorem to boundary cases. The proof of the theorem has been partially verified in Lin4. The main conclusion of the article is that the authors reformulated a theorem that had already been proven earlier in a coordinate-independent form and proved it in this form.
## Сильные стороны

<!-- Каждый пункт — со ссылкой на место в статье: раздел, рисунок, таблица, формула,
     страница. -->

- The article is written in clear language, making it accessible even to a reader with no prior background in the subject.
- In Section 2, "Related Work", the literature review provides sufficient context to understand the specific problem the authors are addressing. The links to the works are provided correctly and allow one to find all the works except the last one, but the author writes about this in the text of the article.
- The statement of the theorem and its proof are written clearly, with a few exceptions (Sections 3 and 4). After proving the theorem, the authors examine boundary cases and explain the implications of the proof for these instances (085-093, right side).
- The authors honestly noted that they have not yet fully succeeded in formalizing the paper; however, they identified the objects required for the proof and were able to verify a pointwise upper bound for the zero rule (125-145). This partial formalization is also mentioned in both the abstract (026-030) and the conclusion (111-114, right side).

## Слабые стороны

<!-- Главная часть рецензии, 3–5 пунктов. Каждый пункт: что не так, где (место в статье),
     что исправить или проверить. Мелкие замечания — одной строкой в конце. -->

- Section 3, "Problem Formulation," has several shortcomings: the object $f$ (067) is not defined (its formal notation suggests it is a function, yet its membership in the set $E$ is confusing) and it is not specified where exactly the fact that $W$ is a real linear subspace is utilized (063). It is worth supplementing the definition of $f$ for complete clarity and clearly showing where the properties of the real linear subspace $W$ are used.
- In Section 4, "Theorem and Proof," the proposal for the specific $g$ (059, right side) should be better justified by linking it to the chosen $h$ and providing a clear bridge — in terms of the squared unseen loss — to the resulting upper bound (067).
- The authors note that source [8] is unavailable (see the "References" section, pp. 203–206). Nevertheless, this work is of particular interest in the context of the present study, as the authors rely heavily upon it—specifically, upon a theorem (pp. 046–050, left-hand column) proven in that source, which the authors have reformulated using different terminology (avoiding coordinate notation). Without access to the original statement and proof, it remains unclear whether the reformulation and proof provided by the authors differ significantly from the results presented in [8].

## Вопросы авторам

<!-- Вопросы, ответ на которые может изменить вашу оценку. -->

- 

## Рекомендация

<!-- 4 — принять, 3 — скорее принять, 2 — скорее отклонить, 1 — отклонить.
     Рекомендация следует из слабых сторон. -->

Рекомендация: 3

## Уверенность

<!-- От 1 до 5: насколько вы доверяете своей оценке. -->

Уверенность: 3

## Сравнение с машинной рецензией

<!-- Заполняет рецензент после того, как написана своя рецензия и получена машинная.
     Модель этот раздел не заполняет.
     Добавила — замечание модели, которого у вас не было, с местом в статье.
     Упустила — ваше замечание, которого нет у модели.
     Ошиблась — утверждение модели, которое не подтверждается текстом статьи. -->

- Добавила: в сильных сторонах модель явно перечислила то, что было сделано автором, с указанием примеров, когда у меня написан факт без примеров к нему.
- Упустила: не указала, что ссылка [8] недоступна, хотя это главный источник в статье, теорему из которой автору переформулировывают и доказывают.
- Ошиблась: в третьем пункте слабых сторон модель ошиблась, говоря о том, что авторы не объяснили, почему нулевое правило является оптимальным worst-case правилом, тогда как авторы итеративно показали, что сначала они ограничили оценку супремумом по $f$ снизу, а затем ограничили сверху инфинумом по правилам, доказательство является полным. Еще не ошибка, но считаю большую часть вопросов к автору избыточными и выходящими за рамки исследований к этой статье. Скорее их можно воспринять как вопросы для размышлений и для будущих исследований.
