import React, { useState, useEffect } from 'react';
import { getForecast } from '../services/api';
import { LineChart, Line, BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import { TrendingUp, Cloud, Wind, Thermometer, Sun, AlertCircle, RefreshCw } from 'lucide-react';

const ForecastDashboard = ({ plant }) => {
  const [forecastData, setForecastData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    loadForecast();
  }, [plant]);

  const loadForecast = async () => {
    setLoading(true);
    setError('');
    try {
      const response = await getForecast(plant.id);
      setForecastData(response.data);
    } catch (err) {
      setError('Failed to load forecast data. Please try again.');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center py-20">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">Loading forecast data...</p>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="p-6 bg-red-50 border border-red-200 rounded-lg">
        <div className="flex items-start">
          <AlertCircle className="w-6 h-6 text-red-600 mr-3 flex-shrink-0" />
          <div>
            <h3 className="text-red-800 font-medium">Error Loading Forecast</h3>
            <p className="text-red-700 mt-1">{error}</p>
            <button onClick={loadForecast} className="mt-3 btn-primary">
              <RefreshCw className="w-4 h-4 mr-2 inline" />
              Retry
            </button>
          </div>
        </div>
      </div>
    );
  }

  if (!forecastData) return null;

  const { summary, hourly_forecast, weather_summary, plant_location, llm_insights } = forecastData;

  return (
    <div className="space-y-6">
      {/* Plant Location Info */}
      {plant_location && (
        <div className="card bg-gradient-to-r from-gray-50 to-gray-100 border border-gray-300">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-gray-600 text-sm font-medium">Plant Location</p>
              <p className="text-lg font-bold text-gray-900 mt-1">{plant_location.name}</p>
              <p className="text-sm text-gray-600 mt-1">
                Lat: {plant_location.latitude.toFixed(4)}°, Lon: {plant_location.longitude.toFixed(4)}°
              </p>
            </div>
          </div>
        </div>
      )}

      {/* Weather Summary */}
      {weather_summary && (
        <div className="card bg-gradient-to-r from-blue-50 to-cyan-50 border border-blue-200">
          <h3 className="text-lg font-semibold text-gray-900 mb-3">Weather Conditions</h3>
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="flex items-center">
              <Thermometer className="w-8 h-8 text-orange-500 mr-2" />
              <div>
                <p className="text-xs text-gray-600">Temperature</p>
                <p className="text-sm font-bold text-gray-900">
                  {weather_summary.temp_min.toFixed(1)}° - {weather_summary.temp_max.toFixed(1)}°C
                </p>
              </div>
            </div>
            <div className="flex items-center">
              <Wind className="w-8 h-8 text-blue-500 mr-2" />
              <div>
                <p className="text-xs text-gray-600">Wind Speed</p>
                <p className="text-sm font-bold text-gray-900">
                  {weather_summary.avg_wind_speed.toFixed(1)} m/s
                </p>
              </div>
            </div>
            <div className="flex items-center">
              <Cloud className="w-8 h-8 text-gray-500 mr-2" />
              <div>
                <p className="text-xs text-gray-600">Cloud Cover</p>
                <p className="text-sm font-bold text-gray-900">
                  {weather_summary.avg_cloud_cover.toFixed(0)}%
                </p>
              </div>
            </div>
            <div className="flex items-center">
              <Sun className="w-8 h-8 text-yellow-500 mr-2" />
              <div>
                <p className="text-xs text-gray-600">Capacity</p>
                <p className="text-sm font-bold text-gray-900">
                  {plant.capacity_mw} MW
                </p>
              </div>
            </div>
          </div>
        </div>
      )}

      {/* Summary Cards */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-6">
        <div className="card bg-gradient-to-br from-primary-500 to-primary-600 text-white">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-primary-100 text-sm">Peak Generation</p>
              <p className="text-3xl font-bold mt-1">{summary.peak_generation_mw.toFixed(1)} MW</p>
              <p className="text-primary-100 text-sm mt-1">at {summary.peak_hour}:00</p>
            </div>
            <TrendingUp className="w-12 h-12 text-primary-200" />
          </div>
        </div>

        <div className="card">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-gray-600 text-sm">Average Generation</p>
              <p className="text-2xl font-bold text-gray-900 mt-1">
                {summary.average_generation_mw.toFixed(1)} MW
              </p>
            </div>
            <BarChart className="w-10 h-10 text-primary-600" />
          </div>
        </div>

        <div className="card">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-gray-600 text-sm">Total Energy</p>
              <p className="text-2xl font-bold text-gray-900 mt-1">
                {summary.total_energy_mwh.toFixed(1)} MWh
              </p>
            </div>
            <Sun className="w-10 h-10 text-yellow-500" />
          </div>
        </div>

        <div className="card">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-gray-600 text-sm">Capacity Factor</p>
              <p className="text-2xl font-bold text-gray-900 mt-1">
                {summary.capacity_factor.toFixed(1)}%
              </p>
            </div>
            <TrendingUp className="w-10 h-10 text-green-500" />
          </div>
        </div>
      </div>

      {/* AI Insights */}
      <div className="card bg-gradient-to-r from-purple-50 to-blue-50 border-2 border-purple-200">
        <div className="flex items-start">
          <div className="bg-purple-600 rounded-lg p-2 mr-4">
            <MessageSquare className="w-6 h-6 text-white" />
          </div>
          <div className="flex-1">
            <h3 className="text-lg font-semibold text-gray-900 mb-2">AI Insights</h3>
            <p className="text-gray-700 whitespace-pre-line">{llm_insights}</p>
          </div>
        </div>
      </div>

      {/* Generation Forecast Chart */}
      <div className="card">
        <h3 className="text-xl font-bold text-gray-900 mb-6">Hourly Generation Forecast</h3>
        <ResponsiveContainer width="100%" height={400}>
          <LineChart data={hourly_forecast}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis 
              dataKey="time" 
              label={{ value: 'Time (HH:MM)', position: 'insideBottom', offset: -5 }}
            />
            <YAxis 
              label={{ value: 'Power (MW)', angle: -90, position: 'insideLeft' }}
            />
            <Tooltip 
              contentStyle={{ backgroundColor: '#fff', border: '1px solid #ccc' }}
              formatter={(value) => [`${value.toFixed(2)} MW`, 'Generation']}
            />
            <Legend />
            <Line 
              type="monotone" 
              dataKey="predicted_power_mw" 
              stroke="#0ea5e9" 
              strokeWidth={3}
              name="Predicted Power"
              dot={{ fill: '#0ea5e9', r: 4 }}
            />
          </LineChart>
        </ResponsiveContainer>
      </div>

      {/* Weather Conditions */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div className="card">
          <h3 className="text-xl font-bold text-gray-900 mb-6">Temperature Profile</h3>
          <ResponsiveContainer width="100%" height={300}>
            <LineChart data={hourly_forecast}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="time" />
              <YAxis />
              <Tooltip formatter={(value) => `${value.toFixed(1)}°C`} />
              <Line 
                type="monotone" 
                dataKey="temperature" 
                stroke="#f59e0b" 
                strokeWidth={2}
                name="Temperature"
              />
            </LineChart>
          </ResponsiveContainer>
        </div>

        <div className="card">
          <h3 className="text-xl font-bold text-gray-900 mb-6">Weather Conditions</h3>
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={hourly_forecast}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="time" />
              <YAxis />
              <Tooltip />
              <Legend />
              <Bar dataKey="cloud_cover" fill="#94a3b8" name="Cloud Cover %" />
              <Bar dataKey="wind_speed" fill="#3b82f6" name="Wind Speed (m/s)" />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </div>

      {/* Detailed Hourly Table */}
      <div className="card">
        <h3 className="text-xl font-bold text-gray-900 mb-6">Detailed Hourly Forecast</h3>
        <div className="overflow-x-auto">
          <table className="min-w-full divide-y divide-gray-200">
            <thead className="bg-gray-50">
              <tr>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Time</th>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Power (MW)</th>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Temp (°C)</th>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Wind (m/s)</th>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Cloud (%)</th>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Radiation (W/m²)</th>
              </tr>
            </thead>
            <tbody className="bg-white divide-y divide-gray-200">
              {hourly_forecast.map((row, idx) => (
                <tr key={idx} className="hover:bg-gray-50">
                  <td className="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">
                    {row.time}
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900 font-semibold">
                    {row.predicted_power_mw.toFixed(2)}
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-600">
                    {row.temperature.toFixed(1)}
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-600">
                    {row.wind_speed.toFixed(1)}
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-600">
                    {row.cloud_cover.toFixed(0)}
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-600">
                    {row.solar_radiation.toFixed(0)}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
};

const MessageSquare = ({ className }) => (
  <svg className={className} fill="none" stroke="currentColor" viewBox="0 0 24 24">
    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M8 12h.01M12 12h.01M16 12h.01M21 12c0 4.418-4.03 8-9 8a9.863 9.863 0 01-4.255-.949L3 20l1.395-3.72C3.512 15.042 3 13.574 3 12c0-4.418 4.03-8 9-8s9 3.582 9 8z" />
  </svg>
);

export default ForecastDashboard;
