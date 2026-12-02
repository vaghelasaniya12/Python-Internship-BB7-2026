async function updateRules() {
  const data = await chrome.storage.local.get({ blockedSites: [], enabled: true });

  const oldRules = await chrome.declarativeNetRequest.getDynamicRules();
  const oldIds = oldRules.map(function (rule) {
    return rule.id;
  });

  let newRules = [];

  if (data.enabled) {
    newRules = data.blockedSites.map(function (site, index) {
      return {
        id: index + 1,
        priority: 1,
        action: {
          type: "redirect",
          redirect: { extensionPath: "/blocked.html" }
        },
        condition: {
          urlFilter: "||" + site,
          resourceTypes: ["main_frame"]
        }
      };
    });
  }

  await chrome.declarativeNetRequest.updateDynamicRules({
    removeRuleIds: oldIds,
    addRules: newRules
  });
}

chrome.runtime.onInstalled.addListener(updateRules);
chrome.runtime.onStartup.addListener(updateRules);
chrome.storage.onChanged.addListener(updateRules);