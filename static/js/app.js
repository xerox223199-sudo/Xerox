fetch("/api/status")
.then(response => response.json())
.then(data => {
    console.log("XERION:", data);
})
.catch(error => {
    console.log("Connection Error:", error);
});
