import React, { useState, useEffect, useRef } from 'react';
import axios from 'axios';
import MessageBubble from './MessageBubble';
import StoryCard from './StoryCard';
import RolePlayForm from './RolePlayForm';

const ChatWindow = () => {
    const [messages, setMessages] = useState([]);
    const [input, setInput] = useState('');
    const [listening, setListening] = useState(false);
    const recognitionRef = useRef(null);

    // Initialize Web Speech API
    useEffect(() => {
        const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
        if (SpeechRecognition) {
            const recognizer = new SpeechRecognition();
            recognizer.lang = 'ko-KR';
            recognizer.interimResults = true;
            recognizer.onresult = (e) => {
                const transcript = Array.from(e.results)
                    .map(r => r[0].transcript)
                    .join('');
                setInput(transcript);
            };
            recognizer.onend = () => setListening(false);
            recognitionRef.current = recognizer;
        }
    }, []);

    const toggleListening = () => {
        if (!recognitionRef.current) return;
        if (listening) {
            recognitionRef.current.stop();
        } else {
            recognitionRef.current.start();
            setListening(true);
        }
    };

    const sendMessage = async () => {
        if (!input.trim()) return;
        const userMsg = { role: 'user', content: input };
        setMessages(prev => [...prev, userMsg]);
        setInput('');
        try {
            const resp = await axios.post('/api/chat', { message: userMsg.content, mode: 'dialog' });
            const botMsg = { role: 'assistant', content: resp.data.text, ttsUrl: resp.data.tts_url };
            setMessages(prev => [...prev, botMsg]);
        } catch (err) {
            console.error(err);
        }
    };

    const handleKey = (e) => {
        if (e.key === 'Enter') sendMessage();
    };

    return (
        <div className="chat-window">
            <div className="messages" style={{ overflowY: 'auto', flexGrow: 1 }}>
                {messages.map((msg, idx) => (
                    <MessageBubble key={idx} role={msg.role} content={msg.content} ttsUrl={msg.ttsUrl} />
                ))}
            </div>
            <div className="input-area" style={{ display: 'flex', gap: '0.5rem' }}>
                <button onClick={toggleListening} className={listening ? 'mic active' : 'mic'}>🎤</button>
                <input
                    type="text"
                    value={input}
                    onChange={e => setInput(e.target.value)}
                    onKeyDown={handleKey}
                    placeholder="아기와 대화해 보세요..."
                    style={{ flexGrow: 1, fontSize: '1.2rem' }}
                />
                <button onClick={sendMessage} className="send">전송</button>
            </div>
        </div>
    );
};

export default ChatWindow;
