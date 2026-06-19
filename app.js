const state = {
  query: "",
  type: "all",
  access: "all",
  minConfidence: 65,
  selectedId: null
};

const els = {
  query: document.getElementById("query"),
  typeFilter: document.getElementById("typeFilter"),
  accessFilter: document.getElementById("accessFilter"),
  confidenceFilter: document.getElementById("confidenceFilter"),
  confidenceOutput: document.getElementById("confidenceOutput"),
  courtCount: document.getElementById("courtCount"),
  reservableCount: document.getElementById("reservableCount"),
  avgConfidence: document.getElementById("avgConfidence"),
  courtList: document.getElementById("courtList"),
  courtDetail: document.getElementById("courtDetail"),
  reservationDialog: document.getElementById("reservationDialog"),
  reservationCourt: document.getElementById("reservationCourt"),
  premiumButton: document.getElementById("premiumButton")
};

function filterCourts() {
  const q = state.query.trim().toLowerCase();
  return window.COURT_DATA
    .filter((court) => {
      const text = [
        court.name,
        court.area,
        court.type,
        court.access,
        court.price,
        court.reservation,
        court.sentiment,
        court.features.join(" ")
      ].join(" ").toLowerCase();
      return !q || text.includes(q);
    })
    .filter((court) => state.type === "all" || court.type === state.type)
    .filter((court) => state.access === "all" || court.access === state.access)
    .filter((court) => court.confidence >= state.minConfidence)
    .sort((a, b) => a.distanceKm - b.distanceKm);
}

function tagClass(value) {
  if (value === "Reservation") return "green";
  if (value === "Permission") return "gold";
  if (value === "Indoor") return "blue";
  return "";
}

function renderCards(courts) {
  els.courtList.innerHTML = "";
  if (courts.length === 0) {
    els.courtList.innerHTML = '<p class="detail-empty">No courts match the current filters.</p>';
    renderDetail(null);
    return;
  }

  if (!state.selectedId || !courts.some((court) => court.id === state.selectedId)) {
    state.selectedId = courts[0].id;
  }

  courts.forEach((court) => {
    const card = document.createElement("article");
    card.className = `court-card${court.id === state.selectedId ? " active" : ""}`;
    card.tabIndex = 0;
    card.setAttribute("role", "button");
    card.setAttribute("aria-label", `View details for ${court.name}`);
    card.innerHTML = `
      <h3>${court.name}</h3>
      <div class="court-meta">
        <span>${court.area}</span>
        <span>${court.distanceKm.toFixed(1)} km</span>
        <span>${court.confidence}% confidence</span>
      </div>
      <div class="tag-row" aria-label="Court tags">
        <span class="tag ${tagClass(court.type)}">${court.type}</span>
        <span class="tag ${tagClass(court.access)}">${court.access}</span>
        <span class="tag">${court.price}</span>
      </div>
    `;
    card.addEventListener("click", () => selectCourt(court.id));
    card.addEventListener("keydown", (event) => {
      if (event.key === "Enter" || event.key === " ") {
        event.preventDefault();
        selectCourt(court.id);
      }
    });
    els.courtList.appendChild(card);
  });

  renderDetail(courts.find((court) => court.id === state.selectedId));
}

function renderStats(courts) {
  const average = courts.length
    ? Math.round(courts.reduce((sum, court) => sum + court.confidence, 0) / courts.length)
    : 0;
  els.courtCount.textContent = courts.length;
  els.reservableCount.textContent = courts.filter((court) => court.access === "Reservation").length;
  els.avgConfidence.textContent = `${average}%`;
  els.confidenceOutput.textContent = `${state.minConfidence}%`;
}

function renderDetail(court) {
  if (!court) {
    els.courtDetail.className = "detail-empty";
    els.courtDetail.textContent = "No court selected.";
    return;
  }

  els.courtDetail.className = "";
  els.courtDetail.innerHTML = `
    <h2>${court.name}</h2>
    <div class="tag-row">
      <span class="tag ${tagClass(court.type)}">${court.type}</span>
      <span class="tag ${tagClass(court.access)}">${court.access}</span>
      <span class="tag">${court.price}</span>
    </div>
    <dl>
      <dt>Area</dt><dd>${court.area}</dd>
      <dt>Distance</dt><dd>${court.distanceKm.toFixed(1)} km from search center</dd>
      <dt>Booking</dt><dd>${court.reservation}</dd>
      <dt>Contact</dt><dd>${court.contact}</dd>
      <dt>Opinion</dt><dd>${court.sentiment}</dd>
    </dl>
    <strong>Source confidence</strong>
    <div class="confidence-meter" aria-label="${court.confidence}% confidence">
      <span style="width: ${court.confidence}%"></span>
    </div>
    <strong>Known availability</strong>
    <ul class="schedule-list">
      ${court.availability.map((item) => `<li>${item}</li>`).join("")}
    </ul>
    <strong>Evidence sources</strong>
    <ul class="source-list">
      ${court.sources.map((item) => `<li>${item}</li>`).join("")}
    </ul>
    <div class="action-row">
      <button class="primary" type="button" id="reserveButton">Request reservation</button>
      <button class="secondary" type="button" id="verifyButton">Submit correction</button>
    </div>
  `;

  document.getElementById("reserveButton").addEventListener("click", () => openReservation(court));
  document.getElementById("verifyButton").addEventListener("click", () => {
    alert("Correction submitted to the verification queue in the full system.");
  });
}

function selectCourt(id) {
  state.selectedId = id;
  render();
}

function openReservation(court) {
  els.reservationCourt.textContent = `${court.name} - ${court.reservation}`;
  els.reservationDialog.showModal();
}

function render() {
  const courts = filterCourts();
  renderStats(courts);
  renderCards(courts);
}

els.query.addEventListener("input", (event) => {
  state.query = event.target.value;
  render();
});

els.typeFilter.addEventListener("change", (event) => {
  state.type = event.target.value;
  render();
});

els.accessFilter.addEventListener("change", (event) => {
  state.access = event.target.value;
  render();
});

els.confidenceFilter.addEventListener("input", (event) => {
  state.minConfidence = Number(event.target.value);
  render();
});

els.reservationDialog.addEventListener("close", () => {
  if (els.reservationDialog.returnValue === "submit") {
    alert("Demo request saved. In production, this creates a booking lead and referral record.");
  }
});

els.premiumButton.addEventListener("click", () => {
  alert("Premium removes ads and unlocks personal court notes, watchlists, and verification history.");
});

render();
