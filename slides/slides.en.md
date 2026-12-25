---
theme: none
title: Plan one path at a time
info: Training for new developers. The ideas behind our planning skill, and how to use them.
layout: cover
colorSchema: light
canvasWidth: 1280
aspectRatio: 16/9
transition: fade
fonts:
  sans: Inter,Noto Sans Thai
  serif: Prompt
  mono: JetBrains Mono
  weights: '400,500,600'
htmlAttrs:
  lang: en
monaco: false
drawings:
  persist: false
---

# Plan one path at a time

How we plan, and how to use it on your first task

<!--
**Key point:** by the end, each person can pick up one piece of work and finish it alone.

- Say who you are, then what the example system does: it tells a carrier and its customers which parcels are late
- The examples come from a real design. The names and codes are changed, and most figures are invented
- Nobody needs to know the code yet
- Ask people to stop you when a word is new

**Next:** start with a question, before any theory.
-->

---
layout: ask
---

# One second past the deadline. Is it late?

Deadline: Thursday 23:59:59. Delivered: Friday 00:00:00.

<p v-click><strong>Our rule says late.</strong> The screen says “less than 1 hour late”.</p>

<!--
**Key point:** two good developers can answer this differently, and both would write code that looks right.

- (show of hands) Who says late? Who says on time? Who would have asked?
- Leave the silence for a moment
- [click] The rule says “after the deadline”, so one second is enough. The hours round to 0.0, so the screen needs its own wording

**Next:** when would the team have found out that they disagree?
-->

---
sec: Why plan this way
foot: A sketch of the order of work. Bar lengths are not measurements.
---

# Splitting by layer makes everyone wait

<Pic name="wait" />

<p v-click class="say">On the left, “is it late?” comes up last, when it costs the most.</p>

<!--
**Key point:** on the left, the layers meet for the first time on the last day.

- Walk the left side slowly: database, then API, then screen. Who is idle on day one?
- The right side starts with one small box: the contract
- After that box, most of the work runs side by side
- Ask: has anyone lived through the left side?

**Next:** the one sentence this whole course defends.
-->

---
layout: statement
---

# Agree on the right answer before anyone writes code

It feels slower on the first morning. It is faster by the end of the week.

<!--
**Key point:** this is our position, and a reasonable person can disagree with it.

- The usual objection: “we will learn by coding”. True for a spike, which we throw away
- For work we keep, the cost is in joining the parts, not in typing them
- “Faster by the end of the week” is our experience and our belief, not a measurement. Say so

**Next:** three things to remember.
-->

---
sec: Why plan this way
---

# Three things to take home

<div class="list">
<div v-click><b>One path at a time.</b> Finish it, then start the next.</div>
<div v-click><b>Answer first.</b> Then write the code.</div>
<div v-click><b>Find out sooner.</b> Today, not on the last day.</div>
</div>

<!--
**Key point:** if they forget everything else, these three are enough.

- Read each one aloud, then stop. No explanation yet
- If someone asks: a path is something a user can see. The answer is the contract and the expected result. Sooner means marking guesses, testing early and watching the first release
- Everything after this slide supports one of the three
- Tell them they will be asked for these at the end

**Next:** we need an example to carry through the day.
-->

---
sec: Why plan this way
foot: Test data, not a real parcel. Data set TD-SC-06-1
---

# Meet the parcel we follow today

<Pic name="parcel" />

<p class="say">What happens to it has a name: <b>SC-06, delivered after the deadline</b></p>

<!--
**Key point:** one invented parcel explains almost every idea in this course.

- Accepted Tuesday, due Thursday 23:59:59, delivered Friday 10:05
- 10.08 hours late. Remember this number, we will work it out by hand
- While it was still travelling after the deadline, its level was “critical”
- It is invented. We never use a real parcel in a test

**Next:** how one sentence about this parcel becomes work for a team.
-->

---
sec: Why plan this way
foot: The issue numbers are examples.
---

# One sentence becomes eight issues

<div class="cols three">
<div class="tile"><h3><i>1</i>A sentence</h3><Pic name="eight1" /></div>
<div v-click class="tile"><h3><i>2</i>The paths</h3><Pic name="eight2" /></div>
<div v-click class="tile"><h3><i>3</i>The test data</h3><Pic name="eight3" /></div>
<div v-click class="tile"><h3><i>4</i>The contract</h3><Pic name="eight4" /></div>
<div v-click class="tile"><h3><i>5</i>The lanes</h3><Pic name="eight5" /></div>
<div v-click class="tile"><h3><i>6</i>Eight issues</h3><Pic name="eight6" /></div>
</div>

<!--
**Key point:** this is the whole method on one page. The rest of the course is these six boxes.

- Someone says what can happen
- [click] Two outcomes, so two paths. We plan the red one
- [click] Two parcels worth testing, with answers worked out by hand
- [click] What the screen asks, and what the service answers
- [click] One piece of work per layer
- [click] The scenario, its test data and six lanes

**Next:** four ideas sit under these boxes.
-->

---
sec: Why plan this way
---

# Four ideas hold the method up

<div class="list">
<div v-click><b>1 Cut the work</b> into paths</div>
<div v-click><b>2 Agree first</b> on the contract</div>
<div v-click><b>3 Data before code:</b> know the right answer</div>
<div v-click><b>4 Say what you don’t know:</b> mark every guess</div>
</div>

<!--
**Key point:** four ideas, and the first half of the day has one section for each.

- [click:4] One line each, no details yet
- Point back to the six boxes: idea 1 made the paths and lanes, idea 2 the contract, idea 3 the test data
- Idea 4 has no box. It is what you do whenever one of the boxes has a hole in it

**Next:** each idea comes at three levels.
-->

---
sec: Why plan this way
foot: The example is idea 1, cut the work.
---

# Tools change. Principles stay.

<div class="cols three roomy">
<div class="tile"><h3><span class="level c">Concept</span></h3><p>The picture in your head</p><p><b>Paths across, layers down</b></p></div>
<div v-click class="tile"><h3><span class="level p">Principle</span></h3><p>How you decide</p><p><b>A new path is a new scenario</b></p></div>
<div v-click class="tile"><h3><span class="level d">Practice</span></h3><p>What you do</p><p><b>Start with the thinnest path</b></p></div>
</div>

<!--
**Key point:** a practice may not fit your next project. The principle behind it still will.

- The same coloured label is at the top of each slide. It says which level we are on
- [click] When two people disagree, go to this one
- [click] This one changes with the tools and the file formats
- When a practice does not fit, go back one step to the left

**Next:** idea one.
-->

---
layout: divider
n: 1
---

# Cut the work

How small is small enough?

<!--
Ask the question and take one or two answers. Do not correct them yet. The answer is on slide 43: one person can finish it alone, and its “Done when” can be checked.
-->

---
sec: Cut the work
lv: c
foot: Five scenarios from one design.
---

# A column is a scenario, a row is a lane

<Pic name="cells" />

<!--
**Key point:** we cut two ways, so one filled cell is one issue for one person.

- A **scenario** is one path through the system. We use this word all day
- A **lane** is one layer of that path
- Do not read the cells. Point at one column, then at one row
- Look at the dashes. SC-06 needs no new rule, because SC-02 already built it
- Ask: what is in the cell where “screen” meets “delivered on time”?

