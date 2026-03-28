import React, { useState } from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { AnimatePresence } from 'motion/react';
import Login from './components/Login';
import Register from './components/Register';
import VoterIdDisplay from './components/VoterIdDisplay';
import AuthLayout from './components/AuthLayout';
import Toast from './components/Toast';
import VotingWelcome from './components/VotingWelcome';

export default function App() {
  const [toast, setToast] = useState<{ message: string; type: 'success' | 'error' } | null>(null);

  const showToast = (message: string, type: 'success' | 'error') => {
    setToast({ message, type });
  };

  return (
    <Router>
      <div className="font-sans antialiased text-gray-900">
        <Routes>
          <Route 
            path="/login" 
            element={
              <AuthLayout>
                <Login onToast={showToast} />
              </AuthLayout>
            } 
          />
          <Route 
            path="/register" 
            element={
              <AuthLayout>
                <Register onToast={showToast} />
              </AuthLayout>
            } 
          />
          <Route 
            path="/voter-id" 
            element={
              <AuthLayout>
                <VoterIdDisplay />
              </AuthLayout>
            } 
          />
          <Route path="/welcome" element={<VotingWelcome />} />
          <Route 
            path="/" 
            element={<Navigate to="/login" replace />} 
          />
          <Route path="*" element={<Navigate to="/login" replace />} />
        </Routes>

        <AnimatePresence>
          {toast && (
            <Toast 
              message={toast.message} 
              type={toast.type} 
              onClose={() => setToast(null)} 
            />
          )}
        </AnimatePresence>
      </div>
    </Router>
  );
}
