# Plan one path at a time: the slides

A course for new developers: the ideas behind the skill in this repo, and how to use them on a first task. 78 slides in
English and Thai, with speaker notes on every slide. Made with [Slidev](https://sli.dev).

## Present

You need Node 22 or later. Once, inside this folder:

```bash
npm install
```

Then one of these. It opens the browser:

```bash
npm run en
```

```bash
npm run th
```

- **Presenter view** (notes, next slide, clock): the presenter button at the bottom left, or add `/presenter` to the address.
- **Arrow keys** go one step, then one slide. `o` shows all slides, `f` is full screen.
- **Slide 27** is live: pick delivery times and see which kinds of value are still missing. **Slide 73** has a 20-minute clock
  for the exercise.

`npm run build` writes both decks to `dist/`, to put on any web server.

## Teach it

Two sessions of about 90 minutes (an estimate): slides 1–39, then 40–78. Short of time? Skip slides 59–66, never the exercise
on slide 73. Many slides ask the class a question and hide the answer until you click. The questions are in the notes.

## Change it

| To change | Edit |
|---|---|
| Words, notes, code | `slides.en.md` and `slides.th.md` |
| Words inside a drawing | `pictures/en.json` and `pictures/th.json` (each drawing is one piece of SVG or HTML) |
| Colours and sizes | `style.css` |

The parcel, its tracking numbers, the status codes and most figures are invented. The sources are on the slides that use them.
