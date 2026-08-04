// const pages = ['home', 'skin', 'transform', 'guidance', 'signin'];
// function show(name) {
//   pages.forEach(p => {
//     const pageEl = document.getElementById('page-' + p);
//     if (pageEl) pageEl.classList.toggle('active', p === name);
//     const navEl = document.getElementById('nav-' + p);
//     if (navEl) navEl.classList.toggle('active', p === name);
//   });
//   window.scrollTo(0, 0);
// }

// // Logout from navigation
// async function logoutNavUser() {
//   try {
//     console.log('[LOGOUT] Attempting to log out...');
//     const res = await fetch('/logout', {
//       method: 'POST',
//       headers: { 'Content-Type': 'application/json' },
//       credentials: 'same-origin'
//     });
//     const data = await res.json();
//     console.log('[LOGOUT] Response:', data);
//     if (res.ok) {
//       console.log('[LOGOUT] Success, redirecting to home');
//       // Small delay to ensure session is cleared
//       setTimeout(() => {
//         window.location.href = '/';
//       }, 200);
//     } else {
//       console.error('[LOGOUT] Failed');
//       alert('Logout failed');
//     }
//   } catch (err) {
//     console.error('[LOGOUT] Error:', err);
//     alert('Logout failed');
//   }
// }

// const themeBtn = document.getElementById('themeBtn');
// const html = document.documentElement;

// function applyTheme(theme) {
//   html.dataset.theme = theme;

//   const sunIcon = themeBtn?.querySelector('.sun-icon');
//   const moonIcon = themeBtn?.querySelector('.moon-icon');

//   if (sunIcon && moonIcon) {
//     sunIcon.style.display = theme === 'dark' ? 'none' : 'block';
//     moonIcon.style.display = theme === 'dark' ? 'block' : 'none';
//   }
// }

// // Load saved theme on every page load
// const savedTheme = localStorage.getItem('theme') || html.dataset.theme || 'light';
// applyTheme(savedTheme);

// if (themeBtn) {
//   themeBtn.onclick = () => {
//     const currentTheme = html.dataset.theme === 'dark' ? 'dark' : 'light';
//     const nextTheme = currentTheme === 'dark' ? 'light' : 'dark';
//     localStorage.setItem('theme', nextTheme);
//     applyTheme(nextTheme);
//   };
// }

// // Profile menu toggle
// const profileBtn = document.getElementById('profileBtn');
// const profileMenuContainer = document.querySelector('.profile-menu-container');
// if (profileBtn) {
//   profileBtn.onclick = (e) => {
//     e.stopPropagation();
//     if (profileMenuContainer) {
//       profileMenuContainer.classList.toggle('open');
//     }
//   };
// }

// // Close profile menu when clicking outside
// document.addEventListener('click', (e) => {
//   if (profileMenuContainer && !profileMenuContainer.contains(e.target)) {
//     profileMenuContainer.classList.remove('open');
//   }
// });

// const vid = document.getElementById('bannerVid');
// const scans = [document.getElementById('sc1'), document.getElementById('sc2'), document.getElementById('sc3')];
// const arrow = document.getElementById('arrow');
// function cycle() {
//   scans.forEach(s => { if (s) s.style.opacity = '0'; });
//   setTimeout(() => scans[0] && (scans[0].style.opacity = '1'), 1200);
//   setTimeout(() => scans[0] && (scans[0].style.opacity = '0'), 2500);
//   setTimeout(() => scans[1] && (scans[1].style.opacity = '1'), 2500);
//   setTimeout(() => scans[1] && (scans[1].style.opacity = '0'), 3700);
//   setTimeout(() => scans[2] && (scans[2].style.opacity = '1'), 3700);
//   setTimeout(() => scans[2] && (scans[2].style.opacity = '0'), 4900);
//   setTimeout(() => arrow && arrow.classList.add('show'), 2800);
// }
// if (vid) {
//   vid.addEventListener('ended', () => {
//     vid.currentTime = 0;
//     vid.play();
//     cycle();
//   });
//   cycle();
// }

