const API_URL = 'http://localhost:5000/api';

export const authAPI = {
  register: async (email, password) => {
    const response = await fetch(`${API_URL}/auth/register`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ email, password })
    });
    return response.json();
  },

  login: async (email, password) => {
    const response = await fetch(`${API_URL}/auth/login`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ email, password })
    });
    return response.json();
  }
};

export const emailAPI = {
  getEmails: async (userId, folder = 'inbox', search = '') => {
    const response = await fetch(
      `${API_URL}/emails?user_id=${userId}&folder=${folder}&search=${search}`
    );
    return response.json();
  },

  sendEmail: async (userId, to, subject, body, attachments = []) => {
    const response = await fetch(`${API_URL}/emails/send`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ user_id: userId, to, subject, body, attachments })
    });
    return response.json();
  },

  markAsRead: async (emailId) => {
    const response = await fetch(`${API_URL}/emails/${emailId}/read`, {
      method: 'PUT'
    });
    return response.json();
  },

  toggleStar: async (emailId) => {
    const response = await fetch(`${API_URL}/emails/${emailId}/star`, {
      method: 'PUT'
    });
    return response.json();
  },

  deleteEmail: async (emailId) => {
    const response = await fetch(`${API_URL}/emails/${emailId}`, {
      method: 'DELETE'
    });
    return response.json();
  },

  moveEmail: async (emailId, folder) => {
    const response = await fetch(`${API_URL}/emails/${emailId}/move`, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ folder })
    });
    return response.json();
  }
};

export const statsAPI = {
  getStats: async (userId) => {
    const response = await fetch(`${API_URL}/stats?user_id=${userId}`);
    return response.json();
  }
};