# 编剧与审稿 · Save the Cat

只选与任务相符的诊断范围。单句、单场改写直接核对前后事件、人物声音和情绪转折，跳过全季节拍表与扫描脚本。剧本转分镜时保持已确认原文，不主动重写剧本。

Use Save the Cat as one diagnostic lens, not a universal law. Preserve the story's intended form, history, tone, audience, and strongest existing writing.

## Start With the Artifact

1. Read the available screenplay, outline, source text, and latest revision before asking the user to summarize them.
2. Identify the requested scope: diagnosis only, restructuring plan, scene rewrite, dialogue pass, or full revision.
3. Lock the format: feature, season, episode, short animation, stage adaptation, or other.
4. Record runtime, audience, tone, historical constraints, cultural goals, and source-material obligations.
5. For a full structural review of a Markdown screenplay with headings like `# 第一幕` and `## 场 1. 场名`, run `python scripts/audit_screenplay.py "<path>" --json` from the skill root. Read other formats directly. Check reported speaker counts and possible anachronisms against the original. The scanner cannot decide story quality.

Do not ask the user to provide a 15-beat draft when the full script is available. Infer the beats and clearly label uncertain inferences.

## Choose the Correct Scale

- **Feature:** map the whole film to 15 beats. Treat page positions as approximate proportions.
- **Limited series or season:** map the season to 15 beats, then give every episode its own hook, goal, obstacle, reversal, and exit question.
- **Six-act season:** use the reference mapping in [series-history-audit](series-history-audit.md); do not force each act to contain the same number of beats.
- **Short episode:** prioritize one dramatic objective and one meaningful turn. Do not compress a feature formula into five minutes.

## Diagnostic Workflow

### 1. Establish the story promise

State:

- protagonist and point of view
- external Want and internal Need
- primary dramatic question
- primary Save the Cat genre and optional secondary genre
- theme and the relationship or B Story that carries it
- audience promise: what viewers came to see repeatedly

Read [genre-cheatsheet](genre-cheatsheet.md) when genre fit is unclear.

### 2. Map the season or film beats

Map these beats without inventing missing scenes:

1. Opening Image
2. Theme Stated
3. Setup
4. Catalyst
5. Debate
6. Break Into Two
7. B Story
8. Fun and Games
9. Midpoint
10. Bad Guys Close In
11. All Is Lost
12. Dark Night of the Soul
13. Break Into Three
14. Finale
15. Final Image

Mark each beat as `clear`, `weak`, `late`, `duplicated`, or `missing`. A beat may span scenes or episodes.

### 3. Audit every act and episode

For each unit, identify:

- immediate character objective
- active obstacle or opponent
- choice that costs something
- reversal, discovery, or irreversible result
- change in relationships
- exit hook into the next unit

Dialogue alone is not a dramatic event. If a scene only explains known information, merge it, give it a task, or remove it.

### 4. Run the five-layer revision audit

1. **Causality:** Each major event causes the next; avoid a chain of visits, farewells, or speeches.
2. **Character function:** Every recurring named character has a distinct voice, knowledge level, relationship, and plot function. Check unexplained disappearances and geographically impossible returns.
3. **Conflict and transformation:** External pressure and internal change both escalate. Antagonists act, not merely discuss future harm.
4. **History and cultural tourism:** Classify claims as verified history, plausible fiction, explicit artistic presentation, or error. Cultural elements must enter through action, need, conflict, or emotional memory.
5. **Source and tone:** Preserve strong original poetry, humor, motifs, and character language. Modern expressions must belong to the speaker and must not flatten grief or historical identity.

Read [series-history-audit](series-history-audit.md) for historical and cultural-tourism work. Read [beat-traps](beat-traps.md) when a structural weakness is identified.

### 5. Rank fixes before rewriting

Lead with the highest-impact problems. For each problem provide:

- evidence by act and scene
- why it harms the audience experience
- smallest viable fix
- larger alternative when the small fix is insufficient
- characters and source material affected

Do not rewrite merely because diagnosis was requested. When the user asks for revision, retain approved decisions and implement the rewrite end to end.

## Save the Cat Moment

Find an early, specific action that makes the protagonist human, vulnerable, or worth following. It need not be sentimental and need not literally save anyone. For an established historical figure, prefer behavior that reveals the tension between public legend and private person.

If no clear moment exists, offer two or three options tied to later payoff. Do not claim audience empathy is impossible without a textbook-perfect moment.

## Series Rules

- Give each episode a local objective; “continue the season story” is not enough.
- Let the midpoint change the meaning of events, not merely increase danger.
- Keep All Is Lost and Dark Night distinct when runtime allows; in a short episode they may be adjacent but should perform different emotional functions.
- Make the B Story load-bearing: it should alter a decisive choice in the finale.
- Repeat motifs with changed meaning. An arrival song can return as a farewell song; a bridge can shift from public achievement to private reconciliation.
- Track supporting-character continuity across episodes, including location, travel time, employment, family duties, and knowledge.

## Historical Drama Rules

- Verify dates, offices, geography, kinship, poem chronology, costumes, and named cultural traditions when accuracy matters.
- Do not present a contemporary intangible-cultural-heritage performance as a documented ancient ceremony. Label it as an artistic presentation and keep the material world period-consistent.
- Do not put a later poem into an earlier character's mouth as if composed on that day. Use a later-life voice-over or epilogue when appropriate.
- Let fiction serve character or causality. Do not invent bureaucracy merely to create noise; state the fictionalization in production notes.
- Keep local food and scenery inside transactions, labor, hospitality, illness, travel, ritual, or memory.

## Dialogue and Comedy Rules

- Preserve individual vocabulary, sentence length, education, status, rhythm, and emotional avoidance.
- Servants and laborers should not suddenly use abstract policy or internet-marketing language unless the mismatch is an intentional joke.
- Use modern contrast sparingly and assign it consistently by character.
- Build comedy from misunderstanding, behavior, status, callback, and failed dignity. Avoid stacking punchlines over grief, illness, or historical suffering.
- Restore valuable source dialogue when it performs character or theme; do not restore long exposition merely because it is original.

## Output Formats

Select the relevant items for the requested scope. A single scene does not require a season report.

### Diagnosis

1. Overall verdict
2. Findings ranked by impact, with act and scene evidence
3. Season-level 15-beat map
4. Character continuity and voice audit
5. History, poetry, and cultural-tourism audit
6. Top three fixes
7. Proposed revision scope

### Beat sheet

Include logline, format, genre, protagonist, Want versus Need, Save the Cat moment, 15-beat table, episode turns, theme, B Story mechanism, midpoint reversal, risks, and open questions.

### Revision plan

For every affected act or episode list: goal, conflict, turn, retained source material, historical boundary, character changes, and estimated runtime effect.

## Resources

- [genre-cheatsheet](genre-cheatsheet.md): genre selection and hybrid guidance
- [beat-traps](beat-traps.md): beat-level failure modes and repair patterns
- [series-history-audit](series-history-audit.md): six-act, short-series, historical, poetry, and cultural-tourism audit
- [Markdown scanner](../scripts/audit_screenplay.py): deterministic Markdown structure and continuity scan
