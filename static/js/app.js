const passwordInput = document.getElementById("password");
const analyzeBtn = document.getElementById("analyzeBtn");
const clearBtn = document.getElementById("clearBtn");
const toggleVisibility = document.getElementById("toggleVisibility");
const strengthLabel = document.getElementById("strengthLabel");
const meterFill = document.getElementById("meterFill");
const scoreLabel = document.getElementById("scoreLabel");
const lengthLabel = document.getElementById("lengthLabel");
const checksContainer = document.getElementById("checks");
const tipsBox = document.getElementById("tipsBox");
const entropyValue = document.getElementById("entropyValue");
const breachBtn = document.getElementById("breachBtn");
const breachResult = document.getElementById("breachResult");
const generateBtn = document.getElementById("generateBtn");
const passphraseOutput = document.getElementById("passphraseOutput");
const copyBtn = document.getElementById("copyBtn");

async function postJSON(url, data) {
  const response = await fetch(url, {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify(data)
  });
  const result = await response.json();
  if (!response.ok) throw new Error(result.error || result.message || "Request failed.");
  return result;
}

function renderAnalysis(data) {
  strengthLabel.textContent = data.strength.toUpperCase();
  strengthLabel.className = "strength-value " + data.strength.toLowerCase();
  const colors = {Weak: "#ff6678", Medium: "#f5bd61", Strong: "#4de0a1"};
  meterFill.style.width = `${(data.score / data.max_score) * 100}%`;
  meterFill.style.background = colors[data.strength];
  scoreLabel.textContent = `${data.score} / ${data.max_score} rules passed`;
  lengthLabel.textContent = `${data.length} characters`;
  entropyValue.textContent = `${data.estimated_entropy_bits} bits`;
  checksContainer.innerHTML = "";
  data.checks.forEach(item => {
    const node = document.createElement("div");
    node.className = "check-item " + (item.passed ? "pass" : "");
    const icon = document.createElement("span");
    icon.className = "check-icon";
    icon.textContent = item.passed ? "✓" : "·";
    node.append(icon, document.createTextNode(item.label));
    checksContainer.appendChild(node);
  });
  tipsBox.classList.remove("hidden");
  tipsBox.replaceChildren();
  const heading = document.createElement("strong");
  heading.textContent = "RECOMMENDATIONS";
  const list = document.createElement("ul");
  data.tips.forEach(tip => {
    const item = document.createElement("li");
    item.textContent = tip;
    list.appendChild(item);
  });
  tipsBox.append(heading, list);
}

analyzeBtn.addEventListener("click", async () => {
  const password = passwordInput.value;
  if (!password) {
    passwordInput.focus();
    return;
  }
  analyzeBtn.disabled = true;
  analyzeBtn.firstElementChild.textContent = "ANALYZING…";
  try {
    const result = await postJSON("/api/analyze", {password});
    renderAnalysis(result);
  } catch (error) {
    tipsBox.textContent = error.message;
    tipsBox.classList.remove("hidden");
  } finally {
    analyzeBtn.disabled = false;
    analyzeBtn.firstElementChild.textContent = "ANALYZE PASSWORD";
  }
});

clearBtn.addEventListener("click", () => {
  passwordInput.value = "";
  strengthLabel.textContent = "WAITING";
  strengthLabel.className = "strength-value muted";
  meterFill.style.width = "0";
  scoreLabel.textContent = "0 / 5 rules passed";
  lengthLabel.textContent = "0 characters";
  entropyValue.textContent = "—";
  checksContainer.innerHTML = '<div class="check-item pending">· At least 12 characters</div><div class="check-item pending">· Lowercase letter</div><div class="check-item pending">· Uppercase letter</div><div class="check-item pending">· Number</div><div class="check-item pending">· Symbol</div>';
  tipsBox.classList.add("hidden");
  breachResult.textContent = "Breach check runs only when you request it.";
  breachResult.className = "breach-result";
  passwordInput.focus();
});

toggleVisibility.addEventListener("click", () => {
  const showing = passwordInput.type === "text";
  passwordInput.type = showing ? "password" : "text";
  toggleVisibility.textContent = showing ? "SHOW" : "HIDE";
  toggleVisibility.setAttribute("aria-label", showing ? "Show password" : "Hide password");
});

breachBtn.addEventListener("click", async () => {
  const password = passwordInput.value;
  if (!password) {
    breachResult.textContent = "Enter a password first.";
    breachResult.className = "breach-result bad";
    passwordInput.focus();
    return;
  }
  breachBtn.disabled = true;
  breachBtn.textContent = "CHECKING…";
  breachResult.textContent = "Contacting breach range service securely…";
  breachResult.className = "breach-result";
  try {
    const result = await postJSON("/api/breach-check", {password});
    if (result.status === "found") {
      breachResult.textContent = `EXPOSED — Found ${result.breach_count.toLocaleString()} times. Do not use this password.`;
      breachResult.className = "breach-result bad";
    } else {
      breachResult.textContent = result.message;
      breachResult.className = "breach-result good";
    }
  } catch (error) {
    breachResult.textContent = error.message;
    breachResult.className = "breach-result bad";
  } finally {
    breachBtn.disabled = false;
    breachBtn.innerHTML = 'CHECK BREACH EXPOSURE <span>↗</span>';
  }
});

generateBtn.addEventListener("click", async () => {
  generateBtn.disabled = true;
  try {
    const result = await postJSON("/api/passphrase", {words: Number(document.getElementById("wordCount").value)});
    passphraseOutput.textContent = result.passphrase;
    copyBtn.disabled = false;
  } catch (error) {
    passphraseOutput.textContent = error.message;
  } finally {
    generateBtn.disabled = false;
  }
});

copyBtn.addEventListener("click", async () => {
  if (!passphraseOutput.textContent || passphraseOutput.textContent === "Your phrase will appear here") return;
  await navigator.clipboard.writeText(passphraseOutput.textContent);
  copyBtn.textContent = "COPIED ✓";
  setTimeout(() => copyBtn.textContent = "COPY PHRASE", 1400);
});
