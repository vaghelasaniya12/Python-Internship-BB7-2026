const status = document.getElementById("status");
const toggleBtn = document.getElementById("toggleBtn");

function showStatus(enabled) {
  if (enabled) {
    status.textContent = "Blocking is ON";
    toggleBtn.textContent = "Pause blocking";
  } else {
    status.textContent = "Blocking is PAUSED";
    toggleBtn.textContent = "Turn blocking on";
  }
}

chrome.storage.local.get({ enabled: true }, function (data) {
  showStatus(data.enabled);
});

toggleBtn.addEventListener("click", function () {
  chrome.storage.local.get({ enabled: true }, function (data) {
    const newValue = !data.enabled;
    chrome.storage.local.set({ enabled: newValue }, function () {
      showStatus(newValue);
    });
  });
});