**Next:** how do you know when you need a new column?
-->

---
layout: split
sec: Cut the work
lv: p
---

# New values are data. A new path is a new scenario.

<div class="list" style="font-size:28px">
<div><b>1</b> Same steps?</div>
<div><b>2</b> Same things saved?</div>
<div><b>3</b> Same kind of answer?</div>
</div>

::right::

<table>
<thead><tr><th>Compared with our parcel</th><th>1</th><th>2</th><th>3</th><th>Goes to</th></tr></thead>
<tbody>
<tr v-click><td>Friday 00:00:00, one second late</td><td>✓</td><td>✓</td><td>✓</td><td><span class="mark ok">same: a data set</span></td></tr>
<tr v-click><td>Thursday 23:59:59, on time</td><td>✓</td><td>✓</td><td>✗</td><td><span class="mark alt">SC-03</span></td></tr>
<tr v-click><td>The same scan arrives twice</td><td>✓</td><td>✗</td><td></td><td><span class="mark alt">SC-07</span></td></tr>
</tbody>
</table>

<!--
**Key point:** ask the three questions in order, and stop at the first no.

- [click] Three yeses: it is one more data set in the same scenario
- [click] The answer is “on time”, a different kind of answer, so another scenario
- [click] The second scan is only counted, nothing else is saved, so another scenario
- Let the group answer before each click
- Name a scenario for what happens, not for a layer: “Delivered after the deadline”, not “Add the late column”

**Next:** many paths. Which one first?
-->

---
sec: Cut the work
lv: d
---

# Start with the thinnest path, end with untidy input

<Pic name="grow" />

<p class="say">Later paths start as a <b>stub</b>: the path and its open questions.</p>

<!--
**Key point:** the first path should do almost nothing, and touch every layer.

- SC-01: a number is created and can be read back. That is all
- Then the main rule, then the happy journey, then the other paths
- Untidy input comes last: repeated, out of order, unknown
- Why stubs? Nobody should write details for work that may change

**Next:** how do you see that a path is missing?
-->

---
sec: Cut the work
lv: d
foot: Shortened. The full picture has more ends.
---

# Draw every path in one picture

<Pic name="paths" />

<p v-click class="say">An end without test data is a path <b>nobody will test</b>.</p>

<!--
**Key point:** the happy path runs straight through. Every other path leaves where things go differently.

- Follow the green line first
- At each step ask: what else can happen here?
- Every end shows what the user sees, and names its test data
- [click:4] It works the other way too: test data without an end is a path nobody drew

**Next:** we can cut the work. How do two people build two pieces at once?
-->

---
layout: divider
n: 2
---

# Agree first

How can two people start on the same day?

<!--
Bridge from section 1: small pieces only help if people can work on them at the same time. Ask what the screen developer usually waits for.
-->

---
sec: Agree first
lv: c
foot: The port is shortened.
---

# A contract is what two sides build against

<div class="cols three">
<div class="tile">
<Pic name="contract1" />

```http
GET /v1/parcels
  ?state=delivered
  &outcome=late

"outcome": "late"
"hours_late": 10.08
```

</div>
<div v-click class="tile">
<Pic name="contract2" />

```yaml
message_id:
type:
occurred_at:
source:
payload:
```

</div>
<div v-click class="tile">
<Pic name="contract3" />

```go
ParcelRepository
  UpsertCreated(parcel)
  Get(barcode)
```

</div>
</div>

<!--
**Key point:** write down the exact shape of what crosses the line, before anyone codes on either side.

- HTTP: the request, and every field of the answer
- [click] Message: our own shape, whatever the sender uses
- [click] Port: the operations we need, not how they are done
- Ask: what is missing if two people still have to talk about the field names?

**Next:** which lines are there?
-->

---
sec: Agree first
lv: p
foot: 'Layers after Toby Clemson, [Testing Strategies in a Microservice Architecture](https://martinfowler.com/articles/microservice-testing/)'
---

# Each layer has one job and knows only contracts

<v-clicks tables="1">

| Layer | Its job | Must not |
|---|---|---|
| **Controller** | Takes the request | Hold a rule |
| **Service** | Runs the steps | Know the database |
| **Domain** | Holds the rules | Read the clock |
| **Gateway** | Talks to outside systems | Let their names in |
| **Repository** | Saves and finds | Decide anything |

</v-clicks>

<!--
**Key point:** the right column matters more than the middle one.

- For each row, ask what goes wrong when the layer breaks its “must not”
- Domain: no clock, no network, no file. That is why a test can set the time to Friday 00:00:00
- Gateway: “their names” are the field names of the other system
- A test for the whole table: could two people build two neighbouring layers on the same day without talking?

**Next:** watch our parcel go through all five.
-->

---
sec: Agree first
lv: p
foot: Shortened. In step 6 the service reads the saved parcel through the repository again.
---

# Follow one scan through the layers

<Pic name="scan" />

<Walk>

1. The scan arrives: delivered, Friday 10:05
2. The gateway passes it on in **our** shape. Their field names stop here
3. The service asks for the parcel and gets its deadline
4. The domain answers one question. It reads no clock and no database
5. The service has the outcome saved as **late**
6. The screen asks for late parcels and shows 10.08 hours

</Walk>

<!--
**Key point:** each arrow is a contract, so each box can be built and tested alone.

- Let the parcel move, then read the line under the picture
- At step 4 stop and ask: what does the domain need to know? Two times, nothing else
- At step 6: the screen does not calculate. It shows what the service decided

**Next:** what does this mean for who waits for whom?
-->

---
sec: Agree first
lv: p
routeAlias: gate
---

# The contract is the only gate

<Pic name="gate" />

<!--
**Key point:** when lane a is done, b, d, e and f start on the same day.

- Click through and count how many people can work at once
- The service does not wait for the database. It uses a stand-in until h
- So review lane a the hardest. A mistake there is copied into every other lane

**Next:** how can the screen be finished when there is no backend?
-->

---
sec: Agree first
lv: d
---

# Test against a fake, then run the same tests for real

<Pic name="fake" />

<!--
**Key point:** the tests do not change. Only their target does.

- The fake API is made from the contract, so the screen can be finished first
- Later the same tests run on the real service
- If they pass on both, the two sides agreed for real

**Next:** and if they do not?
-->

---
layout: ask
---

# The fake passes, the real one fails. Now what?

<div class="answers">
<div v-click class="is-ok"><b>Yes</b>Fix the service</div>
<div v-click class="is-ok"><b>Yes</b>Change the contract in lane a, where everyone sees it</div>
<div v-click class="is-err"><b>Never</b>Edit the test until it turns green</div>
</div>

<!--
**Key point:** a failing test here is good news. It found a disagreement.

- Give them a minute in pairs before the first click
- [click] Most often the service is wrong
- [click] Sometimes the contract was wrong. Then change it in the open, so the other lanes hear about it
- [click] The test is the agreement. Editing it quietly breaks the agreement

**Next:** where does the right answer in that test come from?
-->

---
layout: divider
n: 3
---

# Data before code

How do you know the code is right?

<!--
A common answer is “the tests are green”. Ask: who told the test what green means?
-->

---
sec: Data before code
lv: c
foot: The line is not to scale.
---

