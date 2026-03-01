/**
 * CSR Auto-Assigner API - JavaScript Client Example
 * 
 * This script demonstrates how to call the /predict endpoint from a web client.
 */

async function predictCSR(data) {
    const url = "http://127.0.0.1:8000/predict";

    try {
        const response = await fetch(url, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        if (!response.ok) {
            const errorDetail = await response.text();
            throw new Error(`API Request Failed: ${response.status} - ${errorDetail}`);
        }

        const result = await response.json();
        console.log("Success! Recommended Operator:", result.recommended_operator);
        return result;
    } catch (error) {
        console.error("Error during API call:", error);
        throw error;
    }
}

// --- Usage Example ---
const testCSR = {
    requester_name: "최하나",
    requester_dept: "인사팀",
    title: "비밀번호",
    content: "신규 입사자 ID"
};

// Run the prediction
predictCSR(testCSR)
    .then(result => {
        // You can update the UI here
        // document.getElementById('result').innerText = result.recommended_operator;
    })
    .catch(err => {
        console.error("Failed to predict:", err);
    });
