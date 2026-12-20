# Ex.06 Design of a Standard Calculator

**Date:** 20-12-2026  
**Name:** Gokul S.P  
**Register Number:** 26019369

---

## AIM

To design a simple web application for a standard calculator with five basic arithmetic operations using HTML, CSS, and JavaScript inside a Django project.

## DESIGN STEPS

### Step 1:
Fork and clone the repository and set up the Django project (`calc`) with app `calculator`.

### Step 2:
Configure `settings.py` with `ALLOWED_HOSTS = ['*']`, register `calculator` in `INSTALLED_APPS`, and set template and static directories.

### Step 3:
Map the root URL and `calc.html` route in `urls.py` to `views.calculator_home` rendering `calc.html`.

### Step 4:
Style the calculator using basic CSS with a slate-blue background, dark teal box, row-based button layout, and simple color-coded buttons.

### Step 5:
Write simple JavaScript functions with `onclick` handlers for addition (`+`), subtraction (`-`), multiplication (`*`), division (`/`), and modulus (`%`), along with `AC`, `DEL`, and divide-by-zero handling.

### Step 6:
Run the Django server and test the calculator in the browser.

## PROGRAM

Full source code is located in [`calc/calculator/static/calc.html`](calc/calculator/static/calc.html) with the Django project files in [`calc/`](calc/).

```html
<!DOCTYPE html>
<html>
<head>
    <title>Standard Calculator - Gokul S.P</title>
    <style>
        body {
            font-family: Verdana, Arial, sans-serif;
            background-color: #e6eef5;
            margin: 0;
            padding: 30px;
            display: flex;
            flex-direction: column;
            align-items: center;
        }
        .header {
            text-align: center;
            color: #1f3a4d;
            margin-bottom: 18px;
        }
        .calc-box {
            background-color: #1f3a4d;
            width: 300px;
            padding: 18px;
            border: 3px solid #142836;
            border-radius: 14px;
        }
        #display {
            width: 100%;
            height: 48px;
            font-size: 22px;
            text-align: right;
            padding: 5px 10px;
            box-sizing: border-box;
            margin-bottom: 14px;
            border: 2px solid #90a4ae;
            border-radius: 8px;
            background-color: #f8fafc;
            color: #1f3a4d;
        }
        .btn-row {
            display: flex;
            justify-content: space-between;
            margin-bottom: 10px;
        }
        input[type="button"] {
            width: 66px;
            height: 52px;
            font-size: 18px;
            font-weight: bold;
            border: none;
            border-radius: 8px;
            background-color: #edf2f7;
            color: #1f3a4d;
            cursor: pointer;
        }
    </style>
</head>
<body>
    <div class="header">
        <h2>Standard Calculator</h2>
        <p>Gokul S.P | Register No: 26019369</p>
    </div>
    <div class="calc-box">
        <h3 class="calc-title">Basic Math</h3>
        <input type="text" id="display" readonly>
        <div class="btn-row">
            <input type="button" value="AC" class="clear-btn" onclick="clearScreen()">
            <input type="button" value="DEL" class="clear-btn" onclick="deleteChar()">
            <input type="button" value="%" class="op-btn" onclick="addValue('%')">
            <input type="button" value="/" class="op-btn" onclick="addValue('/')">
        </div>
        <div class="btn-row">
            <input type="button" value="7" onclick="addValue('7')">
            <input type="button" value="8" onclick="addValue('8')">
            <input type="button" value="9" onclick="addValue('9')">
            <input type="button" value="*" class="op-btn" onclick="addValue('*')">
        </div>
        <div class="btn-row">
            <input type="button" value="4" onclick="addValue('4')">
            <input type="button" value="5" onclick="addValue('5')">
            <input type="button" value="6" onclick="addValue('6')">
            <input type="button" value="-" class="op-btn" onclick="addValue('-')">
        </div>
        <div class="btn-row">
            <input type="button" value="1" onclick="addValue('1')">
            <input type="button" value="2" onclick="addValue('2')">
            <input type="button" value="3" onclick="addValue('3')">
            <input type="button" value="+" class="op-btn" onclick="addValue('+')">
        </div>
        <div class="btn-row">
            <input type="button" value="0" class="zero-btn" onclick="addValue('0')">
            <input type="button" value="." onclick="addValue('.')">
            <input type="button" value="=" class="equal-btn" onclick="calculate()">
        </div>
    </div>
</body>
</html>
```

## OUTPUT

![Standard Calculator Output](output_calc.png)

## RESULT

The standard calculator web application using HTML, CSS, JavaScript, and Django was successfully created with five basic arithmetic operations.