# Know the right answer before the code runs

<Pic name="sum" />

<p v-click class="formula">10 + 5/60 + 1/3600 = 10.0836 → 10.08 hours late</p>

<!--
**Key point:** a person works out the answer from the rule, on paper.

- Build it up piece by piece: one second, ten hours, five minutes
- [click:3] Now everyone has 10.08 before any code exists
- This matters even more when an AI writes the code. You can check its answer because you had yours first

**Next:** what happens when you skip this step?
-->

---
sec: Data before code
class: bigcode
lv: c
foot: The 10.09 is an invented wrong answer.
---

# A copied answer proves nothing

````md magic-move
```ts
// ran the code, copied what it printed
const got = hoursLate(parcel)   // 10.09

expect(got).toBe(10.09)         // green, and wrong
```
```ts
// worked out by hand: 10 + 5/60 + 1/3600
const got = hoursLate(parcel)   // 10.09

expect(got).toBe(10.08)         // red: the code is wrong
```
```ts
// worked out by hand: 10 + 5/60 + 1/3600
const got = hoursLate(parcel)   // 10.08, after the fix

expect(got).toBe(10.08)         // green, and right
```
````

<!--
**Key point:** a copied value only says that the code does what it does.

- First version: always green, even when the code is wrong
- [click] Same code, but the expected value comes from the rule. Now the test can say no
- [click] We fix the code, never the 10.08
- Ask: how would you spot a copied value in a review? No sum next to it

**Next:** one good data set is worth using more than once.
-->

---
sec: Data before code
lv: p
foot: 'An empty cell takes no part in that test. SC-06 has no rule lane: the deadline rule is tested in SC-02.'
---

# One data set runs at every test level

<Pic name="levels" />

<!--
**Key point:** if each level invents its own data, every test can be green while the path is broken.

- This is TD-SC-06-2, the parcel from our opening question: one second late
- Follow it down the table, from one class to the whole screen
- The Thai text on the last row means “less than 1 hour late”
- “Stand-in” means a small replacement that we control
- “Real” means the real program or the real database. The data inside it is made by us, at every level

**Next:** which values deserve to be a data set?
-->

---
sec: Data before code
lv: d
routeAlias: ep
foot: Each side of the limit belongs to the scenario whose path it walks. Not to scale.
---

# Pick test data where the answer can change

<Pic name="limits" />

<!--
**Key point:** one value from each group, the value on the limit, and the smallest step past it.

- Groups have a name: equivalence partitioning, EP. The rule treats every value in a group the same way
- Limits have a name: boundary value analysis, BVA. Bugs like < written for <= hide here
- Our smallest step is one second, because that is how exact the deadline is

**Next:** your turn.
-->

---
sec: Data before code
lv: d
---

# Your turn: choose four delivery times

<LateLab />

<!--
**Key point:** four values are enough. The fifth proves nothing new.

- Ask someone to call out times. Move the slider, use the −1 s and +1 s buttons, then “Pick this time”
- The boxes turn green when a kind of value is covered
- Pick a second “normal late” value on purpose and read the message
- The slider does not use up any click. Press the arrow key when you are done

**Next:** some rules depend on what happened before, not on a value.
-->

---
sec: Data before code
lv: d
routeAlias: st
---

# Draw the states a parcel can be in

<Pic name="states" />

<!--
**Key point:** the same event can mean different things in different states.

- Name the states first, then the events between them
- Watch the repeated scan: the parcel stays where it is
- There are two ends, and each is its own scenario

**Next:** a drawing shows what we thought of. A table shows what we did not.
-->

---
sec: Data before code
lv: d
foot: The technique is called state transition testing. The lifecycle is shortened.
---

# Then ask what each event does

<Pic name="events" />

<p v-click class="say">The cells you <b>cannot</b> fill are the useful ones.</p>

<!--
**Key point:** every empty cell is a question you found before the code did.

- Fill the easy cells together
- “Delivery scan on a parcel that was never accepted”: what should happen? We do not know yet, so it says “to decide”
- [click:3] It became a question for scenario SC-12, not a surprise in production

**Next:** does this care about limits ever pay off? It did for us.
-->

---
sec: Data before code
lv: d
foot: The gap at 1.3 is drawn wider than it is.
---

# A boundary value found a bug in our own prototype

<Pic name="bug" />

<p class="say">The rule: “watch” from <b>1.3 times</b> the national rate.</p>

<!--
**Key point:** only the value exactly on the limit, worked out by hand, shows the bug.

- By hand: 13 problems in 10,000 parcels is 0.0013. The national rate, 1,000 in 1,000,000, is 0.001. That is exactly 1.3, so “watch”
- The prototype said “normal”
- With 12 or 14 problems both answers agree, so a comfortable value would have missed it
- This was our own code. We found it while writing its test data

**Next:** why did the prototype get it wrong?
-->

---
sec: Data before code
class: bigcode
lv: d
---

# Computers round, so compare whole numbers

````md magic-move
```js
const rate     = 13 / 10_000
const national = 1_000 / 1_000_000

rate / national           // 1.2999999999999998
rate / national >= 1.3    // false: “normal”
```
```js
// the same rule, multiplied out: no division, no rounding
13 * 1_000_000 * 10       // 130000000
13 * 10_000 * 1_000       // 130000000

13 * 1_000_000 * 10
  >= 13 * 10_000 * 1_000  // true: “watch”
```
````

<!--
**Key point:** the rule was right. The arithmetic was not.

- Anyone can try the first version in a browser console
- [click] Multiply both sides until nothing is divided. Whole numbers do not round
- The lesson is not “know floating point”. It is “test the value on the limit”

**Next:** we know which values. What do we call them?
-->

---
sec: Data before code
lv: d
---

# A test parcel you can spot in a second

<Pic name="barcode" />

<div style="margin-top:50px"><Pic name="clean" /></div>

<!--
**Key point:** the name says it is not real, and says which test it belongs to.

- Read it left to right: not real, scenario 06, data set 02, parcel 01
- Because the start is always the same, one delete by prefix removes your rows and nobody else’s
- Two people can test at the same time on the same database

**Next:** four rules that follow from this.
-->

---
sec: Data before code
lv: d
---

# Four rules for test data

<div class="cols two roomy">
<div v-click class="tile"><h3>Bring your own</h3><p>Rely on no other test</p></div>
<div v-click class="tile"><h3>Clean up after</h3><p>Delete by prefix</p></div>
<div v-click class="tile"><h3>Fix the time</h3><p>The test sets the clock</p></div>
<div v-click class="tile"><h3>Never copy real data</h3><p>Not one barcode</p></div>
</div>

<!--
**Key point:** a test that breaks the first three fails on some days and passes on others. Breaking the fourth harms a real person.

- [click] A test that needs another test cannot run alone
- [click] Leftovers make tomorrow’s test fail
- [click] A test that uses today’s time breaks on another day. Ours sets Friday 00:00:00
- [click] No barcode, name, phone or address, even “just for a quick test”. No exceptions

**Next:** so what do we use instead?
-->

---
sec: Data before code
lv: d
---

# Synthetic data: real in everything except identity