// function openChat() {
//   const chatBox = document.getElementById('chatBox');
//   if (chatBox) chatBox.classList.add('open');
// }
// function closeChat() {
//   const chatBox = document.getElementById('chatBox');
//   if (chatBox) chatBox.classList.remove('open');
// }

// const chatIn = document.getElementById('chatIn');
// const chatMsgs = document.getElementById('chatMsgs');
// function addMsg(text, type) {
//   if (!chatMsgs) return null;
//   const div = document.createElement('div');
//   div.className = 'msg ' + type;
//   div.textContent = text;
//   chatMsgs.appendChild(div);
//   chatMsgs.scrollTop = chatMsgs.scrollHeight;
//   return div;
// }


// function addTyping() {
//   const div = document.createElement('div');
//   div.className = 'msg bot typing';
//   div.innerHTML = '<span class="dot"></span><span class="dot"></span><span class="dot"></span>';
//   chatMsgs.appendChild(div);
//   chatMsgs.scrollTop = chatMsgs.scrollHeight;
//   return div;
// }
// async function sendChat(prefilledText = null) {
//   const text = (prefilledText ?? chatIn.value).trim();
//   if (!text) return;

//   addMsg(text, 'usr');
//   chatIn.value = '';
//   const typing = addTyping();

//   try {
//     const res = await fetch('/chat', {
//       method: 'POST',
//       headers: { 'Content-Type': 'application/json' },
//       credentials: 'same-origin',
//       body: JSON.stringify({ q: text })
//     });

//     const data = await res.json();
//     typing.remove();
//     addMsg(data.answer || 'No response from AI.', 'bot');

//     if (data.saved_to_profile) {
//       addMsg('Your routine has been saved to your profile.', 'bot');
//     }
//   } catch (err) {
//     typing.remove();
//     addMsg('Could not reach the server. Please try again.', 'bot');
//   }
// }
// const chatSend = document.getElementById('chatSend');
// if (chatSend) chatSend.onclick = sendChat;
// if (chatIn) chatIn.addEventListener('keydown', e => { if (e.key === 'Enter') sendChat(); });

// const navToggle = document.getElementById('navToggle');
// const navLinks = document.getElementById('navLinks');
// if (navToggle && navLinks) navToggle.onclick = () => navLinks.classList.toggle('open');

// const registerForm = document.getElementById('registerForm');
// const signinForm = document.getElementById('signinForm');
// const startCamBtn = document.getElementById('startCamBtn');
// const retakeBtn = document.getElementById('retakeBtn');
// const confirmBtn = document.getElementById('confirmBtn');
// const cameraVideo = document.getElementById('cameraVideo');
// const captureCanvas = document.getElementById('captureCanvas');
// const photoPreview = document.getElementById('photoPreview');
// const photoData = document.getElementById('photoData');
// const photoConfirmed = document.getElementById('photoConfirmed');
// const cameraError = document.getElementById('cameraError');
// let stream = null;

// function showCameraError(message) {
//   if (cameraError) {
//     cameraError.textContent = message;
//     cameraError.style.display = 'block';
//   }
// }
// function hideCameraError() {
//   if (cameraError) cameraError.style.display = 'none';
// }
// async function openCamera() {
//   try {
//     hideCameraError();
//     if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) return showCameraError('Your browser does not support camera access.');
//     stream = await navigator.mediaDevices.getUserMedia({ video: { facingMode: 'user', width: { ideal: 1280 }, height: { ideal: 720 } }, audio: false });
//     cameraVideo.srcObject = stream;
//     cameraVideo.style.display = 'block';
//     photoPreview.style.display = 'none';
//     startCamBtn.style.display = 'none';
//     retakeBtn.style.display = 'inline-flex';
//     confirmBtn.style.display = 'inline-flex';
//     photoConfirmed.value = '0';
//   } catch (err) {
//     showCameraError('Camera permission is required to take a photo.');
//   }
// }
// function stopCamera() {
//   if (stream) {
//     stream.getTracks().forEach(track => track.stop());
//     stream = null;
//   }
// }
// function captureFrame() {
//   const w = cameraVideo.videoWidth || 1280;
//   const h = cameraVideo.videoHeight || 720;
//   captureCanvas.width = w;
//   captureCanvas.height = h;
//   const ctx = captureCanvas.getContext('2d');
//   ctx.drawImage(cameraVideo, 0, 0, w, h);
//   const dataUrl = captureCanvas.toDataURL('image/jpeg', 0.92);
//   photoPreview.src = dataUrl;
//   photoPreview.style.display = 'block';
//   photoData.value = dataUrl;
//   photoConfirmed.value = '1';
//   stopCamera();
//   cameraVideo.style.display = 'none';
//   hideCameraError();
// }
// function retakePhoto() {
//   photoData.value = '';
//   photoConfirmed.value = '0';
//   photoPreview.style.display = 'none';
//   hideCameraError();
//   openCamera();
// }
// if (startCamBtn) startCamBtn.onclick = openCamera;
// if (confirmBtn) confirmBtn.onclick = captureFrame;
// if (retakeBtn) retakeBtn.onclick = retakePhoto;

