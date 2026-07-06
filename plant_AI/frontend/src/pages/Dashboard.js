import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../utils/AuthContext';
import { getPlants } from '../services/api';
import { Zap, BarChart3, Calendar, MessageSquare, LogOut, Plus, Factory } from 'lucide-react';
import ForecastDashboard from '../components/ForecastDashboard';
import SchedulingDashboard from '../components/SchedulingDashboard';
import SupportChat from '../components/SupportChat';

const Dashboard = () => {
  const [plants, setPlants] = useState([]);
  const [selectedPlant, setSelectedPlant] = useState(null);
  const [activeTab, setActiveTab] = useState('forecast');
  const [loading, setLoading] = useState(true);
  const { logoutUser } = useAuth();
  const navigate = useNavigate();

  useEffect(() => {
    loadPlants();
  }, []);

  const loadPlants = async () => {
    try {
      const response = await getPlants();
      setPlants(response.data);
      if (response.data.length > 0) {
        setSelectedPlant(response.data[0]);
      }
    } catch (error) {
      console.error('Failed to load plants:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleLogout = () => {
    logoutUser();
    navigate('/login');
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">Loading...</p>
        </div>
      </div>
    );
  }

  if (plants.length === 0) {
    return (
      <div className="min-h-screen bg-gray-50">
        <nav className="bg-white shadow-sm">
          <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div className="flex justify-between items-center h-16">
              <div className="flex items-center">
                <Zap className="w-8 h-8 text-primary-600 mr-2" />
                <span className="text-xl font-bold text-gray-900">PlantShield AI</span>
              </div>
              <button onClick={handleLogout} className="btn-secondary">
                <LogOut className="w-4 h-4 mr-2 inline" />
                Logout
              </button>
            </div>
          </div>
        </nav>

        <div className="max-w-4xl mx-auto mt-20 text-center px-4">
          <Factory className="w-20 h-20 text-gray-400 mx-auto mb-6" />
          <h2 className="text-3xl font-bold text-gray-900 mb-4">No Plants Configured</h2>
          <p className="text-gray-600 mb-8">
            Get started by adding your first renewable energy plant to begin forecasting and scheduling.
          </p>
          <button
            onClick={() => navigate('/setup-plant')}
            className="btn-primary py-3 px-8 text-lg"
          >
            <Plus className="w-5 h-5 mr-2 inline" />
            Add Your First Plant
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Navigation Bar */}
      <nav className="bg-white shadow-sm sticky top-0 z-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center h-16">
            <div className="flex items-center">
              <Zap className="w-8 h-8 text-primary-600 mr-2" />
              <span className="text-xl font-bold text-gray-900">PlantShield AI</span>
            </div>

            <div className="flex items-center space-x-4">
              <div className="text-right">
                <p className="text-sm text-gray-600">Current Plant</p>
                <p className="text-sm font-semibold text-gray-900">
                  {selectedPlant?.plant_name} ({selectedPlant?.plant_type})
                </p>
              </div>

              <button onClick={handleLogout} className="btn-secondary">
                <LogOut className="w-4 h-4 mr-2 inline" />
                Logout
              </button>
            </div>
          </div>
        </div>
      </nav>

      {/* Tab Navigation */}
      <div className="bg-white border-b">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex space-x-8">
            <button
              onClick={() => setActiveTab('forecast')}
              className={`py-4 px-2 border-b-2 font-medium text-sm transition-colors ${
                activeTab === 'forecast'
                  ? 'border-primary-600 text-primary-600'
                  : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
              }`}
            >
              <BarChart3 className="w-5 h-5 inline mr-2" />
              Forecasting Dashboard
            </button>
            <button
              onClick={() => setActiveTab('scheduling')}
              className={`py-4 px-2 border-b-2 font-medium text-sm transition-colors ${
                activeTab === 'scheduling'
                  ? 'border-primary-600 text-primary-600'
                  : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
              }`}
            >
              <Calendar className="w-5 h-5 inline mr-2" />
              Scheduling
            </button>
            <button
              onClick={() => setActiveTab('support')}
              className={`py-4 px-2 border-b-2 font-medium text-sm transition-colors ${
                activeTab === 'support'
                  ? 'border-primary-600 text-primary-600'
                  : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
              }`}
            >
              <MessageSquare className="w-5 h-5 inline mr-2" />
              AI Support
            </button>
          </div>
        </div>
      </div>

      {/* Main Content */}
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {selectedPlant && (
          <>
            {activeTab === 'forecast' && <ForecastDashboard plant={selectedPlant} />}
            {activeTab === 'scheduling' && <SchedulingDashboard plant={selectedPlant} />}
            {activeTab === 'support' && <SupportChat plant={selectedPlant} />}
          </>
        )}
      </div>
    </div>
  );
};

export default Dashboard;
