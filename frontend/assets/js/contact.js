document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('contact-form');
    const statusMsg = document.getElementById('form-status');

    if (form) {
        form.addEventListener('submit', async (e) => {
            e.preventDefault();
            const formData = new FormData(form);
            const data = Object.fromEntries(formData);
            
            const btn = form.querySelector('button');
            btn.textContent = 'Sending...';
            btn.disabled = true;

            try {
                const response = await fetch('/contact', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify(data)
                });
                
                const result = await response.json();
                
                if (response.ok) {
                    form.reset();
                    statusMsg.textContent = result.message;
                    statusMsg.style.color = 'var(--accent-color)';
                } else {
                    statusMsg.textContent = 'Failed to send message. Please ensure all fields are filled.';
                    statusMsg.style.color = 'red';
                }
            } catch (err) {
                statusMsg.textContent = 'An error occurred. Please try again later.';
                statusMsg.style.color = 'red';
            } finally {
                btn.textContent = 'Send Message';
                btn.disabled = false;
            }
        });
    }
});
