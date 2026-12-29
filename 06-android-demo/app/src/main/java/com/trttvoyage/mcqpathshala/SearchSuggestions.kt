package com.trttvoyage.mcqpathshala

import java.text.Normalizer
import java.util.Locale

/** Builds short, local-only suggestions from the bundled Demo question bank. */
internal fun buildSearchSuggestions(
    query: String,
    questions: List<DemoQuestion>,
    maxResults: Int = 5
): List<String> {
    val normalizedQuery = normalizeSuggestionText(query)
    if (normalizedQuery.isBlank() || maxResults <= 0) return emptyList()

    val terms = normalizedQuery.split(" ").filter { it.isNotBlank() }
    return questions
        .flatMap { listOf(it.question, it.subject, it.category) }
        .distinct()
        .mapNotNull { candidate ->
            val normalizedCandidate = normalizeSuggestionText(candidate)
            val candidateTerms = normalizedCandidate.split(" ")
            if (!terms.all { term -> candidateTerms.any { it.startsWith(term) } }) {
                return@mapNotNull null
            }
            val rank = if (normalizedCandidate.startsWith(normalizedQuery)) 0 else 1
            Triple(candidate, rank, normalizedCandidate.length)
        }
        .sortedWith(compareBy<Triple<String, Int, Int>> { it.second }.thenBy { it.third })
        .take(maxResults)
        .map { it.first }
}

/** Adds a query to the front, removes case-insensitive duplicates and caps stored history. */
internal fun addSearchHistory(
    history: List<String>,
    query: String,
    maxEntries: Int = 8
): List<String> {
    if (maxEntries <= 0) return emptyList()
    val cleanedQuery = query.trim().replace(Regex("\\s+"), " ")
    if (cleanedQuery.isBlank()) return history.map { it.trim() }.filter { it.isNotBlank() }.take(maxEntries)

    return (listOf(cleanedQuery) + history.filterNot {
        it.trim().equals(cleanedQuery, ignoreCase = true)
    }.map { it.trim() }.filter { it.isNotBlank() }).take(maxEntries)
}

private fun normalizeSuggestionText(value: String): String =
    Normalizer.normalize(value, Normalizer.Form.NFC)
        .lowercase(Locale.ROOT)
        .replace(Regex("[^\\p{L}\\p{N}\\s]"), " ")
        .replace(Regex("\\s+"), " ")
        .trim()