// const uploadFileBtn = document.getElementById('uploadFileBtn');
// const photoUploadInput = document.getElementById('photoUploadInput');
// if (uploadFileBtn) uploadFileBtn.onclick = () => photoUploadInput.click();

// if (photoUploadInput) {
//   photoUploadInput.addEventListener('change', (e) => {
//     const file = e.target.files[0];
//     if (!file) return;
//     if (file.size > 5 * 1024 * 1024) return showCameraError('File size must be less than 5MB.');
//     if (!file.type.startsWith('image/')) return showCameraError('Please select a valid image file.');
//     const reader = new FileReader();
//     reader.onload = (event) => {
//       const dataUrl = event.target.result;
//       photoPreview.src = dataUrl;
//       photoPreview.style.display = 'block';
//       photoData.value = dataUrl;
//       photoConfirmed.value = '1';
//       stopCamera();
//       cameraVideo.style.display = 'none';
//       startCamBtn.style.display = 'inline-flex';
//       uploadFileBtn.style.display = 'inline-flex';
//       retakeBtn.style.display = 'inline-flex';
//       confirmBtn.style.display = 'none';
//       hideCameraError();
//     };
//     reader.readAsDataURL(file);
//   });
// }

// if (registerForm) {
//   registerForm.addEventListener('submit', async e => {
//     e.preventDefault();
//     const fd = new FormData(registerForm);
//     const data = Object.fromEntries(fd.entries());

//     try {
//       console.log('[REGISTER] Attempting registration...');
//       const res = await fetch('/register', {
//         method: 'POST',
//         headers: { 'Content-Type': 'application/json' },
//         body: JSON.stringify(data),
//         credentials: 'same-origin'
//       });

//       const out = await res.json();
//       console.log('[REGISTER] Response:', out);
//       console.log('[REGISTER] Response status:', res.ok);
      
//       if (res.ok) {
//         console.log('[REGISTER] Registration successful, user:', out.user);
//         console.log('[REGISTER] Redirecting to:', out.redirect);
//         // Small delay to ensure session cookie is set
//         setTimeout(() => {
//           window.location.href = out.redirect || '/';
//         }, 100);
//       } else {
//         alert(out.error || 'Registration failed. Please check your information.');
//       }
//     } catch (err) {
//       console.error('Registration error:', err);
//       alert('An error occurred during registration. Please try again.');
//     }
//   });
// }

// if (signinForm) {
//   signinForm.addEventListener('submit', async e => {
//     e.preventDefault();
//     const fd = new FormData(signinForm);
//     const data = Object.fromEntries(fd.entries());

//     try {
//       console.log('[SIGNIN] Attempting login...');
//       const res = await fetch('/login', {
//         method: 'POST',
//         headers: { 'Content-Type': 'application/json' },
//         body: JSON.stringify(data),
//         credentials: 'same-origin'
//       });

//       const out = await res.json();
//       console.log('[SIGNIN] Response:', out);
//       console.log('[SIGNIN] Response status:', res.ok);
      
