// SPDX-FileCopyrightText: Copyright (C) Arduino s.r.l. and/or its affiliated companies
//
// SPDX-License-Identifier: MPL-2.0

let errorContainer = document.getElementById('error-container');
const recentDetectionsElement = document.getElementById('recentClassifications');
const feedbackContentElement = document.getElementById('feedback-content');
const MAX_RECENT_SCANS = 5;
let scans = [];

const ui = new WebUI();
ui.on_connect(onUIConnected);
ui.on_disconnect(onUIDisconnected);
ui.on_message('classifications', async message => {
  printClassifications(message);
  renderClasses();
});

// Start the application
initializeConfidenceSlider();
updateFeedback(null);
renderClasses();

// Popover logic
const confidencePopoverText =
  'Minimum confidence score for a result. Lower values show more results but may include false positives.';
const feedbackPopoverText = 'The colour the RGB LED on the board shows: rock red, paper green, scissors blue.';

document.querySelectorAll('.info-btn.confidence').forEach(img => {
  const popover = img.nextElementSibling;
  img.addEventListener('mouseenter', () => {
    popover.textContent = confidencePopoverText;
    popover.style.display = 'block';
  });
  img.addEventListener('mouseleave', () => {
    popover.style.display = 'none';
  });
});

document.querySelectorAll('.info-btn.feedback').forEach(img => {
  const popover = img.nextElementSibling;
  img.addEventListener('mouseenter', () => {
    popover.textContent = feedbackPopoverText;
    popover.style.display = 'block';
  });
  img.addEventListener('mouseleave', () => {
    popover.style.display = 'none';
  });
});

function onUIConnected() {
  if (errorContainer) {
    errorContainer.style.display = 'none';
    errorContainer.textContent = '';
  }
}

function onUIDisconnected() {
  if (errorContainer) {
    errorContainer.textContent = 'Connection to the board lost. Please check the connection.';
    errorContainer.style.display = 'block';
  }
}

// Same mapping as python/main.py and sketch/sketch.ino
const GESTURES = {
  rock: { emoji: '✊', color: '#e53935', name: 'Red' },
  paper: { emoji: '✋', color: '#43a047', name: 'Green' },
  scissors: { emoji: '✌️', color: '#1e88e5', name: 'Blue' },
};
let currentGesture = null;
let lastSeen = 0;

function updateFeedback(gesture) {
  const g = GESTURES[gesture];
  if (g) {
    feedbackContentElement.innerHTML = `
            <div style="font-size:56px;line-height:1">${g.emoji}</div>
            <div style="width:56px;height:56px;border-radius:50%;margin:12px auto;background:${g.color};box-shadow:0 0 24px ${g.color}"></div>
            <p class="detection-text">${gesture}: ${g.name}</p>
        `;
  } else {
    feedbackContentElement.innerHTML = `
            <img src="img/stars.svg" alt="Stars">
            <p class="feedback-text">Show rock, paper or scissors</p>
        `;
  }
}

function printClassifications(newDetection) {
  scans.unshift(newDetection);
  if (scans.length > MAX_RECENT_SCANS) {
    scans.pop();
  }
  try {
    const detections = JSON.parse(newDetection);
    const best = detections
      .filter(d => d.content && GESTURES[d.content.toLowerCase()])
      .sort((a, b) => b.confidence - a.confidence)[0];
    if (best) {
      lastSeen = Date.now();
      const gesture = best.content.toLowerCase();
      if (gesture !== currentGesture) {
        currentGesture = gesture;
        updateFeedback(gesture);
      }
    }
  } catch {
    // ignore malformed messages
  }
}

// The board only sends results when it sees something: clear the colour after a pause
setInterval(() => {
  if (currentGesture && Date.now() - lastSeen > 1500) {
    currentGesture = null;
    updateFeedback(null);
  }
}, 500);

