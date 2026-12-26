/* Cerevia drops — 3-step follow gate. Everything runs in the browser.
   The pasted post link is only checked here; it is never stored or sent anywhere. */
(function () {
  var USERNAME = "Cerevia_";
  var slug = document.body.getAttribute("data-slug");
  var offer = (window.CEREVIA_OFFERS || []).find(function (o) { return o.slug === slug; });
  var $ = function (id) { return document.getElementById(id); };

  if (!offer) {
    $("missing").classList.remove("hidden");
    return;
  }
  $("flow").classList.remove("hidden");

  function safeOfficial(url) {
    try { var u = new URL(url); return u.protocol === "https:" ? u.href : "#"; } catch (e) { return "#"; }
  }

  $("headline").textContent = offer.headline || ("unlock " + offer.title + ".");
  $("lede").textContent = "a Cerevia drop for @" + USERNAME + " followers.";
  $("offerName").textContent = offer.title;
  $("offerNote").textContent = offer.note || "";
  $("company").textContent = offer.company;
  var official = safeOfficial(offer.officialUrl);
  $("officialBtn").href = official;
  $("officialBtn").textContent = "open official " + offer.title + " page";
  $("officialUrl").href = official;
  $("officialUrl").textContent = official.replace(/^https:\/\//, "");
  $("followBtn").textContent = "follow @" + USERNAME + " on X";
  $("followTitle").textContent = "follow @" + USERNAME;

  function showStep(n) {
    [1, 2, 3].forEach(function (i) {
      $("step" + i).classList.toggle("hidden", i !== n);
      $("bar" + i).classList.toggle("on", i <= n);
    });
    var s = $("step" + n); s.style.animation = "none"; void s.offsetWidth; s.style.animation = "";
  }

  /* Step 1 — any X / Twitter post link */
  function isValidPostUrl(value) {
    var v = value.trim();
    if (!/^https?:\/\//i.test(v)) v = "https://" + v;
    try {
      var u = new URL(v);
      var host = u.hostname.toLowerCase().replace(/^(www|mobile|m)\./, "");
      if (host !== "x.com" && host !== "twitter.com") return false;
      return /^\/(i|[A-Za-z0-9_]{1,15})\/status(es)?\/\d+/.test(u.pathname);
    } catch (e) { return false; }
  }

  $("continueBtn").addEventListener("click", function () {
    if (!isValidPostUrl($("postUrl").value)) {
      $("postError").textContent = "that doesn't look like an X post link. copy the link of any post on X (it looks like x.com/name/status/123...) and paste it here.";
      $("postError").classList.add("show");
      $("postUrl").focus();
      return;
    }
    $("postError").classList.remove("show");
    showStep(2);
  });
  $("postUrl").addEventListener("keydown", function (e) { if (e.key === "Enter") $("continueBtn").click(); });

  /* Step 2 — unlock only after the follow page was opened AND the visitor came back */
  var followClicked = false;
  var leftPage = false;

  function revealUnlock() {
    if (!followClicked || !leftPage) return;
    $("unlockBtn").classList.remove("hidden");
    $("followHint").textContent = "welcome back. tap below to unlock.";
  }

  $("followBtn").addEventListener("click", function (e) {
    var url = "https://x.com/intent/follow?screen_name=" + encodeURIComponent(USERNAME);
    var popup = null;
    try { popup = window.open(url, "_blank"); } catch (err) { popup = null; }
    if (popup) {
      e.preventDefault();
      try { popup.opener = null; } catch (err) {}
      followClicked = true;
      leftPage = false;
      $("followHint").textContent = "follow @" + USERNAME + " on X, then come back to this tab.";
    } else {
      // Popup blocked (common inside the X app browser): the link itself opens X in a new tab.
      followClicked = true;
      leftPage = false;
      $("followHint").textContent = "if nothing opens, allow popups for this site and tap follow again.";
    }
  });

  document.addEventListener("visibilitychange", function () {
    if (!followClicked) return;
    if (document.visibilityState === "hidden") leftPage = true;
    else revealUnlock();
  });
  window.addEventListener("blur", function () { if (followClicked) leftPage = true; });
  window.addEventListener("focus", revealUnlock);
  window.addEventListener("pageshow", function () {
    // Returning via back button from the X app / browser
    if (followClicked && leftPage) revealUnlock();
  });

  $("unlockBtn").addEventListener("click", function () { showStep(3); });
})();
