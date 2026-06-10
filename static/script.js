// Only UI feedback (DOES NOT replace Flask form submit)

const form = document.querySelector("form");

form.addEventListener("submit", (e) => {

    const username = document.querySelector("input").value.trim();

    if (!username) {
        e.preventDefault();
        alert("Please enter a username");
        return;
    }

    console.log("Analyzing:", username);
});