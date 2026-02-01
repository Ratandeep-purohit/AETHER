import React from 'react'
import ReactDOM from 'react-dom/client'
import { BrowserRouter } from 'react-router-dom'
import { Toaster } from 'react-hot-toast'
import App from './App'
import './index.css'

ReactDOM.createRoot(document.getElementById('root')).render(
    <React.StrictMode>
        <BrowserRouter>
            <App />
            <Toaster
                position="top-right"
                toastOptions={{
                    duration: 4000,
                    style: {
                        background: 'rgba(26, 26, 26, 0.95)',
                        color: '#fff',
                        border: '1px solid rgba(0, 240, 255, 0.3)',
                        backdropFilter: 'blur(12px)',
                    },
                    success: {
                        iconTheme: {
                            primary: '#00ff88',
                            secondary: '#0a0a0a',
                        },
                    },
                    error: {
                        iconTheme: {
                            primary: '#ff003c',
                            secondary: '#0a0a0a',
                        },
                    },
                }}
            />
        </BrowserRouter>
    </React.StrictMode>,
)
