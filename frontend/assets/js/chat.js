document.addEventListener('DOMContentLoaded', () => {
    // Append chat widget to body
    const chatHTML = `
        <button id="chat-toggle">A</button>
        <div id="chat-widget">
            <div id="chat-header">
                <span>Luxe-Bot Concierge</span>
                <button id="chat-close" style="background:none;border:none;color:white;">&times;</button>
            </div>
            <div id="chat-messages">
                <div class="message agent">Welcome to Aura. How may I assist you today?</div>
            </div>
            <div id="chat-input-container">
                <input type="text" id="chat-input" placeholder="Inquire about our collection..." />
                <button id="chat-send">Send</button>
            </div>
        </div>
    `;
    
    document.body.insertAdjacentHTML('beforeend', chatHTML);

    const toggleBtn = document.getElementById('chat-toggle');
    const widget = document.getElementById('chat-widget');
    const closeBtn = document.getElementById('chat-close');
    const sendBtn = document.getElementById('chat-send');
    const input = document.getElementById('chat-input');
    const messages = document.getElementById('chat-messages');

    // Re-bind cursor logic for new buttons
    const cursor = document.querySelector('.custom-cursor');
    [toggleBtn, closeBtn, sendBtn].forEach(el => {
        el.addEventListener('mouseenter', () => cursor && cursor.classList.add('hover'));
        el.addEventListener('mouseleave', () => cursor && cursor.classList.remove('hover'));
    });

    function toggleChat() {
        widget.classList.toggle('active');
    }

    toggleBtn.addEventListener('click', toggleChat);
    closeBtn.addEventListener('click', toggleChat);

    async function sendMessage() {
        const text = input.value.trim();
        if (!text) return;

        // Add user message
        const userMsg = document.createElement('div');
        userMsg.className = 'message user';
        userMsg.textContent = text;
        messages.appendChild(userMsg);

        input.value = '';
        messages.scrollTop = messages.scrollHeight;

        try {
            // we assume frontend and backend are served from the same domain in production
            // for local dev we might need the full URL, but we'll try relative first 
            // since we are mounting frontend in main.py
            const response = await fetch('/chat', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ user_message: text })
            });
            const data = await response.json();

            const agentMsg = document.createElement('div');
            agentMsg.className = 'message agent';
            agentMsg.textContent = data.agent_response;
            messages.appendChild(agentMsg);
        } catch (error) {
            console.error('Chat error:', error);
            const errorMsg = document.createElement('div');
            errorMsg.className = 'message agent';
            errorMsg.textContent = 'Apologies, our concierge service is currently unavailable.';
            messages.appendChild(errorMsg);
        }
        
        messages.scrollTop = messages.scrollHeight;
    }

    sendBtn.addEventListener('click', sendMessage);
    input.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') sendMessage();
    });
});
