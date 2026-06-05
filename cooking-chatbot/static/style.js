const root = document.documentElement;
const themeToggle = document.querySelector('[data-theme-toggle]');
const chatForm = document.getElementById('chatForm');
const questionInput = document.getElementById('questionInput');
const chatMessages = document.getElementById('chatMessages');
const promptButtons = document.querySelectorAll('.prompt-btn');

let theme = window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
root.setAttribute('data-theme', theme);

if (themeToggle) {
  themeToggle.addEventListener('click', () => {
    theme = theme === 'dark' ? 'light' : 'dark';
    root.setAttribute('data-theme', theme);
  });
}

promptButtons.forEach((btn) => {
  btn.addEventListener('click', () => {
    questionInput.value = btn.dataset.prompt || '';
    questionInput.focus();
  });
});

chatForm.addEventListener('submit', async (e) => {
  e.preventDefault();
  const question = questionInput.value.trim();
  if (!question) return;

  appendMessage(question, 'user-message');
  questionInput.value = '';

  const typing = appendTyping();

  try {
    const res = await fetch('http://127.0.0.1:5001/search', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        query: question
})
    });

    const data = await res.json();
    typing.remove();
    appendMessage(
        data.ai_response || 'No answer returned.',
        'bot-message'
);
  } catch (err) {
    typing.remove();
    appendMessage('Frontend works, but the backend is not connected yet.', 'bot-message');
  }
});

function appendMessage(text, className) {
  const el = document.createElement('div');
  el.className = `chat-message ${className}`;
  el.textContent = text;
  chatMessages.appendChild(el);
  scrollBottom();
}

function appendTyping() {
  const el = document.createElement('div');
  el.className = 'chat-message bot-message';
  el.textContent = 'CookHelp AI is thinking...';
  chatMessages.appendChild(el);
  scrollBottom();
  return el;
}

function scrollBottom() {
  chatMessages.scrollTop = chatMessages.scrollHeight;
}