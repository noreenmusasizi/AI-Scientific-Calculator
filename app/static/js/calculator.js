document.addEventListener("DOMContentLoaded", () => {

    const expressionInput = document.getElementById("expression");
    const resultDisplay = document.getElementById("result");
    const historyDisplay = document.getElementById("history");

    const memoryRegister = document.getElementById("memory-register");
    const memoryValue = document.getElementById("memory-value");
    const memoryStatus = document.getElementById("memory-status");

    let lastAnswer = "0";

    // Insert text at the current cursor position
    function insertValue(value) {

        const start = expressionInput.selectionStart;
        const end = expressionInput.selectionEnd;

        const currentValue = expressionInput.value;

        expressionInput.value =
            currentValue.slice(0, start) +
            value +
            currentValue.slice(end);

        expressionInput.focus();

        const newPosition = start + value.length;

        expressionInput.setSelectionRange(
            newPosition,
            newPosition
        );
    }

    // Handle scientific keypad buttons
    document.querySelectorAll(".keypad button").forEach(button => {

        button.addEventListener("click", () => {

            const value = button.textContent.trim();

            if (button.id === "calculate") {
                calculate();
                return;
            }

            if (button.id === "clear") {
                expressionInput.value = "";
                resultDisplay.textContent = "0";
                expressionInput.focus();
                return;
            }

            if (button.id === "delete") {

                const start = expressionInput.selectionStart;
                const end = expressionInput.selectionEnd;

                if (start === end && start > 0) {
                    expressionInput.setRangeText(
                        "",
                        start - 1,
                        end,
                        "end"
                    );
                } else {
                    expressionInput.setRangeText(
                        "",
                        start,
                        end,
                        "end"
                    );
                }

                expressionInput.focus();
                return;
            }

            const functions = [
                "sin", "cos", "tan",
                "sqrt", "log", "ln", "exp"
            ];

            if (functions.includes(value)) {
                insertValue(value + "(");
            } else if (value === "Ans") {
                insertValue(lastAnswer);
            } else if (value === "pi") {
                insertValue("pi");
            } else {
                insertValue(value);
            }

        });

    });


    // Handle variable buttons
    document.querySelectorAll(".variable-keypad button").forEach(button => {

        button.addEventListener("click", () => {

            const variable = button.textContent.trim();

            insertValue(variable);

        });

    });

    // Calculate expression through FastAPI
    async function calculate() {

        const expression = expressionInput.value.trim();

        if (!expression) {
            resultDisplay.textContent = "Enter an expression";
            return;
        }

        resultDisplay.textContent = "Calculating...";

        try {

            const response = await fetch("/api/calculate", {

                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    expression: expression
                })

            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.detail || "Calculation failed");
            }

            resultDisplay.textContent = data.display;

            lastAnswer = data.result;

            await loadHistory();

        } catch (error) {

            resultDisplay.textContent = error.message;

        }

    }

    // Load calculation history
    async function loadHistory() {

        try {

            const response = await fetch("/api/history");

            if (!response.ok) {
                throw new Error("Unable to load history");
            }

            const records = await response.json();

            historyDisplay.replaceChildren();

            if (records.length === 0) {
                historyDisplay.textContent = "No calculations yet.";
                return;
            }

            records.slice().reverse().forEach(record => {

                const entry = document.createElement("div");

                entry.textContent =
                    `${record.expression} = ${record.result}`;

                historyDisplay.appendChild(entry);

            });

        } catch (error) {

            historyDisplay.textContent = error.message;

        }

    }

    // Get currently selected memory register
    function getSelectedRegister() {

        return memoryRegister.value;

    }

    // Display memory status
    function showMemoryStatus(message, isError = false) {

        memoryStatus.textContent = message;

        memoryStatus.classList.toggle("text-danger", isError);
        memoryStatus.classList.toggle("text-success", !isError);

    }

    // Send memory requests to FastAPI
    async function memoryRequest(endpoint, body = null) {

        const options = {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            }
        };

        if (body !== null) {
            options.body = JSON.stringify(body);
        }

        const response = await fetch(endpoint, options);

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Memory operation failed");
        }

        return data;

    }

    // Load all memory registers
    async function loadMemory() {

        try {

            const response = await fetch("/api/memory");

            if (!response.ok) {
                throw new Error("Unable to load memory");
            }

            const data = await response.json();

            const register = getSelectedRegister();

            memoryValue.value = data[register] ?? "0";

            showMemoryStatus("Memory loaded.");

        } catch (error) {

            showMemoryStatus(error.message, true);

        }

    }

    // Get and validate the memory input
    function getInputValue() {

        const value = memoryValue.value.trim();

        if (value === "" || !Number.isFinite(Number(value))) {
            throw new Error("Enter a valid numeric value.");
        }

        return value;

    }

    // Store value in selected register (MS)
    document.getElementById("memory-store").addEventListener("click", async () => {

        try {

            const register = getSelectedRegister();
            const value = getInputValue();

            const data = await memoryRequest("/api/memory/store", {
                register: register,
                value: value
            });

            memoryValue.value = data.value;

            showMemoryStatus(`${register} stored successfully.`);

        } catch (error) {

            showMemoryStatus(error.message, true);

        }

    });

    // Recall selected register (MR)
    document.getElementById("memory-recall").addEventListener("click", async () => {

        try {

            const register = getSelectedRegister();

            const data = await memoryRequest("/api/memory/recall", {
                register: register
            });

            memoryValue.value = data.value;

            insertValue(String(data.value));

            showMemoryStatus(`${register} recalled successfully.`);

        } catch (error) {

            showMemoryStatus(error.message, true);

        }

    });

    // Add value to selected register (M+)
    document.getElementById("memory-add").addEventListener("click", async () => {

        try {

            const register = getSelectedRegister();
            const value = getInputValue();

            const data = await memoryRequest("/api/memory/add", {
                register: register,
                value: value
            });

            memoryValue.value = data.value;

            showMemoryStatus(`Value added to ${register}.`);

        } catch (error) {

            showMemoryStatus(error.message, true);

        }

    });

    // Subtract value from selected register (M-)
    document.getElementById("memory-subtract").addEventListener("click", async () => {

        try {

            const register = getSelectedRegister();
            const value = getInputValue();

            const data = await memoryRequest("/api/memory/subtract", {
                register: register,
                value: value
            });

            memoryValue.value = data.value;

            showMemoryStatus(`Value subtracted from ${register}.`);

        } catch (error) {

            showMemoryStatus(error.message, true);

        }

    });

    // Clear selected register (MC)
    document.getElementById("memory-clear").addEventListener("click", async () => {

        try {

            const register = getSelectedRegister();

            const data = await memoryRequest("/api/memory/clear", {
                register: register
            });

            memoryValue.value = data.value;

            showMemoryStatus(`${register} cleared.`);

        } catch (error) {

            showMemoryStatus(error.message, true);

        }

    });

    // Clear all memory registers
    document.getElementById("memory-clear-all").addEventListener("click", async () => {

        try {

            const data = await memoryRequest("/api/memory/clear-all");

            memoryValue.value = data[getSelectedRegister()] ?? "0";

            showMemoryStatus("All memory registers cleared.");

        } catch (error) {

            showMemoryStatus(error.message, true);

        }

    });

    // Update displayed value when register selection changes
    memoryRegister.addEventListener("change", loadMemory);

    // Calculate when Enter is pressed
    expressionInput.addEventListener("keydown", event => {

        if (event.key === "Enter") {
            event.preventDefault();
            calculate();
        }

    });

    // AI button placeholder until Phase 7
    document.getElementById("ai-button").addEventListener("click", () => {

        alert("AI Assistant will be implemented in Phase 7.");

    });

    // Initial loading
    loadHistory();
    loadMemory();

});
