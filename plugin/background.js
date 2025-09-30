chrome.runtime.onMessage.addListener(async (message, sender, sendResponse) => {
  if (message.action === "scrape") {
    try {
      const res = await fetch("http://localhost:8000/scrape", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ url: message.url })
      });
      const data = await res.json();
      sendResponse(data);
    } catch (err) {
      sendResponse({ error: err.message });
    }
    return true; // VERY IMPORTANT: keeps the response channel open
  }
});
