# Ex.06 Design of a Standard Calculator

**Date:** 20-12-2026  
**Name:** Gokul S.P  
**Register Number:** 26019369

---

## AIM

To design and build an interactive standard calculator web application supporting eight arithmetic and quick-math operations using HTML, CSS, and JavaScript inside a Django project.

## DESIGN STEPS

### Step 1:
Fork and clone the starter repository (`selvasachein/Calc`) and create the Django project (`calc`) with app `calculator`.

### Step 2:
Configure `settings.py` with `ALLOWED_HOSTS = ['*']`, register `calculator` in `INSTALLED_APPS`, and point `TEMPLATES` to `calculator/static`.

### Step 3:
Map the root URL in `urls.py` to `views.calculator_home` rendering `calc.html`.

### Step 4:
Style the interface using a warm sand background, dark obsidian calculator chassis, terracotta operator keys, sage-teal equals key, and Google Fonts (`Sora` and `Fira Code`).

### Step 5:
Implement JavaScript logic for eight operations (`+`, `−`, `×`, `÷`, `MOD`, `xʸ`, `x²`, `√x`), safe divide-by-zero handling, keyboard shortcuts, and a live Session Tape history panel.

### Step 6:
Validate the layout and functionality across click and keyboard interactions in the browser.

## PROGRAM

Full source code is located in [`calc/calculator/static/calc.html`](calc/calculator/static/calc.html) with the Django project files in [`calc/`](calc/).

## OUTPUT

![Precision Desk Calculator Output](output_calc.png)

## RESULT

The Precision Desk Calculator web application using HTML, CSS, JavaScript, and Django was successfully created and verified with eight working operations and a live calculation history tape.