<table class="synth">
<thead><tr><th></th><th>In our test parcel</th><th></th></tr></thead>
<tbody>
<tr v-click><td><b>Codes</b></td><td><code>10 → 20 → 30 → 40 → 50</code></td><td><span class="mark ok">like the real feed</span></td></tr>
<tr v-click><td><b>Times and places</b></td><td>Tue 09:10, postcode 10510 → 50000</td><td><span class="mark ok">like the real feed</span></td></tr>
<tr v-click><td><b>Mess</b></td><td>the same scan twice, one scan late</td><td><span class="mark ok">like the real feed</span></td></tr>
<tr v-click><td><b>Identity</b></td><td><code>TEST060101TH</code></td><td><span class="mark alt">plainly fake</span></td></tr>
</tbody>
</table>

<!--
**Key point:** we make every record ourselves. It looks real, but it belongs to nobody.

- Ask first: if we may not copy real data, where does realistic test data come from? A popular answer is “copy it and hide the names”. That is still a real person’s parcel
- [click] Only codes that exist, in an order that can happen
- [click] Postcodes are public. Times are ones that can happen
- [click] Real feeds are untidy. Tidy test data hides bugs
- [click] The one thing that must look fake is who it belongs to

**Next:** how do we make it?
-->

---
sec: Data before code
lv: d
---

# Make synthetic data in four steps

<div class="cols two roomy">
<div v-click class="tile"><h3><i>1</i>Learn the shape</h3><p>From documents, codes and totals. Never from one person’s row</p></div>
<div v-click class="tile"><h3><i>2</i>Make it</h3><p>By hand, or with code that gives the same data every time</p></div>
<div v-click class="tile"><h3><i>3</i>Check it</h3><p>The format is right, and nothing real is inside</p></div>
<div v-click class="tile"><h3><i>4</i>Keep it with the code</h3><p>In git. Set up before the test, deleted after</p></div>
</div>

<!--
**Key point:** these are ordinary test data management steps. Without them, everybody types their own “abc123”.

- [click] Profiling: we study the format and the totals, not a parcel
- [click] A few rows by hand for a scenario. For a load test, a generator with a fixed random seed
- [click] The same format rules as a real message, and a search for real-looking barcodes
- [click] When the carrier changes its format, the data changes in the same pull request
- Hiding names in a copy of production is also a known technique. We do not use it: the parcel is still a real person’s, and it rarely has the value on the limit

**Next:** so far we knew the answers. What if we do not?
-->

---
layout: divider
n: 4
---

# Say what you don’t know

Who decided that?

<!--
Tell a short story from your own work about a guess that everybody later treated as a decision. If you have none, ask the room for one.
-->

---
sec: Say what you don’t know
lv: c
---

# A guess looks like a decision unless you mark it

<v-clicks tables="1">

| Label | It means |
|---|---|
| <span class="mark ok">decided</span> | We know who, and when |
| <span class="mark nav">proposed</span> | The design suggests it |
| <span class="mark alt">to confirm</span> | Somebody else must answer |
| <span class="mark err">assumption</span> | We use it, nobody checked it |

</v-clicks>

<!--
**Key point:** whoever reads your issue next cannot ask what you were thinking.

- [click] Decided: only with a name and a date
- [click] Proposed: anyone may still argue
- [click] To confirm: write who has to answer
- [click] Assumption: the dangerous one, because we already build on it
- For a fact, say where it comes from: read from code, measured on a date, or read in the documentation

**Next:** four sentences from our own design. You label them.
-->

---
sec: Say what you don’t know
lv: d
foot: From a real design. The name is changed.
---

# Your turn: which label does each one need?

<table class="quiz">
<tbody>
<tr><td>“Live data goes in PostgreSQL. Mali, 15 December 2026.”</td><td><span v-click class="mark ok">decided</span></td></tr>
<tr><td>“The screen will be under a minute behind.” Nobody has measured it.</td><td><span v-click class="mark err">assumption</span></td></tr>
<tr><td>“How are SLA days counted?” Only the carrier knows.</td><td><span v-click class="mark alt">to confirm</span></td></tr>
<tr><td>“A daily job could copy the history totals.”</td><td><span v-click class="mark nav">proposed</span></td></tr>
</tbody>
</table>

<!--
**Key point:** the label takes five seconds. Finding out later that it was a guess takes days.

- One minute in pairs for all four, then take answers one by one
- [click] A name and a date. That is all it needs
- [click] It sounds like a promise. We already build on it, and no one has checked
- [click] We cannot answer this ourselves, so write who has to
- [click] “Could” is the clue: a good idea that is still open

**Next:** does an open question stop the work?
-->

---
sec: Say what you don’t know
lv: p
foot: Lane h waited too, through the lanes before it.
---

# An open decision blocks as little as possible

<Pic name="open" />

<!--
**Key point:** ask what truly waits. It is usually less than you think.

- For a while we did not know the programming language
- Fields and test data are the same in any language, so contract, fake API and screen did not wait
- Go was chosen on 16 December, with the reasons written down. Nobody has to ask again next year
- Write the decision issue on the day you find the question: the options, a recommendation, and who answers

**Next:** a good place for a break. After it: what makes all of this work in practice.
-->

---
layout: divider
n: 5
---

# Behind the scenes

What keeps a small plan honest?

<!--
Session 2 starts here. Open with a recall: ask three people for one idea each from the first session. Nothing in this section is our invention.
-->

---
sec: Behind the scenes
foot: Many of these come from Extreme Programming, on the next slide.
---

# The plan rests on practices older than our skill

<Pic name="loop" />

<!--
**Key point:** each practice makes the next one possible.

- Small work can be tested first
- Tested work can be joined every day
- Joined work can be released and watched
- What we learn there changes how we cut the next piece
- The slide numbers in the boxes help you find a topic again later

**Next:** where most of these come from.
-->

---
sec: Behind the scenes
lv: c
foot: Extreme Programming comes from Kent Beck. The times show the order of size and are not measured.
---

# Extreme Programming: find out sooner

<Pic name="xp" />

<!--
**Key point:** every practice is a way to hear about a mistake earlier.

- Go from left to right: seconds, minutes, a day, weeks
- Ask: which loop do you have today? Which is the shortest one that would have caught your last bug?
- We do not take the whole bundle. We use a practice because it shows mistakes sooner, not because it is on a list
- Try pairing for the parts that are hard to get right: a contract, or a rule with sums

**Next:** the first practice, cutting.
-->

---
sec: Behind the scenes
lv: d
routeAlias: wbs
foot: The first slice has more scenarios than the four drawn here.
---

# Break the work down until one person can finish it

<Pic name="breakdown" />

<!--
**Key point:** this answers the question from section 1. Stop cutting when one person can finish it alone, and its “Done when” can be checked without asking you.

- Path first, layer second
- After every scenario there is something to show. After “all the tables” there is nothing to show
- The last column is the smallest step of all: one test

**Next:** we have many small pieces. How many should be open at once?
-->

---
sec: Behind the scenes
lv: p
routeAlias: flow
foot: 'An invented example: each step takes one day, and each step has its own person.'
---

# One-piece flow: finish one before you start many

<Pic name="flow" />

<p v-click.hide="2" class="say"><b>Guess first:</b> on which day does something really work?</p>

<!--
**Key point:** the total work is the same. What changes is the day you learn something.

