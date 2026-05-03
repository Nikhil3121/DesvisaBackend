import api from './api';

export const getServices = async () => {
  try {
    const response = await api.get('/services/');
    return response.data;
  } catch (error) {
    console.error('Error fetching services:', error);
    throw error;
  }
};

export const getServiceByCategory = async (category) => {
  try {
    const response = await api.get('/services/by_category/', {
      params: { category }
    });
    return response.data;
  } catch (error) {
    console.error('Error fetching services by category:', error);
    throw error;
  }
};
