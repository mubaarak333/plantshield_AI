import React, { useState } from 'react';
import { askLLM, generateReport } from '../services/api';
import { Send, Bot, User, FileText, Loader } from 'lucide-react';

const SupportChat = ({ plant }) => {
  const [messages, setMessages] = useState([
    {
      role: 'assistant',
      content: `Hello! I'm your AI energy analyst for ${plant.plant_name}. I can help you understand forecasts, analyze risks, and provide operational insights. What would you like to know?`
    }
  ]);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const [reportLoading, setReportLoading] = useState(false);

  const handleSend = async () => {
    if (!input.trim()) return;

    const userMessage = { role: 'user', content: input };
    setMessages(prev => [...prev, userMessage]);
    setInput('');
    setLoading(true);

    try {
      const response = await askLLM(input, plant.id);
      const assistantMessage = { role: 'assistant', content: response.data.answer };
      setMessages(prev => [...prev, assistantMessage]);
    } catch (error) {
      const errorMessage = { 
        role: 'assistant', 
        content: 'Sorry, I encountered an error. Please try again.' 
      };
      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setLoading(false);
    }
  };

  const handleGenerateReport = async () => {
    setReportLoading(true);
    try {
      const response = await generateReport(plant.id);
      const reportMessage = {
        role: 'assistant',
        content: `📊 **Daily Operations Report**\n\n${response.data.report}`
      };
      setMessages(prev => [...prev, reportMessage]);
    } catch (error) {
      const errorMessage = {
        role: 'assistant',
        content: 'Failed to generate report. Please ensure you have recent forecast and schedule data.'
      };
      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setReportLoading(false);
    }
  };

  const quickQuestions = [
    "Why is tomorrow's forecast lower than today?",
    "What are the main risk factors?",
    "Should I schedule conservatively?",
    "Explain the deviation penalty",
    "What's the weather impact on generation?"
  ];

  return (
    <div className="space-y-6">
      <div className="card">
        <div className="flex items-center justify-between mb-6">
          <div>
            <h2 className="text-2xl font-bold text-gray-900">AI Support Assistant</h2>
            <p className="text-gray-600">Powered by Groq + LLM</p>
          </div>
          <button
            onClick={handleGenerateReport}
            disabled={reportLoading}
            className="btn-primary"
          >
            {reportLoading ? (
              <>
                <Loader className="w-4 h-4 mr-2 inline animate-spin" />
                Generating...
              </>
            ) : (
              <>
                <FileText className="w-4 h-4 mr-2 inline" />
                Generate Daily Report
              </>
            )}
          </button>
        </div>

        {/* Chat Messages */}
        <div className="bg-gray-50 rounded-lg p-4 h-96 overflow-y-auto mb-4 space-y-4">
          {messages.map((message, idx) => (
            <div
              key={idx}
              className={`flex ${message.role === 'user' ? 'justify-end' : 'justify-start'}`}
            >
              <div
                className={`flex items-start max-w-3xl ${
                  message.role === 'user' ? 'flex-row-reverse' : 'flex-row'
                }`}
              >
                <div
                  className={`flex-shrink-0 w-8 h-8 rounded-full flex items-center justify-center ${
                    message.role === 'user'
                      ? 'bg-primary-600 ml-2'
                      : 'bg-purple-600 mr-2'
                  }`}
                >
                  {message.role === 'user' ? (
                    <User className="w-5 h-5 text-white" />
                  ) : (
                    <Bot className="w-5 h-5 text-white" />
                  )}
                </div>
                <div
                  className={`px-4 py-3 rounded-lg ${
                    message.role === 'user'
                      ? 'bg-primary-600 text-white'
                      : 'bg-white border border-gray-200 text-gray-900'
                  }`}
                >
                  <p className="text-sm whitespace-pre-line">{message.content}</p>
                </div>
              </div>
            </div>
          ))}
          {loading && (
            <div className="flex justify-start">
              <div className="flex items-start">
                <div className="flex-shrink-0 w-8 h-8 rounded-full bg-purple-600 mr-2 flex items-center justify-center">
                  <Bot className="w-5 h-5 text-white" />
                </div>
                <div className="px-4 py-3 rounded-lg bg-white border border-gray-200">
                  <div className="flex space-x-2">
                    <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce"></div>
                    <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{ animationDelay: '0.1s' }}></div>
                    <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{ animationDelay: '0.2s' }}></div>
                  </div>
                </div>
              </div>
            </div>
          )}
        </div>

        {/* Quick Questions */}
        <div className="mb-4">
          <p className="text-sm text-gray-600 mb-2">Quick questions:</p>
          <div className="flex flex-wrap gap-2">
            {quickQuestions.map((question, idx) => (
              <button
                key={idx}
                onClick={() => setInput(question)}
                className="text-xs px-3 py-1 bg-gray-100 hover:bg-gray-200 rounded-full text-gray-700 transition-colors"
              >
                {question}
              </button>
            ))}
          </div>
        </div>

        {/* Input */}
        <div className="flex gap-2">
          <input
            type="text"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyPress={(e) => e.key === 'Enter' && handleSend()}
            placeholder="Ask me anything about your plant operations..."
            className="flex-1 input-field"
            disabled={loading}
          />
          <button
            onClick={handleSend}
            disabled={loading || !input.trim()}
            className="btn-primary px-6"
          >
            <Send className="w-5 h-5" />
          </button>
        </div>
      </div>

      {/* Information Cards */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div className="card bg-blue-50 border-2 border-blue-200">
          <h3 className="font-semibold text-blue-900 mb-2">💡 Forecast Insights</h3>
          <p className="text-sm text-blue-800">
            Ask about generation predictions, weather impacts, and capacity factors.
          </p>
        </div>
        <div className="card bg-orange-50 border-2 border-orange-200">
          <h3 className="font-semibold text-orange-900 mb-2">⚠️ Risk Analysis</h3>
          <p className="text-sm text-orange-800">
            Understand deviation risks, penalty calculations, and scheduling strategies.
          </p>
        </div>
        <div className="card bg-green-50 border-2 border-green-200">
          <h3 className="font-semibold text-green-900 mb-2">📈 Optimization Tips</h3>
          <p className="text-sm text-green-800">
            Get recommendations for improving performance and reducing penalties.
          </p>
        </div>
      </div>

      {/* Features */}
      <div className="card">
        <h3 className="text-lg font-bold text-gray-900 mb-4">What I Can Help With</h3>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div className="flex items-start">
            <div className="bg-primary-100 rounded p-2 mr-3">
              <Bot className="w-5 h-5 text-primary-600" />
            </div>
            <div>
              <h4 className="font-medium text-gray-900">Explain Forecasts</h4>
              <p className="text-sm text-gray-600">Understand generation predictions and weather impacts</p>
            </div>
          </div>
          <div className="flex items-start">
            <div className="bg-primary-100 rounded p-2 mr-3">
              <Bot className="w-5 h-5 text-primary-600" />
            </div>
            <div>
              <h4 className="font-medium text-gray-900">Risk Assessment</h4>
              <p className="text-sm text-gray-600">Analyze deviation risks and penalty exposure</p>
            </div>
          </div>
          <div className="flex items-start">
            <div className="bg-primary-100 rounded p-2 mr-3">
              <Bot className="w-5 h-5 text-primary-600" />
            </div>
            <div>
              <h4 className="font-medium text-gray-900">Scheduling Advice</h4>
              <p className="text-sm text-gray-600">Get recommendations for optimal grid commitments</p>
            </div>
          </div>
          <div className="flex items-start">
            <div className="bg-primary-100 rounded p-2 mr-3">
              <Bot className="w-5 h-5 text-primary-600" />
            </div>
            <div>
              <h4 className="font-medium text-gray-900">Generate Reports</h4>
              <p className="text-sm text-gray-600">Create comprehensive daily operations reports</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default SupportChat;
