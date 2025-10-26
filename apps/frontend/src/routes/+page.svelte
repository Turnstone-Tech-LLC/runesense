<script lang="ts">
	import { onMount } from 'svelte';
	import { fetchLogs, fetchTodaySummary, type LogEntry, type Summary } from '$lib/api';

	let logs: LogEntry[] = $state([]);
	let summary: Summary | null = $state(null);
	let loading = $state(true);
	let error = $state<string | null>(null);

	async function loadData() {
		loading = true;
		error = null;

		try {
			// Fetch today's logs and summary in parallel
			const [logsData, summaryData] = await Promise.all([
				fetchLogs({ limit: 50 }),
				fetchTodaySummary(),
			]);

			logs = logsData;
			summary = summaryData;
		} catch (e) {
			error = e instanceof Error ? e.message : 'Failed to load data';
			console.error('Error loading data:', e);
		} finally {
			loading = false;
		}
	}

	onMount(() => {
		loadData();
	});

	function formatTime(timestamp: string): string {
		const date = new Date(timestamp);
		return date.toLocaleTimeString('en-US', { hour: '2-digit', minute: '2-digit' });
	}

	function truncateText(text: string, maxLength: number = 200): string {
		if (text.length <= maxLength) return text;
		return text.substring(0, maxLength) + '...';
	}
</script>

<svelte:head>
	<title>RuneSense - Developer Journal</title>
</svelte:head>

<div class="min-h-screen bg-gray-50">
	<!-- Header -->
	<header class="bg-white shadow-sm">
		<div class="max-w-7xl mx-auto px-4 py-6 sm:px-6 lg:px-8">
			<div class="flex justify-between items-center">
				<div>
					<h1 class="text-3xl font-bold text-gray-900">RuneSense</h1>
					<p class="text-gray-600 text-sm mt-1">Developer Journal</p>
				</div>
				<button
					onclick={loadData}
					class="px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition-colors"
					disabled={loading}
				>
					{loading ? 'Refreshing...' : 'Refresh'}
				</button>
			</div>
		</div>
	</header>

	<main class="max-w-7xl mx-auto px-4 py-8 sm:px-6 lg:px-8">
		{#if loading}
			<div class="text-center py-12">
				<div class="inline-block animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600"></div>
				<p class="mt-4 text-gray-600">Loading your journal...</p>
			</div>
		{:else if error}
			<div class="bg-red-50 border border-red-200 rounded-lg p-6">
				<h2 class="text-red-800 font-semibold mb-2">Error Loading Data</h2>
				<p class="text-red-700">{error}</p>
				<p class="text-red-600 text-sm mt-2">Make sure the backend is running on http://localhost:8000</p>
			</div>
		{:else}
			<!-- Today's Summary -->
			<section class="mb-8">
				<h2 class="text-2xl font-semibold text-gray-900 mb-4">Today's Summary</h2>
				<div class="bg-white rounded-lg shadow p-6">
					{#if summary && summary.entry_count > 0}
						<div class="mb-4">
							<p class="text-gray-600 text-sm">
								📅 {new Date().toLocaleDateString('en-US', { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' })}
							</p>
							<p class="text-gray-600 text-sm mt-1">
								{summary.entry_count} interaction{summary.entry_count !== 1 ? 's' : ''} recorded
							</p>
						</div>

						<div class="prose max-w-none">
							<p class="text-gray-800">{summary.summary}</p>
						</div>

						{#if summary.topics.length > 0}
							<div class="mt-4">
								<h3 class="text-sm font-semibold text-gray-700 mb-2">Topics</h3>
								<div class="flex flex-wrap gap-2">
									{#each summary.topics as topic}
										<span class="px-3 py-1 bg-blue-100 text-blue-800 rounded-full text-sm">
											{topic}
										</span>
									{/each}
								</div>
							</div>
						{/if}

						{#if summary.insights.length > 0}
							<div class="mt-4">
								<h3 class="text-sm font-semibold text-gray-700 mb-2">Insights</h3>
								<ul class="list-disc list-inside space-y-1">
									{#each summary.insights as insight}
										<li class="text-gray-700 text-sm">{insight}</li>
									{/each}
								</ul>
							</div>
						{/if}

						{#if summary.suggestions.length > 0}
							<div class="mt-4">
								<h3 class="text-sm font-semibold text-gray-700 mb-2">Suggestions</h3>
								<ul class="list-disc list-inside space-y-1">
									{#each summary.suggestions as suggestion}
										<li class="text-gray-700 text-sm">{suggestion}</li>
									{/each}
								</ul>
							</div>
						{/if}
					{:else}
						<p class="text-gray-500 italic">No interactions recorded today. Start coding with Claude or Augment!</p>
					{/if}
				</div>
			</section>

			<!-- Log Timeline -->
			<section>
				<h2 class="text-2xl font-semibold text-gray-900 mb-4">Interactions</h2>
				{#if logs.length > 0}
					<div class="space-y-4">
						{#each logs as log}
							<div class="bg-white rounded-lg shadow p-6">
								<div class="flex justify-between items-start mb-3">
									<div class="flex items-center gap-2">
										<span class="text-sm font-semibold text-gray-700">{formatTime(log.timestamp)}</span>
										<span class="px-2 py-1 bg-gray-100 text-gray-700 rounded text-xs">
											{log.source.replace('_', ' ')}
										</span>
										{#if log.model}
											<span class="text-xs text-gray-500">{log.model}</span>
										{/if}
									</div>
								</div>

								<div class="space-y-3">
									<div>
										<p class="text-sm font-semibold text-gray-700 mb-1">Question:</p>
										<p class="text-gray-800">{truncateText(log.prompt)}</p>
									</div>

									<div>
										<p class="text-sm font-semibold text-gray-700 mb-1">Answer:</p>
										<p class="text-gray-800">{truncateText(log.completion)}</p>
									</div>
								</div>
							</div>
						{/each}
					</div>
				{:else}
					<div class="bg-white rounded-lg shadow p-6 text-center">
						<p class="text-gray-500 italic">No interactions found. The watcher hasn't captured any logs yet.</p>
					</div>
				{/if}
			</section>
		{/if}
	</main>

	<!-- Footer -->
	<footer class="mt-12 py-6 text-center text-gray-500 text-sm">
		<p>RuneSense - AI-Augmented Developer Journal</p>
		<p class="mt-1">All data stored locally. Privacy-first.</p>
	</footer>
</div>