//       if (res.ok) {
//         console.log('[SIGNIN] Login successful, user:', out.user);
//         console.log('[SIGNIN] Redirecting to:', out.redirect);
//         // Small delay to ensure session cookie is set
//         setTimeout(() => {
//           window.location.href = out.redirect || '/';
//         }, 100);
//       } else {
//         alert(out.error || 'Login failed. Please check your credentials.');
//       }
//     } catch (err) {
//       console.error('Login error:', err);
//       alert('An error occurred during login. Please try again.');
//     }
//   });
// }


// //Skin Scan (shared helpers)
// let skinScanStream = null;

// async function startSkinScanCamera(videoEl) {
//   try {
//     skinScanStream = await navigator.mediaDevices.getUserMedia({
//       video: { facingMode: 'user', width: { ideal: 640 }, height: { ideal: 480 } },
//       audio: false
//     });
//     videoEl.srcObject = skinScanStream;
//     videoEl.style.display = 'block';
//     return true;
//   } catch (err) {
//     console.error('[SKINSCAN] Camera error:', err);
//     return false;
//   }
// }

// function stopSkinScanCamera(videoEl) {
//   if (skinScanStream) {
//     skinScanStream.getTracks().forEach(t => t.stop());
//     skinScanStream = null;
//   }
//   if (videoEl) videoEl.style.display = 'none';
// }

// function captureSkinScanFrame(videoEl, canvasEl) {
//   const w = videoEl.videoWidth || 640;
//   const h = videoEl.videoHeight || 480;
//   canvasEl.width = w;
//   canvasEl.height = h;
//   const ctx = canvasEl.getContext('2d');
//   ctx.drawImage(videoEl, 0, 0, w, h);
//   return canvasEl.toDataURL('image/jpeg', 0.9);
// }

// async function runSkinScan(dataUrl) {
//   const res = await fetch('/skin_scan', {
//     method: 'POST',
//     headers: { 'Content-Type': 'application/json' },
//     credentials: 'same-origin',
//     body: JSON.stringify({ photo_data: dataUrl })
//   });
//   const out = await res.json();
//   if (!res.ok) throw new Error(out.error || 'Scan failed');
//   return out;
// }

// function renderSkinConcerns(concerns, container) {
//   if (!container) return;
//   if (!concerns || !concerns.length) {
//     container.innerHTML = '<p>No scan results yet.</p>';
//     return;
//   }
//   container.innerHTML = concerns.map(c => {
//     const cls = c.detected === true ? 'concern detected' : c.detected === false ? 'concern clear' : 'concern info';
//     return `<div class="${cls}"><span class="concern-label">${c.label}</span><span class="concern-note">${c.note}</span></div>`;
//   }).join('');
// }

// // Chat widget scan button
// const chatScanBtn = document.getElementById('chatScanBtn');
// const chatScanVideo = document.getElementById('chatScanVideo');
// const chatScanCanvas = document.getElementById('chatScanCanvas');

// if (chatScanBtn) {
//   chatScanBtn.addEventListener('click', async () => {
//     if (chatScanVideo.style.display === 'block') {
//       const dataUrl = captureSkinScanFrame(chatScanVideo, chatScanCanvas);
//       stopSkinScanCamera(chatScanVideo);
//       chatScanBtn.textContent = ' Scan';

//       const typing = addTyping();
//       try {
//         const result = await runSkinScan(dataUrl);
//         typing.remove();
//         addMsg(result.summary, 'bot');

//         const followUpTyping = addTyping();
//         followUpTyping.remove();
//         sendChat(`Based on this skin scan: ${result.summary} Give me a personalized AM and PM skincare routine.`);
//       } catch (err) {
//         typing.remove();
//         addMsg('Sorry, the skin scan failed. Please try again.', 'bot');
//       }
//     } else {
//       const ok = await startSkinScanCamera(chatScanVideo);
//       chatScanBtn.textContent = ok ? '✓ Capture' : ' Scan';
//       if (!ok) addMsg('Camera access is needed for a skin scan.', 'bot');
//     }
//   });
// }

