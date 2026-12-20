# Orbit · SaaS landing page

A landing page for a project tracking tool where the product demo actually works: drag cards, flag blockers, switch to the timeline and read the Friday update written from the board. The planet artwork was modelled and rendered in Blender.

> Concept project: the product is fictional and the sign-up form sends nothing.

![Preview](docs/preview.jpg)

## What is in it

- **Live demo:** drag and drop (or one tap on phones), blocker flags, new tasks, progress ring
- **Timeline** and **Friday update** built from the same data, with copy to clipboard
- **Pricing calculator** with team size and monthly or yearly billing
- Scroll reveals, responsive layout and reduced motion support

## Stack

HTML · CSS · JavaScript · Blender (Cycles)

## Run it

Open `index.html`, or:

```bash
python3 -m http.server 8000
```

To render the artwork again, see `tools/render.py`.
