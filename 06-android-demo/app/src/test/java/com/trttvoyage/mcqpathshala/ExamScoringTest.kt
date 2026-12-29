package com.trttvoyage.mcqpathshala

import org.junit.Assert.assertEquals
import org.junit.Assert.assertThrows
import org.junit.Test

class ExamScoringTest {
    @Test
    fun allCorrectAnswersProduceFullScore() {
        val result = calculateExamScore(
            answers = listOf(0, 1, 2, 3),
            correctAnswerIndexes = listOf(0, 1, 2, 3)
        )

        assertEquals(4, result.correctCount)
        assertEquals(4, result.answeredCount)
        assertEquals(0, result.incorrectCount)
        assertEquals(0, result.unansweredCount)
        assertEquals(100, result.percentage)
    }

    @Test
    fun mixedAnswersCountCorrectIncorrectAndUnanswered() {
        val result = calculateExamScore(
            answers = listOf(0, 2, null, 3),
            correctAnswerIndexes = listOf(0, 1, 2, 3)
        )

        assertEquals(2, result.correctCount)
        assertEquals(3, result.answeredCount)
        assertEquals(1, result.incorrectCount)
        assertEquals(1, result.unansweredCount)
        assertEquals(50, result.percentage)
    }

    @Test
    fun emptyExamHasZeroPercentage() {
        val result = calculateExamScore(emptyList(), emptyList())

        assertEquals(0, result.correctCount)
        assertEquals(0, result.answeredCount)
        assertEquals(0, result.incorrectCount)
        assertEquals(0, result.unansweredCount)
        assertEquals(0, result.percentage)
    }

    @Test
    fun mismatchedInputSizesAreRejected() {
        assertThrows(IllegalArgumentException::class.java) {
            calculateExamScore(answers = listOf(0), correctAnswerIndexes = emptyList())
        }
    }
}