// //Skin page scan widget
// const skinScanBtn = document.getElementById('skinScanBtn');
// const skinScanVideo = document.getElementById('skinScanVideo');
// const skinScanCanvas = document.getElementById('skinScanCanvas');
// const skinScanResults = document.getElementById('skinScanResults');
// const skinScanStatus = document.getElementById('skinScanStatus');

// if (skinScanBtn) {
//   skinScanBtn.addEventListener('click', async () => {
//     if (skinScanVideo.style.display === 'block') {
//       const dataUrl = captureSkinScanFrame(skinScanVideo, skinScanCanvas);
//       stopSkinScanCamera(skinScanVideo);
//       skinScanBtn.textContent = 'Scan now';
//       if (skinScanStatus) skinScanStatus.textContent = 'Analyzing...';

//       try {
//         const result = await runSkinScan(dataUrl);
//         renderSkinConcerns(result.concerns, skinScanResults);
//         if (skinScanStatus) skinScanStatus.textContent = 'Scan complete.';
//       } catch (err) {
//         if (skinScanStatus) skinScanStatus.textContent = 'Scan failed. Please try again.';
//       }
//     } else {
//       const ok = await startSkinScanCamera(skinScanVideo);
//       if (ok) {
//         skinScanBtn.textContent = 'Capture & Analyze';
//         if (skinScanStatus) skinScanStatus.textContent = 'Position your face in frame, then click Capture.';
//       } else if (skinScanStatus) {
//         skinScanStatus.textContent = 'Camera access denied.';
//       }
//     }
//   });
// }

const pages = ['home', 'skin', 'transform', 'guidance', 'signin'];
function show(name) {
  pages.forEach(p => {
    const pageEl = document.getElementById('page-' + p);
    if (pageEl) pageEl.classList.toggle('active', p === name);
    const navEl = document.getElementById('nav-' + p);
    if (navEl) navEl.classList.toggle('active', p === name);
  });
  window.scrollTo(0, 0);
}

async function logoutNavUser() {
  try {
    const res = await fetch('/logout', { method: 'POST', headers: { 'Content-Type': 'application/json' }, credentials: 'same-origin' });
    const data = await res.json();
    if (res.ok) setTimeout(() => { window.location.href = '/'; }, 200);
    else alert('Logout failed');
  } catch { alert('Logout failed'); }
}

// Theme
const themeBtn = document.getElementById('themeBtn');
const html = document.documentElement;
function applyTheme(theme) {
  html.dataset.theme = theme;
  const sunIcon = themeBtn?.querySelector('.sun-icon');
  const moonIcon = themeBtn?.querySelector('.moon-icon');
  if (sunIcon && moonIcon) {
    sunIcon.style.display = theme === 'dark' ? 'none' : 'block';
    moonIcon.style.display = theme === 'dark' ? 'block' : 'none';
  }
}
const savedTheme = localStorage.getItem('theme') || html.dataset.theme || 'light';
applyTheme(savedTheme);
if (themeBtn) {
  themeBtn.onclick = () => {
    const next = html.dataset.theme === 'dark' ? 'light' : 'dark';
    localStorage.setItem('theme', next);
    applyTheme(next);
  };
}

// Profile menu
const profileBtn = document.getElementById('profileBtn');
const profileMenuContainer = document.querySelector('.profile-menu-container');
if (profileBtn) {
  profileBtn.onclick = (e) => { e.stopPropagation(); profileMenuContainer?.classList.toggle('open'); };
}
document.addEventListener('click', (e) => {
  if (profileMenuContainer && !profileMenuContainer.contains(e.target)) profileMenuContainer.classList.remove('open');
});

// Banner video scan labels
const vid = document.getElementById('bannerVid');
const scans = [document.getElementById('sc1'), document.getElementById('sc2'), document.getElementById('sc3')];
const arrow = document.getElementById('arrow');
function cycle() {
  scans.forEach(s => { if (s) s.style.opacity = '0'; });
  setTimeout(() => scans[0] && (scans[0].style.opacity = '1'), 1200);
  setTimeout(() => scans[0] && (scans[0].style.opacity = '0'), 2500);
  setTimeout(() => scans[1] && (scans[1].style.opacity = '1'), 2500);
  setTimeout(() => scans[1] && (scans[1].style.opacity = '0'), 3700);
  setTimeout(() => scans[2] && (scans[2].style.opacity = '1'), 3700);
  setTimeout(() => scans[2] && (scans[2].style.opacity = '0'), 4900);
  setTimeout(() => arrow && arrow.classList.add('show'), 2800);
}
if (vid) { vid.addEventListener('ended', () => { vid.currentTime = 0; vid.play(); cycle(); }); cycle(); }

