/**
 * API Client
 *
 * Functions for interacting with the RuneSense backend API.
 */

import { API_BASE_URL } from './config';

export interface LogEntry {
	id: number;
	timestamp: string;
	source: string;
	prompt: string;
	completion: string;
	model: string | null;
	created_at: string;
}

export interface Summary {
	date: string;
	entry_count: number;
	summary: string;
	topics: string[];
	insights: string[];
	suggestions: string[];
}

/**
 * Fetch log entries from the backend
 */
export async function fetchLogs(params?: {
	date?: string;
	source?: string;
	limit?: number;
	offset?: number;
}): Promise<LogEntry[]> {
	const queryParams = new URLSearchParams();

	if (params?.date) queryParams.append('date', params.date);
	if (params?.source) queryParams.append('source', params.source);
	if (params?.limit) queryParams.append('limit', params.limit.toString());
	if (params?.offset) queryParams.append('offset', params.offset.toString());

	const url = `${API_BASE_URL}/api/logs?${queryParams.toString()}`;

	const response = await fetch(url);

	if (!response.ok) {
		throw new Error(`Failed to fetch logs: ${response.statusText}`);
	}

	return response.json();
}

/**
 * Fetch today's summary from the backend
 */
export async function fetchTodaySummary(): Promise<Summary> {
	const url = `${API_BASE_URL}/api/summary/today`;

	const response = await fetch(url);

	if (!response.ok) {
		throw new Error(`Failed to fetch summary: ${response.statusText}`);
	}

	return response.json();
}

/**
 * Create a new log entry (used by the watcher)
 */
export async function createLogEntry(entry: {
	timestamp: string;
	source: string;
	prompt: string;
	completion: string;
	model?: string;
}): Promise<LogEntry> {
	const url = `${API_BASE_URL}/api/logs`;

	const response = await fetch(url, {
		method: 'POST',
		headers: {
			'Content-Type': 'application/json',
		},
		body: JSON.stringify(entry),
	});

	if (!response.ok) {
		throw new Error(`Failed to create log entry: ${response.statusText}`);
	}

	return response.json();
}

/**
 * Health check
 */
export async function checkHealth(): Promise<{ status: string; timestamp: string; version: string }> {
	const url = `${API_BASE_URL}/health`;

	const response = await fetch(url);

	if (!response.ok) {
		throw new Error(`Health check failed: ${response.statusText}`);
	}

	return response.json();
}
