function normalizeDomain(text) {
  let domain = text.trim().toLowerCase();

  domain = domain.replace("https://", "");
  domain = domain.replace("http://", "");
  domain = domain.replace("www.", "");
  domain = domain.split("/")[0];

  return domain;
}

function isValidDomain(domain) {
  const pattern = /^([a-z0-9-]+\.)+[a-z]{2,}$/;
  return pattern.test(domain);
}

const siteInput = document.getElementById("siteInput");
const addBtn = document.getElementById("addBtn");
const message = document.getElementById("message");
const siteList = document.getElementById("siteList");

function showList(sites) {
  siteList.innerHTML = "";
  for (const site of sites) {
    const li = document.createElement("li");
    li.textContent = site + " ";

    const removeBtn = document.createElement("button");
    removeBtn.textContent = "Remove";
    removeBtn.addEventListener("click", function () {
      removeSite(site);
    });

    li.appendChild(removeBtn);
    siteList.appendChild(li);
  }
}

function removeSite(site) {
  chrome.storage.local.get({ blockedSites: [] }, function (data) {
    const updated = data.blockedSites.filter(function (s) {
      return s !== site;
    });

    chrome.storage.local.set({ blockedSites: updated }, function () {
      message.textContent = site + " removed.";
      showList(updated);
    });
  });
}

function loadSites() {
  chrome.storage.local.get({ blockedSites: [] }, function (data) {
    showList(data.blockedSites);
  });
}

addBtn.addEventListener("click", function () {
  const domain = normalizeDomain(siteInput.value);

  if (!isValidDomain(domain)) {
    message.textContent = "Please enter a valid domain like example.com";
    return;
  }

  chrome.storage.local.get({ blockedSites: [] }, function (data) {
    const sites = data.blockedSites;

    if (sites.includes(domain)) {
      message.textContent = domain + " is already in the list.";
      return;
    }

    sites.push(domain);

    chrome.storage.local.set({ blockedSites: sites }, function () {
      message.textContent = domain + " added.";
      siteInput.value = "";
      showList(sites);
    });
  });
});

loadSites();