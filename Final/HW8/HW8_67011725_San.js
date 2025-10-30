    const result = document.getElementById('result')
    let expression = ""
    let memory = 0  // Added missing memory variable declaration

    const press = (key) => {
        if (key === "C"){
            expression = ""
            result.innerText = ""
        } else if (key === "<"){
            expression = expression.slice(0, -1)
            result.innerText = expression
        } else if (key === "="){
            try {
                let evalExpr = expression;
                
                // Auto-close open parentheses
                let openParens = (evalExpr.match(/\(/g) || []).length;
                let closeParens = (evalExpr.match(/\)/g) || []).length;
                for (let i = 0; i < openParens - closeParens; i++) {
                    evalExpr += ")";
                }
                
                evalExpr = evalExpr
                    .replace(/sin\(/g, "Math.sin(")
                    .replace(/cos\(/g, "Math.cos(")
                    .replace(/tan\(/g, "Math.tan(")
                    .replace(/sqrt\(/g, "Math.sqrt(")
                    .replace(/pi/g, "Math.PI")
                    .replace(/(\d+)!/g, "factorial($1)")
                    .replace(/(\d+)\^2/g, "Math.pow($1,2)")
                    .replace(/1\/(\d+)/g, "(1/$1)");
                
                // Handle factorial function
                function factorial(n) {
                    if (n <= 1) return 1;
                    return n * factorial(n - 1);
                }
                
                expression = String(eval(evalExpr));
                result.innerText = expression;
            } catch {
                result.innerText = "Error";
                expression = "";
            }
        } else if("0123456789+-/*().".includes(key)){
            expression += key
            result.innerText = expression
        } else if (key === "sin") {
            expression += "sin(";
            result.innerText = expression ;
        } else if (key === "cos") {
            expression += "cos(";
            result.innerText = expression;
        } else if (key === "tan") {
                expression += "tan(";
            result.innerText = expression;
        } else if (key === "sqrt") {
            expression += "sqrt(";
            result.innerText = expression;
        } else if (key === "pi") {
            expression += "pi";
            result.innerText = expression;
        } else if (key === "square") {
            expression += "^2";
            result.innerText = expression;
        } else if (key === "1/x") {
            expression += "1/";
            result.innerText = expression;
        } else if (key === "factorial") {
            expression += "!";
            result.innerText = expression;
        } else if (key === "mc") {
            memory = 0;
            alert("Memory cleared. Memory = " + memory);
        } else if (key === "m+") {
            let displayValue = result.innerText;
            if (displayValue !== "" && displayValue !== "Error") {
                memory += parseFloat(displayValue);
                alert("Added " + displayValue + " to memory. Memory = " + memory);
            }
        } else if (key === "m-") {
            let displayValue = result.innerText;
            if (displayValue !== "" && displayValue !== "Error") {
                memory -= parseFloat(displayValue);
                alert("Subtracted " + displayValue + " from memory. Memory = " + memory);
            }
        } else if (key === "mr") {
            alert("Recalling from memory: " + memory);
            expression = String(memory);
            result.innerText = expression;
        }
    }

    document.addEventListener("keydown", (e) => {
            e.preventDefault()
            const key = e.key;

            if (!isNaN(key) ||  "+-*/.=EnterBackspaceC()".includes(key)){
                if (key === "Enter"){
                    press("=");
                }else if (key === "Backspace"){
                    press("<");
                }else if (key === "c" || key === "C"){  // Fixed to handle both lowercase and uppercase C
                    press("C");
                }else {
                    press(key);
                }
            }
    })