- Everyone writes down a day before the second click. Four scenarios, three steps each, one day per step
- In batches the first real result is on day 9. One at a time, on day 3
- If we misread the contract, we fix one scenario, not four
- Your lane is blocked? Help someone finish theirs before you open something new
- Working side by side is still fine, inside one scenario, on its lanes

**Next:** and the very first piece?
-->

---
sec: Behind the scenes
lv: d
routeAlias: skeleton
foot: The term is Alistair Cockburn’s. Ours is SC-01.
---

# Walking skeleton: connect everything while it is tiny

<Pic name="skeleton" />

<!--
**Key point:** almost no function, and all the connections.

- It registers a tracking number and reads it back. No deadline and no rule yet
- Sign-in, network, database and pipeline problems show up while there is little code to search
- We keep it. A spike is different: you learn from it and throw it away

**Next:** the skeleton walks. Now the rules, and how to say them.
-->

---
sec: Behind the scenes
class: bigcode
lv: d
routeAlias: sbe
foot: The same data sets as in section 3.
---

# Specification by example: say it with real values

````md magic-move
```text
A parcel is late when it is delivered after its deadline.
```
```text
Deadline: Thu 23:59:59

delivered         outcome     hours
Wed 15:20:00      on time
Thu 23:59:59      on time
Fri 00:00:00      late         0.0
Fri 10:05:00      late        10.08
```
```gherkin
Given the deadline is      Thu 23:59:59
When  it is delivered      Fri 00:00:00
Then  the outcome is       late
And   the hours are        0.0
```
````

<!--
**Key point:** the sentence leaves questions open. The examples answer them.

- The sentence alone: exactly on the deadline? By one second?
- [click] Four examples and nobody has to guess
- [click] One example becomes the acceptance criterion, and then the test
- One example does four jobs: it explains the rule, it is the acceptance criterion, it is the data set, and it becomes the test

**Next:** a quick check.
-->

---
layout: ask
---

# Which one can you check?

<div class="answers" style="grid-template-columns:1fr 1fr">
<div v-click class="is-err"><b>Cannot be checked</b>“Late parcels are shown correctly”</div>
<div v-click class="is-ok"><b>Can be checked</b>“Delivered Friday 00:00:00: late, 0.0 hours”</div>
</div>

<!--
**Key point:** a good criterion can be checked by someone who does not read code.

- [click] Who decides what “correctly” means?
- [click] Anyone can check this one
- Ask everyone to rewrite one line from their own current task

**Next:** from an example to a test to code.
-->

---
layout: split
sec: Behind the scenes
lv: d
routeAlias: tdd
foot: Go code written for this slide, not taken from the project.
---

# Test first: red, green, tidy

<v-switch>
<template #0><p class="mark err">FAIL: got "on_time"</p></template>
<template #1><p class="mark ok">PASS</p></template>
<template #2><p class="mark ok">PASS, and easier to read</p></template>
</v-switch>

::right::

````md magic-move {at:1}
```go
// the test: delivered Fri 00:00:00
got := Outcome(at, due)
want := "late"

// the code
func Outcome(at, due time.Time) string {
	return "on_time"
}
```
```go
// the test: delivered Fri 00:00:00
got := Outcome(at, due)
want := "late"

// the code
func Outcome(at, due time.Time) string {
	if at.After(due) {
		return "late"
	}
	return "on_time"
}
```
```go
// the test: delivered Fri 00:00:00
got := Outcome(at, due)
want := Late

// the code
func Outcome(at, due time.Time) string {
	if at.After(due) {
		return Late
	}
	return OnTime
}
```
````

<!--
**Key point:** a test that has never failed may be testing nothing.

- Red: write the example as a test and see it fail
- [click] Green: the simplest code that passes. Green tells you when to stop
- [click] Tidy: better names, no copies, no new behaviour. Still green, so nothing broke
- Writing the test first makes you decide how the code is used before how it works

**Next:** the same idea of a contract, now between two classes.
-->

---
sec: Behind the scenes
lv: p
routeAlias: iface
foot: Shortened.
---

# An interface is a contract between two classes

<Pic name="iface" />

<!--
**Key point:** contract, so loose coupling, so parallel work. In that order.

- Top row: the service is tied to the database. No database, no test, and you wait
- Bottom row: both sides know only the interface
- You test the service on Monday with the stand-in. Your teammate builds the real one, also on Monday
- The stand-in is honest only because the same tests also run on the real one

**Next:** what does that look like in code?
-->

---
sec: Behind the scenes
lv: p
foot: Go code written for this slide, not taken from the project.
---

# Three lines set the service free

````md magic-move
```go
type Intake struct {
	db *sql.DB
}

func (i Intake) Delivered(p Parcel) error {
	_, err := i.db.Exec(updateParcel, p.Barcode, p.Outcome)
	return err
}
```
```go
type ParcelRepository interface {
	Save(p Parcel) error
}

type Intake struct {
	repo ParcelRepository
}

func (i Intake) Delivered(p Parcel) error {
	return i.repo.Save(p)
}
```
```go
type ParcelRepository interface {
	Save(p Parcel) error
}

Intake{repo: NewMemoryRepository()}       // your test, on Monday
Intake{repo: NewPostgresRepository(db)}   // the real run, later
```
````

<!--
**Key point:** the service says what it needs, not who does it.

- First version: to test one rule you need a running PostgreSQL
- [click] Three lines of interface. The service no longer knows about SQL
- [click] The same service with two different repositories
- Ask: which lane does the interface belong to? Lane a, because both sides need it

**Next:** with stand-ins we can choose how big a test is.
-->

---
sec: Behind the scenes
lv: c
routeAlias: micro
foot: 'After Toby Clemson, [Testing Strategies in a Microservice Architecture](https://martinfowler.com/articles/microservice-testing/). Shortened.'
---

# Five kinds of test for one service

<div class="cols three">
<div class="tile"><h3><i>1</i>Unit</h3><Pic name="kind1" /></div>
<div v-click class="tile"><h3><i>2</i>Integration</h3><Pic name="kind2" /></div>
<div v-click class="tile"><h3><i>3</i>Component</h3><Pic name="kind3" /></div>
<div v-click class="tile"><h3><i>4</i>Contract</h3><Pic name="kind4" /></div>
<div v-click class="tile"><h3><i>5</i>End-to-end</h3><Pic name="kind5" /></div>
<div v-click class="tile"><h3>Which one?</h3><p>The smallest one that can catch the mistake</p></div>
</div>

<!--
**Key point:** navy is real, amber is a stand-in, grey is not used.

- One rule or one service. What it calls is a stand-in
- [click] Can our code really talk to the database and to other systems?
- [click] The whole service on its own: a scan goes in, an answer comes out
- [click] Do the fake API and the real service give the same answer?
- [click] The real screen on the real service. Keep only a few
- [click] Remember this rule. You need it in two slides

**Next:** how many of each?
-->

---
sec: Behind the scenes
lv: p
routeAlias: pyramid
foot: The pyramid is Mike Cohn’s.
---

# The test pyramid: many small tests, few big ones

<Pic name="pyramid" />

<!--
**Key point:** put each check as low as it can go.

