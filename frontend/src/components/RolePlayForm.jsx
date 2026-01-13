import React from 'react';

const RolePlayForm = ({ onSelect }) => {
    const scenarios = [
        { id: 'farm', title: '농장 모험', description: '아기가 농부가 되어 동물들을 돌봐요.' },
        { id: 'space', title: '우주 탐험', description: '우주 비행사가 되어 별을 찾아요.' },
        { id: 'pirate', title: '해적 모험', description: '해적선에 올라 보물을 찾아요.' },
    ];

    return (
        <div className="roleplay-form" style={{
            border: '2px solid #ffcc80',
            borderRadius: '1rem',
            padding: '1rem',
            margin: '1rem 0',
            background: 'linear-gradient(135deg, #fff3e0, #ffe0b2)',
        }}>
            <h2 style={{ fontSize: '1.5rem', marginBottom: '0.5rem' }}>상황극 선택</h2>
            {scenarios.map(s => (
                <button
                    key={s.id}
                    onClick={() => onSelect(s.id)}
                    style={{
                        display: 'block',
                        width: '100%',
                        margin: '0.5rem 0',
                        padding: '0.8rem',
                        fontSize: '1.2rem',
                        backgroundColor: '#ffeb3b',
                        border: 'none',
                        borderRadius: '0.5rem',
                        cursor: 'pointer',
                    }}
                >
                    {s.title}: {s.description}
                </button>
            ))}
        </div>
    );
};

export default RolePlayForm;
