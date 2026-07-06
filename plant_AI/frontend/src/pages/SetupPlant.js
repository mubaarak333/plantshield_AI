import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { createPlant } from '../services/api';
import { Factory, Wind, Sun, AlertCircle } from 'lucide-react';

const SetupPlant = () => {
  const [formData, setFormData] = useState({
    plant_name: '',
    plant_type: 'solar',
    location: '',
    latitude: '',
    longitude: '',
    capacity_mw: '',
    num_panels: '',
    num_turbines: '',
    panel_capacity_kw: '',
    turbine_capacity_kw: ''
  });
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);
  const navigate = useNavigate();

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    setLoading(true);

    try {
      const plantData = {
        ...formData,
        latitude: parseFloat(formData.latitude),
        longitude: parseFloat(formData.longitude),
        capacity_mw: parseFloat(formData.capacity_mw),
        num_panels: formData.num_panels ? parseInt(formData.num_panels) : null,
        num_turbines: formData.num_turbines ? parseInt(formData.num_turbines) : null,
        panel_capacity_kw: formData.panel_capacity_kw ? parseFloat(formData.panel_capacity_kw) : null,
        turbine_capacity_kw: formData.turbine_capacity_kw ? parseFloat(formData.turbine_capacity_kw) : null
      };

      await createPlant(plantData);
      navigate('/dashboard');
    } catch (err) {
      setError(err.response?.data?.error || 'Failed to create plant. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gray-50 py-12 px-4">
      <div className="max-w-3xl mx-auto">
        <div className="text-center mb-8">
          <Factory className="w-16 h-16 text-primary-600 mx-auto mb-4" />
          <h1 className="text-3xl font-bold text-gray-900 mb-2">Setup Your Plant</h1>
          <p className="text-gray-600">Configure your renewable energy plant details</p>
        </div>

        <div className="bg-white rounded-xl shadow-lg p-8">
          {error && (
            <div className="mb-6 p-4 bg-red-50 border border-red-200 rounded-lg flex items-start">
              <AlertCircle className="w-5 h-5 text-red-600 mr-2 flex-shrink-0 mt-0.5" />
              <span className="text-red-800 text-sm">{error}</span>
            </div>
          )}

          <form onSubmit={handleSubmit}>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              <div className="md:col-span-2">
                <label className="label">Plant Name</label>
                <input
                  type="text"
                  name="plant_name"
                  className="input-field"
                  value={formData.plant_name}
                  onChange={handleChange}
                  required
                  placeholder="e.g., Sunrise Solar Farm"
                />
              </div>

              <div className="md:col-span-2">
                <label className="label">Plant Type</label>
                <div className="grid grid-cols-3 gap-4">
                  <button
                    type="button"
                    className={`p-4 border-2 rounded-lg flex flex-col items-center justify-center transition-all ${
                      formData.plant_type === 'solar'
                        ? 'border-primary-600 bg-primary-50'
                        : 'border-gray-300 hover:border-gray-400'
                    }`}
                    onClick={() => setFormData({ ...formData, plant_type: 'solar' })}
                  >
                    <Sun className="w-8 h-8 mb-2 text-yellow-500" />
                    <span className="font-medium">Solar</span>
                  </button>
                  <button
                    type="button"
                    className={`p-4 border-2 rounded-lg flex flex-col items-center justify-center transition-all ${
                      formData.plant_type === 'wind'
                        ? 'border-primary-600 bg-primary-50'
                        : 'border-gray-300 hover:border-gray-400'
                    }`}
                    onClick={() => setFormData({ ...formData, plant_type: 'wind' })}
                  >
                    <Wind className="w-8 h-8 mb-2 text-blue-500" />
                    <span className="font-medium">Wind</span>
                  </button>
                  <button
                    type="button"
                    className={`p-4 border-2 rounded-lg flex flex-col items-center justify-center transition-all ${
                      formData.plant_type === 'hybrid'
                        ? 'border-primary-600 bg-primary-50'
                        : 'border-gray-300 hover:border-gray-400'
                    }`}
                    onClick={() => setFormData({ ...formData, plant_type: 'hybrid' })}
                  >
                    <Factory className="w-8 h-8 mb-2 text-green-500" />
                    <span className="font-medium">Hybrid</span>
                  </button>
                </div>
              </div>

              <div className="md:col-span-2">
                <label className="label">Location</label>
                <input
                  type="text"
                  name="location"
                  className="input-field"
                  value={formData.location}
                  onChange={handleChange}
                  required
                  placeholder="e.g., Rajasthan, India"
                />
              </div>

              <div>
                <label className="label">Latitude</label>
                <input
                  type="number"
                  step="any"
                  name="latitude"
                  className="input-field"
                  value={formData.latitude}
                  onChange={handleChange}
                  required
                  placeholder="e.g., 26.9124"
                />
              </div>

              <div>
                <label className="label">Longitude</label>
                <input
                  type="number"
                  step="any"
                  name="longitude"
                  className="input-field"
                  value={formData.longitude}
                  onChange={handleChange}
                  required
                  placeholder="e.g., 75.7873"
                />
              </div>

              <div className="md:col-span-2">
                <label className="label">Total Capacity (MW)</label>
                <input
                  type="number"
                  step="any"
                  name="capacity_mw"
                  className="input-field"
                  value={formData.capacity_mw}
                  onChange={handleChange}
                  required
                  placeholder="e.g., 50"
                />
              </div>

              {(formData.plant_type === 'solar' || formData.plant_type === 'hybrid') && (
                <>
                  <div>
                    <label className="label">Number of Solar Panels</label>
                    <input
                      type="number"
                      name="num_panels"
                      className="input-field"
                      value={formData.num_panels}
                      onChange={handleChange}
                      placeholder="e.g., 100000"
                    />
                  </div>
                  <div>
                    <label className="label">Panel Capacity (kW)</label>
                    <input
                      type="number"
                      step="any"
                      name="panel_capacity_kw"
                      className="input-field"
                      value={formData.panel_capacity_kw}
                      onChange={handleChange}
                      placeholder="e.g., 0.5"
                    />
                  </div>
                </>
              )}

              {(formData.plant_type === 'wind' || formData.plant_type === 'hybrid') && (
                <>
                  <div>
                    <label className="label">Number of Wind Turbines</label>
                    <input
                      type="number"
                      name="num_turbines"
                      className="input-field"
                      value={formData.num_turbines}
                      onChange={handleChange}
                      placeholder="e.g., 25"
                    />
                  </div>
                  <div>
                    <label className="label">Turbine Capacity (kW)</label>
                    <input
                      type="number"
                      step="any"
                      name="turbine_capacity_kw"
                      className="input-field"
                      value={formData.turbine_capacity_kw}
                      onChange={handleChange}
                      placeholder="e.g., 2000"
                    />
                  </div>
                </>
              )}
            </div>

            <div className="mt-8 flex gap-4">
              <button
                type="submit"
                className="flex-1 btn-primary py-3"
                disabled={loading}
              >
                {loading ? 'Setting up plant...' : 'Create Plant'}
              </button>
              <button
                type="button"
                className="btn-secondary py-3"
                onClick={() => navigate('/dashboard')}
              >
                Skip for now
              </button>
            </div>
          </form>
        </div>
      </div>
    </div>
  );
};

export default SetupPlant;
