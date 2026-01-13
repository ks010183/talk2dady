import React from 'react';

const StoryCard = ({ title, text, audioUrl }) => {
    const playAudio = () => {
        if (audioUrl) {
            const audio = new Audio(audioUrl);
            audio.play();
        }
    };

    return (
        <div className="story-card" style={{
            border: '2px solid #ffcc80',
            borderRadius: '1rem',
            padding: '1rem',
            margin: '1rem 0',
            background: 'linear-gradient(135deg, #fff3e0, #ffe0b2)',
        }}>
            <h2 style={{ fontSize: '1.5rem', marginBottom: '0.5rem' }}>{title}</h2>
            <p style={{ fontSize: '1.2rem', lineHeight: '1.4' }}>{text}</p>
            {audioUrl && (
                <button onClick={playAudio} style={{ marginTop: '0.5rem', fontSize: '1rem' }}>
                    🔊 듣기
                </button>
            )}
        </div>
    );
};

export default StoryCard;
