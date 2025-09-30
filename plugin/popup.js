document.getElementById("scrape").addEventListener("click", async () => {
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });

  chrome.runtime.sendMessage({ action: "scrape", url: tab.url }, (response) => {
    document.getElementById("output").textContent =
      JSON.stringify(response, null, 2);
  });
});