// Chat open/close
function openChat() { document.getElementById('chatBox')?.classList.add('open'); }
function closeChat() { document.getElementById('chatBox')?.classList.remove('open'); }

// Chat messaging
const chatIn = document.getElementById('chatIn');
const chatMsgs = document.getElementById('chatMsgs');

function addMsg(text, type) {
  if (!chatMsgs) return null;
  const div = document.createElement('div');
  div.className = 'msg ' + type;
  div.textContent = text;
  chatMsgs.appendChild(div);
  chatMsgs.scrollTop = chatMsgs.scrollHeight;
  return div;
}

function addTyping() {
  if (!chatMsgs) return null;

  const div = document.createElement('div');
  div.className = 'msg bot typing';

  div.innerHTML = `
    <span class="thinking-text">DERMAI is thinking</span>
    <span class="dot"></span>
    <span class="dot"></span>
    <span class="dot"></span>
  `;

  chatMsgs.appendChild(div);
  chatMsgs.scrollTop = chatMsgs.scrollHeight;

  return div;
}

async function sendChat(prefilledText = null) {
  const input = document.getElementById('chatIn');
  const text = (prefilledText ?? (input ? input.value : '')).trim();
  if (!text) return;

  addMsg(text, 'usr');
  if (input && prefilledText === null) input.value = '';
  const typing = addTyping();

  try {
    const res = await fetch('/chat', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      credentials: 'same-origin',
      body: JSON.stringify({ q: text })
    });
    const data = await res.json();
    typing.remove();
    addMsg(data.answer || 'No response from AI.', 'bot');
    if (data.saved_to_profile) addMsg('Your routine has been saved to your profile.', 'bot');
  } catch {
    typing.remove();
    addMsg('Could not reach the server. Please try again.', 'bot');
  }
}

// Wire send button and Enter key — done after DOM ready
document.addEventListener('DOMContentLoaded', () => {
  const chatSend = document.getElementById('chatSend');
  const chatInput = document.getElementById('chatIn');
  if (chatSend) chatSend.addEventListener('click', () => sendChat());
  if (chatInput) chatInput.addEventListener('keydown', e => { if (e.key === 'Enter') sendChat(); });
});

// Mobile nav toggle
const navToggle = document.getElementById('navToggle');
const navLinks = document.getElementById('navLinks');
if (navToggle && navLinks) navToggle.onclick = () => navLinks.classList.toggle('open');

// Register form
const registerForm = document.getElementById('registerForm');
if (registerForm) {
  registerForm.addEventListener('submit', async e => {
    e.preventDefault();
    const fd = new FormData(registerForm);
    const data = Object.fromEntries(fd.entries());
    try {
      const res = await fetch('/register', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data), credentials: 'same-origin' });
      const out = await res.json();
      if (res.ok) setTimeout(() => { window.location.href = out.redirect || '/'; }, 100);
      else alert(out.error || 'Registration failed. Please check your information.');
    } catch { alert('An error occurred during registration. Please try again.'); }
  });
}

// Sign in form
const signinForm = document.getElementById('signinForm');
if (signinForm) {
  signinForm.addEventListener('submit', async e => {
    e.preventDefault();
    const fd = new FormData(signinForm);
    const data = Object.fromEntries(fd.entries());
    try {
      const res = await fetch('/login', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data), credentials: 'same-origin' });
      const out = await res.json();
      if (res.ok) setTimeout(() => { window.location.href = out.redirect || '/'; }, 100);
      else alert(out.error || 'Login failed. Please check your credentials.');
    } catch { alert('An error occurred during login. Please try again.'); }
  });
}

