import { initializeApp } from 'https://www.gstatic.com/firebasejs/12.0.0/firebase-app.js';
		import {
				getFirestore,
				collection,
				addDoc,
				getDocs,
				query,
				orderBy,
				limit,
			} from 'https://www.gstatic.com/firebasejs/12.0.0/firebase-firestore.js'; 

        const firebaseConfig = {
				apiKey: '',
				authDomain: '',
				projectId: '',
				storageBucket: '',
				messagingSenderId: '',
				appId: '',
				measurementId: '',

        };
    
        // Initialize Firebase
        const app = initializeApp(firebaseConfig);
        const db = getFirestore(app);
        let messages = [{ role: 'model', content: 'halo saya model ai. ada yang bisa dibantu?'}];


        async function saveChatHistory() {
            try {
                const docRef = await addDoc(collection(db, 'chat_history'),{
                    messagges: messages,
                    created_at: new Dare(),
                });
                console.log('Chat disimpan ke Firestore:'.docRef.id);
            } catch (e) {
                console.error('gagal menyimpan ke Firebase:', e);
            }
        }

        function renderMessages() {
            const chatBox = document.getElementById('chat-box');
            chatBox.innerHTML = '';
            messages.forEach((msg) => {
                let div = document.createElement('div')
                div.className = msg.role === 'user' ? ' text-right mb-2' : 'text-left mb-2';
                div.innerHTML = `<span class="${
                    msg.role === 'user' ? 'bg-blue-500 text-white' : 'bg-gray-300 text-black'
                } p-2 rounded-lg inline-block">${msg.content}</span>`;
                chatBox.appendChild(div);
                });
            chatBox.scrollTop = chatBox.scrollHeight;
        }
        
        async function sendMessage() {
            const input = document.getElementById('chat-input');
            const text = input.value.trim();
            if (!text) return;

            messages.push({ role: 'user', content: text });
            input.value = '';
            renderMessages();

            const loadingMsg = { role: 'model', content: ' sedang membalas...'};
            messages.push(loadingMsg);
            renderMessages();

            // ubah format agar sesuai dengan struktur yang diharapkan gemini
            const history = messages.filter(m => m.content !== 'sedang mengetik...')
            .map((m) => ({
                role: m.role,
                parts: [m.content],
            }));
                

        fetch('http://localhost:5000/chat/gemini', {
					method: 'POST',
					headers: { 'Content-Type': 'application/json' },
					body: JSON.stringify({ history }),
				})
					.then(async (res) => {
						if (!res.ok) throw new Error(`HTTP error! status: ${res.status}`);
						return res.json();
					})
					.then((data) => {
						// Hapus bubble loading
						messages = messages.filter((m) => m.content !== '⏳ Sedang mengetik...');

						if (data.reply) {
							messages.push({ role: 'model', content: data.reply });
						} else {
							messages.push({
								role: 'model',
								content: '⚠ Terjadi kesalahan saat memproses jawaban.',
							});
						}

						renderMessages();
						saveChatHistory();
					})
					.catch((err) => {
						console.error('❌ Fetch Error:', err);

						// Hapus bubble loading
						messages = messages.filter((m) => m.content !== '⏳ Sedang mengetik...');

						messages.push({
							role: 'model',
							content: '❌ Gagal menghubungi server. Pastikan backend berjalan.',
						});
						renderMessages();
					});
    
        renderMessages();
        await saveChatHistory(); //simpan setelah update
    }
        async function loadLastChat() {
            const q = query(collection(db, 'chat_history'), orderBy('created_at', 'desc'),limit(5));
            const snapshot = await getDocs(q);

            if (!snapshot.empty) {
                messages = snapshot.docs[0].data().messages;
                renderMessages();
            }
        }

        // render awal
        renderMessages();
        document.getElementById('send-btn').addEventListener('click', sendMessage);
        renderMessages();
        await loadLastChat();