- Someone will ask: but one data set runs at every level? Yes. A scenario has only a few data sets, and they climb all the way. The many odd cases stay at the bottom
- Upside down is a warning: the build is slow, tests fail for no clear reason, and people stop believing red

**Next:** three mistakes. You choose the test.
-->

---
layout: ask
---

# Which is the smallest test that catches it?

<div class="answers quiz">
<div><p>“13 problems in 10,000” counts as normal</p><b v-click>Unit: one rule</b></div>
<div><p>The search leaves out Friday’s parcels</p><b v-click>Integration: our query on a real database</b></div>
<div><p>The fake says <code>hours_late</code>, the real one says <code>late_hours</code></p><b v-click>Contract: both must match</b></div>
</div>

<!--
**Key point:** ask “what is the least I must run to see this mistake?”

- One minute in pairs. Then ask for a show of hands before each click
- [click] The 1.3 bug from the first session. No database and no screen needed
- [click] The rule is right, the query is wrong. Only a real database shows it
- [click] Each side passes its own tests. Only a test of both against one contract shows it
- Someone says “end-to-end finds all three”? True. It is also the slowest, and it does not tell you where to look

**Next:** who runs all these tests, and when?
-->

---
sec: Behind the scenes
lv: d
routeAlias: ci
foot: 'Proposed, to agree at the kickoff: the one command and joining every day. CI after Martin Fowler.'
---

# Test yourself, then join the team’s code

<Pic name="ci" />

<!--
**Key point:** CI should confirm what you already know.

- If only CI can run the tests, every mistake costs you a push and a wait
- Continuous integration is a habit, not a server: join the shared code at least once a day
- A branch that lives for two weeks is not CI, even when it is green
- Red comes first: fix it or undo it before any new work
- Be honest: the one command and joining every day are **proposed**. We agree on them at the kickoff

**Next:** how long may this take?
-->

---
sec: Behind the scenes
lv: p
routeAlias: ten
foot: 'Example minutes: our pipeline is not built yet. Ten minutes is XP’s guideline; for us it is proposed.'
---

# Keep the build under ten minutes

<Pic name="ten" />

<!--
**Key point:** ten minutes is how long you can wait and still be thinking about the change.

- After half an hour you have started something else, and people push less often
- The same stages, side by side: 22 minutes become 7 in this example
- Too slow? In this order: run stages side by side, move checks down the pyramid, delete the big tests that tell you least, move the slowest ones to a later run
- The minutes are invented. The ten-minute rule is **proposed** for us

**Next:** we built it once. Where does it run?
-->

---
sec: Behind the scenes
lv: p
routeAlias: factors
foot: 'All twelve: [12factor.net](https://12factor.net).'
---

# Twelve factors: one build that runs anywhere

<Pic name="factors" />

<p class="say">What we tested is what runs, everywhere.</p>

<!--
**Key point:** what you tested is what runs in production.

- One image per commit, then the same one on your laptop, in CI, in test, on our servers and at the customer
- The customer matters here: the system may run on their machines, where we cannot change a file by hand
- Ask: what would break if we built it again for production?

**Next:** six of the twelve show up in your own lane.
-->

---
sec: Behind the scenes
lv: d
---

# Six factors you will meet in your lane

<div class="cols three roomy">
<div v-click class="tile"><h3><i>III</i>Config</h3><p>From the environment, not the code</p></div>
<div v-click class="tile"><h3><i>V</i>Build, release, run</h3><p>Build once</p></div>
<div v-click class="tile"><h3><i>X</i>Dev/prod parity</h3><p>Same database everywhere</p></div>
<div v-click class="tile"><h3><i>II</i>Dependencies</h3><p>Versions pinned in a file</p></div>
<div v-click class="tile"><h3><i>VI</i>Processes</h3><p>Keep nothing in memory</p></div>
<div v-click class="tile"><h3><i>XI</i>Logs</h3><p>No personal data</p></div>
</div>

<!--
**Key point:** a lane that breaks one of these is not done.

- For each one, ask what goes wrong without it
- Config: addresses and passwords. A password in the code is in the history for ever
- Same database: test on PostgreSQL if production uses it
- Logs: one JSON line per event
- Processes: keep nothing between two requests. The app can restart at any time, also in the middle of the night
- The other six are mostly set up once, by whoever builds the skeleton

**Next:** it runs. How do we know it still works?
-->

---
sec: Behind the scenes
lv: d
routeAlias: watch
foot: Invented curves and values.
---

# Watch it from the first release

<Pic name="watch" />

<!--
**Key point:** the worst failure has no error message. The scans just stop.

- Left: the service is up and the screen looks fine, but nothing new arrives
- Right: we measure the age of the newest scan, and somebody gets a message
- The first release is when we know the least about the system, so that is when we need this most

**Next:** three kinds of signal.
-->

---
sec: Behind the scenes
lv: d
foot: Invented values.
---

# Metrics say something is wrong, traces where, logs why

<div class="cols three roomy">
<div v-click class="tile"><h3>Metrics</h3>

```text
feed_lag_minutes 42
```

</div>
<div v-click class="tile"><h3>Traces</h3>

```text
trace_id 7f3a…
```

</div>
<div v-click class="tile"><h3>Logs</h3>

```text
{"trace_id":"7f3a…"}
```

</div>
</div>

<!--
**Key point:** you need all three. One of them alone leaves you guessing.

- [click] Numbers and alerts
- [click] One request, layer by layer
- [click] What happened, line by line. The same trace number connects it to the request
- In our plan, even the empty service already sends all three

**Next:** your own work, at two in the morning.
-->

---
layout: ask
---

# It stops at 2 a.m. What will tell us?

Think of something you built. Write down one signal.

<p v-click><strong>For our feed:</strong> the newest scan is 42 minutes old, so somebody gets a message.</p>

<!--
**Key point:** ask this for every lane, and add the signal in the same lane.

- One minute, alone, in writing. Then let two or three people read theirs
- “A user will call us” is the honest answer for most first projects. Say that it is normal, and that we can do better
- [click] A number, a limit, and a person who hears about it. The 42 is an example value
- Never put personal data in a signal

**Next:** all of this works well with a few hundred tests. And later?
-->

---
layout: divider
n: 6
---

# Looking ahead

What happens at ten thousand tests?

<!--
Say clearly that this section is a **forecast**. Our example system has no tests yet, and we have not done this at that size ourselves. We read what others wrote, so that we make choices today that do not hurt later.
-->

---
sec: Looking ahead
lv: f
foot: 'Example values: 0.1 second a test, and one run in a thousand fails for no reason.'
---

# One day we may have ten thousand tests

<Pic name="many" />

<!--
**Key point:** two things grow, not one: the time, and the number of false alarms.

- At 10,000 tests, one after another: 17 minutes, already over our ten
- Ten tests fail for no reason in every run, so nobody believes red any more
- And most of the run is wasted, because your small change cannot break most of them
- The values are examples. Change the 0.1 second and the story stays the same

**Next:** so run only what your change can reach.
-->

---
sec: Looking ahead
lv: f
foot: Tried on 24 December 2026 with Go 1.24, on a tiny project shaped like ours. In row 3 the repository tests never use the rule.
---

# Run only the tests your change can reach

<Pic name="reach" />

<!--
**Key point:** loose coupling pays again. It decides how many tests you may skip.