// Camera helpers (registration)
let stream = null;
const startCamBtn = document.getElementById('startCamBtn');
const retakeBtn = document.getElementById('retakeBtn');
const confirmBtn = document.getElementById('confirmBtn');
const cameraVideo = document.getElementById('cameraVideo');
const captureCanvas = document.getElementById('captureCanvas');
const photoPreview = document.getElementById('photoPreview');
const photoData = document.getElementById('photoData');
const photoConfirmed = document.getElementById('photoConfirmed');
const cameraError = document.getElementById('cameraError');

function showCameraError(message) { if (cameraError) { cameraError.textContent = message; cameraError.style.display = 'block'; } }
function hideCameraError() { if (cameraError) cameraError.style.display = 'none'; }

async function openCamera() {
  try {
    hideCameraError();
    if (!navigator.mediaDevices?.getUserMedia) return showCameraError('Your browser does not support camera access.');
    stream = await navigator.mediaDevices.getUserMedia({ video: { facingMode: 'user', width: { ideal: 1280 }, height: { ideal: 720 } }, audio: false });
    cameraVideo.srcObject = stream;
    cameraVideo.style.display = 'block';
    photoPreview.style.display = 'none';
    startCamBtn.style.display = 'none';
    retakeBtn.style.display = 'inline-flex';
    confirmBtn.style.display = 'inline-flex';
    photoConfirmed.value = '0';
  } catch { showCameraError('Camera permission is required to take a photo.'); }
}

function stopCamera() { if (stream) { stream.getTracks().forEach(t => t.stop()); stream = null; } }

function captureFrame() {
  const w = cameraVideo.videoWidth || 1280, h = cameraVideo.videoHeight || 720;
  captureCanvas.width = w; captureCanvas.height = h;
  captureCanvas.getContext('2d').drawImage(cameraVideo, 0, 0, w, h);
  const dataUrl = captureCanvas.toDataURL('image/jpeg', 0.92);
  photoPreview.src = dataUrl; photoPreview.style.display = 'block';
  photoData.value = dataUrl; photoConfirmed.value = '1';
  stopCamera(); cameraVideo.style.display = 'none'; hideCameraError();
}

function retakePhoto() { photoData.value = ''; photoConfirmed.value = '0'; photoPreview.style.display = 'none'; hideCameraError(); openCamera(); }

if (startCamBtn) startCamBtn.onclick = openCamera;
if (confirmBtn) confirmBtn.onclick = captureFrame;
if (retakeBtn) retakeBtn.onclick = retakePhoto;

const uploadFileBtn = document.getElementById('uploadFileBtn');
const photoUploadInput = document.getElementById('photoUploadInput');
if (uploadFileBtn) uploadFileBtn.onclick = () => photoUploadInput.click();
if (photoUploadInput) {
  photoUploadInput.addEventListener('change', (e) => {
    const file = e.target.files[0];
    if (!file) return;
    if (file.size > 5 * 1024 * 1024) return showCameraError('File size must be less than 5MB.');
    if (!file.type.startsWith('image/')) return showCameraError('Please select a valid image file.');
    const reader = new FileReader();
    reader.onload = (ev) => {
      const dataUrl = ev.target.result;
      photoPreview.src = dataUrl; photoPreview.style.display = 'block';
      photoData.value = dataUrl; photoConfirmed.value = '1';
      stopCamera(); cameraVideo.style.display = 'none';
      startCamBtn.style.display = 'inline-flex'; uploadFileBtn.style.display = 'inline-flex';
      retakeBtn.style.display = 'inline-flex'; confirmBtn.style.display = 'none';
      hideCameraError();
    };
    reader.readAsDataURL(file);
  });
}

// Skin scan shared helpers
let skinScanStream = null;

async function startSkinScanCamera(videoEl) {
  try {
    skinScanStream = await navigator.mediaDevices.getUserMedia({ video: { facingMode: 'user', width: { ideal: 640 }, height: { ideal: 480 } }, audio: false });
    videoEl.srcObject = skinScanStream;
    videoEl.style.display = 'block';
    return true;
  } catch { return false; }
}

