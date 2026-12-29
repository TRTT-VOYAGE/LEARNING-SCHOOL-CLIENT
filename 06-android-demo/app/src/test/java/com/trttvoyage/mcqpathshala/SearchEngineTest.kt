package com.trttvoyage.mcqpathshala

import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test

class SearchEngineTest {
    @Test
    fun findsBengaliQuestionByQuestionText() {
        val results = searchDemoQuestions("জাতীয় ফুল", demoQuestions)
        assertTrue(results.isNotEmpty())
        assertEquals(1, results.first().id)
    }

    @Test
    fun findsQuestionByCorrectOption() {
        val results = searchDemoQuestions("শাপলা", demoQuestions)
        assertTrue(results.any { it.id == 1 })
    }

    @Test
    fun findsQuestionByExplanationText() {
        val results = searchDemoQuestions("হাইড্রোজেন অক্সিজেন", demoQuestions)
        assertTrue(results.any { it.id == 3 })
    }

    @Test
    fun findsEnglishTermsWithoutCaseSensitivity() {
        val results = searchDemoQuestions("central processing unit", demoQuestions)
        assertTrue(results.any { it.id == 6 })
    }

    @Test
    fun blankQueryReturnsNoResults() {
        assertTrue(searchDemoQuestions("   ", demoQuestions).isEmpty())
    }

    @Test
    fun unknownQueryReturnsNoResults() {
        assertTrue(searchDemoQuestions("মঙ্গল গ্রহের উপগ্রহ", demoQuestions).isEmpty())
    }
}
