package com.trttvoyage.mcqpathshala

internal data class ExamScoreSummary(
    val correctCount: Int,
    val answeredCount: Int,
    val incorrectCount: Int,
    val unansweredCount: Int,
    val percentage: Int
)

internal fun calculateExamScore(
    answers: List<Int?>,
    correctAnswerIndexes: List<Int>
): ExamScoreSummary {
    require(answers.size == correctAnswerIndexes.size) {
        "Answers and correct answer indexes must have the same size."
    }

    val answeredCount = answers.count { it != null }
    val correctCount = answers.indices.count { answers[it] == correctAnswerIndexes[it] }
    val incorrectCount = answeredCount - correctCount
    val unansweredCount = answers.size - answeredCount
    val percentage = if (answers.isEmpty()) 0 else correctCount * 100 / answers.size

    return ExamScoreSummary(
        correctCount = correctCount,
        answeredCount = answeredCount,
        incorrectCount = incorrectCount,
        unansweredCount = unansweredCount,
        percentage = percentage
    )
}
