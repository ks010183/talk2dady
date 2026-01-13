import React, { useEffect } from 'react';

const MessageBubble = ({ role, content, ttsUrl }) => {
    // Auto‑play TTS when a bot message arrives
    useEffect(() => {
        if (role === 'assistant' && ttsUrl) {
            const audio = new Audio(ttsUrl);
            audio.play();
        }
    }, [role, ttsUrl]);

    const isUser = role === 'user';
    const bubbleClass = isUser ? 'bubble user' : 'bubble bot';

    return (
        <div className={bubbleClass} style={{
            maxWidth: '80%',
            margin: isUser ? '0 0 0 auto' : '0 auto 0 0',
            padding: '0.8rem',
            borderRadius: '1rem',
            backgroundColor: isUser ? '#ffeb3b' : '#e0f7fa',
            color: '#333',
            fontSize: '1.2rem',
        }}>
            {content}
        </div>
    );
};

export default MessageBubble;