function stopSkinScanCamera(videoEl) {
  if (skinScanStream) { skinScanStream.getTracks().forEach(t => t.stop()); skinScanStream = null; }
  if (videoEl) videoEl.style.display = 'none';
}

function captureSkinScanFrame(videoEl, canvasEl) {
  const w = videoEl.videoWidth || 640, h = videoEl.videoHeight || 480;
  canvasEl.width = w; canvasEl.height = h;
  canvasEl.getContext('2d').drawImage(videoEl, 0, 0, w, h);
  return canvasEl.toDataURL('image/jpeg', 0.9);
}

async function runSkinScan(dataUrl) {
  const res = await fetch('/skin_scan', { method: 'POST', headers: { 'Content-Type': 'application/json' }, credentials: 'same-origin', body: JSON.stringify({ photo_data: dataUrl }) });
  const out = await res.json();
  if (!res.ok) throw new Error(out.error || 'Scan failed');
  return out;
}

function renderSkinConcerns(concerns, container) {
  if (!container) return;
  if (!concerns?.length) { container.innerHTML = '<p>No scan results yet.</p>'; return; }
  container.innerHTML = concerns.map(c => {
    const cls = c.detected === true ? 'concern detected' : c.detected === false ? 'concern clear' : 'concern info';
    return `<div class="${cls}"><span class="concern-label">${c.label}</span><span class="concern-note">${c.note}</span></div>`;
  }).join('');
}

// Chat scan button — show summary then ask for routine
const chatScanBtn = document.getElementById('chatScanBtn');
const chatScanVideo = document.getElementById('chatScanVideo');
const chatScanCanvas = document.getElementById('chatScanCanvas');

if (chatScanBtn) {
  chatScanBtn.addEventListener('click', async () => {
    if (chatScanVideo.style.display === 'block') {
      const dataUrl = captureSkinScanFrame(chatScanVideo, chatScanCanvas);
      stopSkinScanCamera(chatScanVideo);
      chatScanBtn.textContent = '⬤ Scan';

      const typing = addTyping();
      try {
        const result = await runSkinScan(dataUrl);
        typing.remove();
        addMsg(result.summary, 'bot');
        // Follow-up routine question
        await sendChat(`Based on my skin scan results: ${result.summary} — please give me a personalized AM and PM skincare routine.`);
      } catch (err) {
        typing.remove();
        addMsg('Skin scan failed — please try again or check your camera.', 'bot');
      }
    } else {
      const ok = await startSkinScanCamera(chatScanVideo);
      chatScanBtn.textContent = ok ? '✓ Capture' : '⬤ Scan';
      if (!ok) addMsg('Camera access is needed for a skin scan.', 'bot');
    }
  });
}

// Skin page scan button
const skinScanBtn = document.getElementById('skinScanBtn');
const skinScanVideo = document.getElementById('skinScanVideo');
const skinScanCanvas = document.getElementById('skinScanCanvas');
const skinScanResults = document.getElementById('skinScanResults');
const skinScanStatus = document.getElementById('skinScanStatus');

if (skinScanBtn) {
  skinScanBtn.addEventListener('click', async () => {
    if (skinScanVideo.style.display === 'block') {
      const dataUrl = captureSkinScanFrame(skinScanVideo, skinScanCanvas);
      stopSkinScanCamera(skinScanVideo);
      skinScanBtn.textContent = 'Scan now';
      if (skinScanStatus) skinScanStatus.textContent = 'Analyzing…';
      try {
        const result = await runSkinScan(dataUrl);
        renderSkinConcerns(result.concerns, skinScanResults);
        if (skinScanStatus) skinScanStatus.textContent = result.summary || 'Scan complete.';
      } catch {
        if (skinScanStatus) skinScanStatus.textContent = 'Scan failed. Please try again.';
      }
    } else {
      const ok = await startSkinScanCamera(skinScanVideo);
      if (ok) {
        skinScanBtn.textContent = 'Capture & Analyze';
        if (skinScanStatus) skinScanStatus.textContent = 'Position your face in frame, then click Capture.';
      } else if (skinScanStatus) {
        skinScanStatus.textContent = 'Camera access denied.';
      }
    }
  });
}