- Before each row, let the group guess which boxes run
- Row 1: the service tests are skipped, because the service knows only the interface. Tied together, they would run every time
- Row 3: a rule sits at the bottom, so a change there reaches the most
- The last column runs almost always. That is why we keep big tests few

**Next:** Go already does this today.
-->

---
sec: Looking ahead
class: bigcode
lv: f
foot: Real output from the same small project. The first run was made with an empty test cache.
---

# Go already remembers what did not change

````md magic-move
```text
# the first run
$ go test ./...

ok   domain       0.616s
ok   repository   1.105s
ok   service      1.517s
ok   wiring       1.921s
```
```text
# after a change in the repository
$ go test ./...

ok   domain       (cached)
ok   repository   0.425s
ok   service      (cached)
ok   wiring       0.852s
```
```text
# after a change in the README
$ go test ./...

ok   domain       (cached)
ok   repository   (cached)
ok   service      (cached)
ok   wiring       (cached)
```
````

<!--
**Key point:** we get the first step for free, if we keep the parts separate.

- [click] The repository changed: its own tests and the whole service run, the rest is remembered
- [click] A document changed: nothing runs
- What it cannot see: it watches code, files and settings, but not a database or another service. For those tests we must choose ourselves

**Next:** so each level needs its own way to choose.
-->

---
sec: Looking ahead
lv: f
foot: Suggestions, not decided. One more reason to name every test after its scenario.
---

# Each test level needs its own way to choose

<v-clicks tables="1">

| Level | How we could choose |
|---|---|
| **Unit** | Go’s test cache |
| **Integration** | Our own list of files |
| **Component** | A map from scenario to files |
| **API flow** | The same map |
| **Screen** | Playwright `--only-changed` |

</v-clicks>

<!--
**Key point:** not sure? Run everything.

- Unit: when the package or one it uses changes. Integration: a query, a table or the database version. Component: code this scenario walks through. API flow: the contract, or a scenario in the flow. Screen: the page or a part of it, then the full set
- Some changes reach everywhere: the contract, a settings file, a new library version. Then run all of it
- Keep the safety net: a pull request runs the chosen tests, the shared code still gets the full run, after the merge or at night
- The map is recorded while the tests run: which files did this scenario touch?

**Next:** which of these do we need now? None.
-->

---
sec: Looking ahead
lv: f
foot: 'A forecast, not a plan. [Google](https://abseil.io/resources/swe-book/html/ch23.html) · [Shopify](https://shopify.engineering/spark-joy-by-running-fewer-tests) · [Stripe](https://stripe.dev/blog/selective-test-execution-at-stripe-fast-ci-for-a-50m-line-ruby-monorepo) · [Meta](https://engineering.fb.com/2018/11/21/developer-tools/predictive-test-selection/)'
---

# Climb one step only when it hurts

<v-clicks tables="1">

| Step | Climb when |
|---|---|
| **0 Good habits** | <span class="mark ok">now</span> |
| **1 Run side by side** | <span class="mark alt">build over 10 minutes</span> |
| **2 Skip the unchanged** | <span class="mark alt">still over 10 minutes</span> |
| **3 Record what each test touches** | <span class="mark alt">tens of thousands of tests</span> |
| **4 Predict** | <span class="mark nav">probably never for us</span> |

</v-clicks>

<!--
**Key point:** every step costs work to build and to look after. Do not pay before it hurts.

- Who does it: Google keeps a map of what depends on what (step 2). Shopify runs about 60% of its tests and Stripe about 5% (step 3). Meta uses a model trained on past failures (step 4)
- Shopify had 150,000 tests when they did this, Stripe 1.2 million. These are each company’s own numbers
- We are on step 0
- Ask: what is the signal for step 1? The build is over ten minutes, and it stays there

**Next:** choosing has a price.
-->

---
layout: split
sec: Looking ahead
lv: f
foot: 'Shopify’s own numbers, two months in 2020: [Spark Joy by Running Fewer Tests](https://shopify.engineering/spark-joy-by-running-fewer-tests)'
---

# Choosing can miss something

So keep the full run as a safety net.

::right::

<div class="cols" style="grid-template-columns:auto auto;gap:50px">
<div><div class="big">8,360</div><p>merges with chosen tests</p></div>
<div v-click><div class="big" style="color:var(--err)">5</div><p>failing tests slipped through</p></div>
</div>

<!--
**Key point:** skipping tests is a trade, and Shopify says so openly.

- [click] Five in two months. Their full run after each deploy is there to catch these
- Without the full run, nobody would even know the number
- Ask: would we accept five? It depends on what they break

**Next:** what can you do today for that day?
-->

---
sec: Looking ahead
lv: f
---

# Three habits today make that day cheap

<div class="list">
<div v-click><b>Name it.</b> Scenario number in every test.</div>
<div v-click><b>Never sleep.</b> Wait for the event, not two seconds.</div>
<div v-click><b>No false alarms.</b> Repair or remove, this week.</div>
</div>

<!--
**Key point:** these cost nothing now and are very hard to add to ten thousand tests.

- [click] The number is what a later tool uses to find the right tests
- [click] A fixed wait is slow on a good day and too short on a bad one
- [click] A test that fails for no reason. One false alarm teaches people to ignore the next real one

**Next:** back to today. What do you do on Monday?
-->

---
layout: divider
n: 7
---

# Use it

What do you do on Monday?

<!--
From here on it is about their own work. Keep at least half an hour for the exercise. If time is short, skip slides in section 6, not here.
-->

---
sec: Use it
foot: 'The skill: [scenario-detail-design](https://github.com/myorder-intelligence/scenario-detail-design)'
---

# The skill does the typing. The thinking is still yours.

<div class="cols two">
<div class="tile list" style="font-size:25px"><h3>The skill and its script</h3>
<div>Draft every issue</div>
<div>Copy the test data</div>
<div>Find what is missing</div>
</div>
<div v-click class="tile list" style="font-size:25px;border:2px solid var(--navy)"><h3>You</h3>
<div>Is the <b>rule</b> right?</div>
<div>Is a path missing?</div>
<div>Are the sums right?</div>
</div>
</div>

<!--
**Key point:** a passing check means the plan is complete and consistent. It does not mean the plan is right.

- “Missing” means a lane with no “Done when”, or two issues that wait for each other
- The skill reads what exists, asks about choices, drafts, checks, and shows a preview. Then it stops
- [click] A person says yes, after redoing the sums and reading two issues as a newcomer would. That is the step this course prepares you for
- The script cannot know that 1.3 was the wrong limit

**Next:** your first lane.
-->

---
sec: Use it
lv: d
foot: 'The branch rule is proposed. Still to agree: what to do when a lane takes longer than a day.'
---

# Your first lane, step by step

<div class="cols three">
<div class="tile"><h3><i>1</i>Pick one that is free</h3><Pic name="lane1" /></div>
<div v-click class="tile"><h3><i>2</i>Read the path first</h3><Pic name="lane2" /></div>
<div v-click class="tile"><h3><i>3</i>Write the tests</h3><Pic name="lane3" /></div>
<div v-click class="tile"><h3><i>4</i>Write the code</h3><Pic name="lane4" /></div>
<div v-click class="tile"><h3><i>5</i>Contract wrong? Say so</h3><Pic name="lane5" /></div>
<div v-click class="tile"><h3><i>6</i>Check “Done when”</h3><Pic name="lane6" /></div>
</div>

