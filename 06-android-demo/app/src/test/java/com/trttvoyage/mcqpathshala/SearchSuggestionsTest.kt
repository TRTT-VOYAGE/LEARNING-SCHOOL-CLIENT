package com.trttvoyage.mcqpathshala

import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test

class SearchSuggestionsTest {
    @Test
    fun suggestsQuestionForBengaliPrefix() {
        val suggestions = buildSearchSuggestions("বাংলাদেশের", demoQuestions)
        assertTrue(suggestions.any { it.contains("জাতীয় ফুল") })
    }

    @Test
    fun suggestionsAreLimitedAndEmptyForBlankQuery() {
        assertEquals(2, buildSearchSuggestions("বাংলা", demoQuestions, maxResults = 2).size)
        assertTrue(buildSearchSuggestions("  ", demoQuestions).isEmpty())
    }

    @Test
    fun suggestionMatchingSupportsMultipleTerms() {
        val suggestions = buildSearchSuggestions("জাতীয় ফুল", demoQuestions)
        assertTrue(suggestions.any { it.contains("জাতীয় ফুল") })
    }

    @Test
    fun historyAddsNewestFirstAndRemovesDuplicatesIgnoringCase() {
        assertEquals(
            listOf("বাংলা", "English"),
            addSearchHistory(listOf("English", "বাংলা"), "বাংলা")
        )
    }

    @Test
    fun historyCollapsesWhitespaceAndCapsEntries() {
        assertEquals(
            listOf("new query", "old one"),
            addSearchHistory(listOf("old one", "older"), "  new   query ", maxEntries = 2)
        )
    }

    @Test
    fun blankHistoryQueryDoesNotAddAnEntry() {
        assertEquals(listOf("আগের সার্চ"), addSearchHistory(listOf("আগের সার্চ"), "  "))
    }
}
