import axios from 'axios';
import { VehicleProfile, RecommendationResponse } from './types';

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL ? `${import.meta.env.VITE_API_URL}/api` : '/api',
  timeout: 20000,
});

export async function decodeVin(vin: string): Promise<VehicleProfile> {
  const response = await api.post<VehicleProfile>('/vin/decode', { vin });
  return response.data;
}

export async function getRecommendations(
  configId: string,
  componentCode: string
): Promise<RecommendationResponse> {
  const response = await api.get<RecommendationResponse>(
    `/recommendations/${configId}/${componentCode}`
  );
  return response.data;
}

export async function login(email: string, password: string): Promise<string> {
  const params = new URLSearchParams();
  params.append('username', email);
  params.append('password', password);
  const response = await api.post<{ access_token: string }>('/auth/token', params, {
    headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
  });
  return response.data.access_token;
}