<!--
**Key point:** six steps, and only one of them is writing code.

- Free means: everything in “blocked by” is closed, and no one is assigned
- [click] Open the parent scenario and its picture, then the test data card
- [click] One test per data set. Run them and see them fail
- [click] Just enough to pass. Use only the contracts of the layers next to you
- [click] Say it on the lane a issue. Never fix it quietly in your own code
- [click] All tests on your laptop first. Then one branch and one pull request per lane, with the issue named

**Next:** what reviewers look for.
-->

---
sec: Use it
---

# Spot the mistake

<table>
<thead><tr><th>In the plan</th><th>In your review</th></tr></thead>
<tbody>
<tr><td>A scenario called “Create the parcels table”</td><td><span v-click>Name what happens to a parcel</span></td></tr>
<tr v-click><td>Fifteen data sets in one scenario</td><td><span v-click>Are two paths hiding here?</span></td></tr>
<tr v-click><td>Only “2 days early” and “5 days late”</td><td><span v-click>Add the limit, and one step past it</span></td></tr>
<tr v-click><td>“The screen waits for the API”</td><td><span v-click>Build on the fake</span></td></tr>
<tr v-click><td>“Two working days”, no source</td><td><span v-click>Label it, open a decision issue</span></td></tr>
</tbody>
</table>

<!--
**Key point:** five mistakes, and each one breaks an idea from today.

- Read the left side aloud and wait. The first click shows the review comment, the next click shows the next mistake
- The fifteen data sets: ask whether the outcomes differ
- Ask which of the four ideas it breaks: cut, cut, data, agree, say what you do not know
- Reviewing a plan is a good first task: it needs no code

**Next:** now you plan one.
-->

---
sec: Use it
lv: d
foot: An invented rule, so nobody has an advantage.
---

# Plan this rule in pairs

<p class="say" style="border-left:6px solid var(--teal);padding-left:26px;font-size:31px">“A meeting room booking can be cancelled free of charge up to 2 hours before it starts. After that, cancelling costs 100 baht.”</p>

<div class="cols four" style="margin-top:40px">
<div class="tile"><h3>Paths</h3><p>Draw them in one picture</p></div>
<div class="tile"><h3>Data</h3><p>Booking at 14:00: which cancel times?</p></div>
<div class="tile"><h3>Contract</h3><p>The request, and the fields of the answer</p></div>
<div class="tile"><h3>Questions</h3><p>What does the rule not say?</p></div>
</div>

<div style="margin-top:34px"><Timer :minutes="20" /></div>

<!--
**Key point:** there are several good answers. A missing question is worse than a missing field.

- Pairs, pen and paper, 20 minutes. Click the clock to start it
- Walk around. If a pair writes code, ask them for the expected answer first
- After 10 minutes remind them of the fourth box
- Let two pairs show their picture before you show ours

**Next:** one good answer.
-->

---
sec: Use it
foot: Other good answers exist.
---

# One good answer: four ends, three scenarios

<Pic name="answer_paths" />

<p v-click class="say"><code>POST /v1/bookings/{id}/cancel</code> answers <code>state</code>, <code>cancelled_at</code> and <code>fee_baht</code>. Refused: <code>409</code>, and nothing changes.</p>

<!--
**Key point:** free cancel, late cancel and refused. The two refusals end the same way, so they are two data sets of one scenario.

- Compare with what the pairs drew. Who had “already cancelled”?
- Use the three questions from section 1 if someone wants four scenarios
- [click:3] The contract fits on one line. That is a good sign

**Next:** which times did you choose?
-->

---
sec: Use it
foot: Not to scale. Other good answers exist.
---

# One good answer: the times, and two questions

<Pic name="answer_data" />

<p v-click class="say">Is exactly 2 hours free? Who pays if the office closes? <span class="mark alt">to confirm</span></p>

<!--
**Key point:** 12:00:00 and 12:00:01 are the two that matter most.

- There are two limits here: two hours before, and the start itself
- One more data set without a new time: cancel at 09:00, then cancel again. The second is refused, and the fee does not change
- [click:4] We drew exactly two hours as free. That is a guess until the room owner answers, so we mark it

**Next:** let us close.
-->

---
sec: Use it
---

# Say it before I show it

<div class="list" style="font-size:26px;line-height:1.3">
<div><b>Cut the work.</b> <span v-click>One path at a time</span></div>
<div><b>Agree first.</b> <span v-click>Only the contract is worth waiting for</span></div>
<div><b>Data before code.</b> <span v-click>Work out the answer by hand</span></div>
<div><b>Say what you don’t know.</b> <span v-click>Mark every guess</span></div>
<div><b>Behind the scenes.</b> <span v-click>Small, tested, joined, watched</span></div>
<div><b>Looking ahead.</b> <span v-click>Climb only when it hurts</span></div>
<div><b>Use it.</b> <span v-click>The skill types, you think</span></div>
</div>

<!--
**Key point:** do not present this again. Ask for it.

- Point at a name, wait for one sentence from the room, then click
- [click:7] Accept other words. The meaning counts
- Then ask for the three things from the start: one path at a time, answer first, find out sooner
- If there is time, one sentence each: what is a scenario? Why is the contract the only gate? Why is the expected value worked out by hand?
- What connects them: every line is a way to learn about a mistake while it is still small

**Next:** where to read more.
-->

---
sec: Use it
---

# Read these next, in this order

<div class="list" style="font-size:25px">
<div><b>1</b> <a href="https://github.com/myorder-intelligence/scenario-detail-design/blob/main/skills/scenario-detail-design/SKILL.md" target="_blank">The skill, start to finish</a></div>
<div><b>2</b> <a href="https://github.com/myorder-intelligence/scenario-detail-design/blob/main/skills/scenario-detail-design/references/scenarios-and-lanes.md" target="_blank">Cutting scenarios and lanes</a></div>
<div><b>3</b> <a href="https://github.com/myorder-intelligence/scenario-detail-design/blob/main/skills/scenario-detail-design/references/test-data.md" target="_blank">Test data worked out by hand</a></div>
<div><b>4</b> <a href="https://github.com/myorder-intelligence/scenario-detail-design/blob/main/skills/scenario-detail-design/references/layers-and-tests.md" target="_blank">Layers and test levels</a></div>
<div><b>5</b> <a href="https://martinfowler.com/articles/microservice-testing/" target="_blank">Testing Strategies in a Microservice Architecture</a>, Toby Clemson</div>
<div><b>6</b> <a href="https://martinfowler.com/articles/continuousIntegration.html" target="_blank">Continuous Integration</a>, Martin Fowler</div>
</div>

<!--
**Key point:** the first three are enough to start.

- 1 is the whole method in order, 2 is how to cut the work, 3 shows how the numbers are worked out, 4 says which test belongs to which layer
- Share the link to this slide in the chat
- Offer to sit with anyone for the first lane

**Next:** one last sentence.
-->

---
layout: statement
---

# Pick one path. Write the right answer. Then code.

<!--
Say it, then stop. Take questions with this slide on the screen.
-->