function renderClasses() {
  // Clear the list
  recentDetectionsElement.innerHTML = ``;

  if (scans.length === 0) {
    recentDetectionsElement.innerHTML = `
            <div class="no-recent-scans">
                <img src="./img/no-face.svg">
                Nothing detected yet
            </div>
        `;
    return;
  }

  scans.forEach(iscan => {
    try {
      const iiscan = JSON.parse(iscan);

      if (iiscan.length === 0) {
        return; // Skip empty detection arrays
      }

      iiscan.forEach(scan => {
        const row = document.createElement('div');
        row.className = 'scan-container';

        // Create a container for content and time
        const cellContainer = document.createElement('span');
        cellContainer.className = 'scan-cell-container cell-border';

        // Content (text + icon)
        const contentText = document.createElement('span');
        contentText.className = 'scan-content';
        const value = scan.confidence;
        const result = Math.floor(value * 1000) / 10;
        contentText.innerHTML = `${result}% - ${scan.content}`;

        // Time
        const timeText = document.createElement('span');
        timeText.className = 'scan-content-time';
        timeText.textContent = new Date(scan.timestamp).toLocaleString('it-IT').replace(',', ' -');

        // Append content and time to the container
        cellContainer.appendChild(contentText);
        cellContainer.appendChild(timeText);

        row.appendChild(cellContainer);
        recentDetectionsElement.appendChild(row);
      });
    } catch (e) {
      console.error('Failed to parse scan data:', iscan, e);
      // Display an error in the list itself
      if (recentDetectionsElement.getElementsByClassName('scan-error').length === 0) {
        const errorRow = document.createElement('div');
        errorRow.className = 'scan-error';
        errorRow.textContent = `Error processing detection data. Check console for details.`;
        recentDetectionsElement.appendChild(errorRow);
      }
    }
  });
}

function initializeConfidenceSlider() {
  const confidenceSlider = document.getElementById('confidenceSlider');
  const confidenceInput = document.getElementById('confidenceInput');
  const confidenceResetButton = document.getElementById('confidenceResetButton');

  confidenceSlider.addEventListener('input', updateConfidenceDisplay);
  confidenceInput.addEventListener('input', handleConfidenceInputChange);
  confidenceInput.addEventListener('blur', validateConfidenceInput);
  updateConfidenceDisplay();

  confidenceResetButton.addEventListener('click', e => {
    if (e.target.classList.contains('reset-icon') || e.target.closest('.reset-icon')) {
      resetConfidence();
    }
  });
}

function handleConfidenceInputChange() {
  const confidenceInput = document.getElementById('confidenceInput');
  const confidenceSlider = document.getElementById('confidenceSlider');

  let value = parseFloat(confidenceInput.value);

  if (isNaN(value)) value = 0.5;
  if (value < 0) value = 0;
  if (value > 1) value = 1;

  confidenceSlider.value = value;
  updateConfidenceDisplay();
}

function validateConfidenceInput() {
  const confidenceInput = document.getElementById('confidenceInput');
  let value = parseFloat(confidenceInput.value);

  if (isNaN(value)) value = 0.5;
  if (value < 0) value = 0;
  if (value > 1) value = 1;

  confidenceInput.value = value.toFixed(2);

  handleConfidenceInputChange();
}

function updateConfidenceDisplay() {
  const confidenceSlider = document.getElementById('confidenceSlider');
  const confidenceInput = document.getElementById('confidenceInput');
  const confidenceValueDisplay = document.getElementById('confidenceValueDisplay');
  const sliderProgress = document.getElementById('sliderProgress');

  const value = parseFloat(confidenceSlider.value);
  ui.send_message('override_th', value); // Send confidence to backend
  const percentage = ((value - confidenceSlider.min) / (confidenceSlider.max - confidenceSlider.min)) * 100;

  const displayValue = value.toFixed(2);
  confidenceValueDisplay.textContent = displayValue;

  if (document.activeElement !== confidenceInput) {
    confidenceInput.value = displayValue;
  }

  sliderProgress.style.width = percentage + '%';
  confidenceValueDisplay.style.left = percentage + '%';
}

function resetConfidence() {
  const confidenceSlider = document.getElementById('confidenceSlider');
  const confidenceInput = document.getElementById('confidenceInput');

  confidenceSlider.value = '0.6';
  confidenceInput.value = '0.60';
  updateConfidenceDisplay();
}
