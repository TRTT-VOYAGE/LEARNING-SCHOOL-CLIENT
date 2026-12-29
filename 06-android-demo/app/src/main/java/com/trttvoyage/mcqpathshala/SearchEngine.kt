package com.trttvoyage.mcqpathshala

import java.text.Normalizer
import java.util.Locale

/** Searches only the bundled demo question bank. No network or external data source is used. */
internal fun searchDemoQuestions(
    query: String,
    questions: List<DemoQuestion>
): List<DemoQuestion> {
    val normalizedQuery = normalizeSearchText(query)
    if (normalizedQuery.isBlank()) return emptyList()

    val terms = normalizedQuery.split(" ").filter { it.isNotBlank() }.distinct()
    return questions.mapNotNull { question ->
        val normalizedQuestion = normalizeSearchText(question.question)
        val normalizedSubject = normalizeSearchText(question.subject)
        val normalizedCategory = normalizeSearchText(question.category)
        val normalizedOptions = normalizeSearchText(question.options.joinToString(" "))
        val normalizedExplanation = normalizeSearchText(question.explanation)

        val searchableText = listOf(
            normalizedQuestion, normalizedSubject, normalizedCategory,
            normalizedOptions, normalizedExplanation
        ).joinToString(" ")

        val matchedTerms = terms.count { term -> searchableText.contains(term) }
        if (matchedTerms != terms.size) return@mapNotNull null

        val score = matchedTerms * 2 +
            (if (normalizedQuestion.contains(normalizedQuery)) 8 else 0) +
            (if (normalizedSubject.contains(normalizedQuery)) 4 else 0)

        question to score
    }.sortedWith(compareByDescending<Pair<DemoQuestion, Int>> { it.second }
        .thenBy { it.first.id })
        .map { it.first }
}

private fun normalizeSearchText(value: String): String =
    Normalizer.normalize(value, Normalizer.Form.NFC)
        .lowercase(Locale.ROOT)
        .replace(Regex("[^\\p{L}\\p{N}\\s]"), " ")
        .replace(Regex("\\s+"), " ")
        .trim()
