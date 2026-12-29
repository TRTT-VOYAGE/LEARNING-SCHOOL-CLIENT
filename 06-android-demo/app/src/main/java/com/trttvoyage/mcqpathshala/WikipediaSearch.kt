package com.trttvoyage.mcqpathshala

import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import org.json.JSONObject
import java.io.IOException
import java.net.HttpURLConnection
import java.net.URL
import java.net.URLEncoder

internal data class WikipediaSummary(
    val title: String,
    val extract: String,
    val sourceUrl: String
)

internal fun buildWikipediaSearchUrl(query: String): String {
    val encodedQuery = URLEncoder.encode(query.trim(), "UTF-8")
    return "https://bn.wikipedia.org/w/api.php?action=query&generator=search" +
        "&gsrsearch=$encodedQuery&gsrlimit=1&prop=extracts%7Cinfo" +
        "&exintro=1&explaintext=1&inprop=url&format=json&utf8=1"
}

/** Runs only after local question-bank search returns no matches. */
internal suspend fun fetchWikipediaSummary(query: String): WikipediaSummary? =
    withContext(Dispatchers.IO) {
        if (query.isBlank()) return@withContext null

        val connection = URL(buildWikipediaSearchUrl(query)).openConnection() as HttpURLConnection
        try {
            connection.requestMethod = "GET"
            connection.connectTimeout = 8_000
            connection.readTimeout = 8_000
            connection.setRequestProperty("Accept", "application/json")
            connection.setRequestProperty(
                "User-Agent",
                "MCQPathshalaBD/0.1 (educational demo; contact: project repository)"
            )

            val status = connection.responseCode
            if (status !in 200..299) {
                throw IOException("Bengali Wikipedia returned HTTP $status")
            }

            val response = connection.inputStream.bufferedReader(Charsets.UTF_8).use { it.readText() }
            val pages = JSONObject(response)
                .optJSONObject("query")
                ?.optJSONObject("pages")
                ?: return@withContext null

            val pageKeys = pages.keys()
            if (!pageKeys.hasNext()) return@withContext null

            val page = pages.optJSONObject(pageKeys.next()) ?: return@withContext null
            val title = page.optString("title").trim()
            val extract = page.optString("extract").trim()
            val sourceUrl = page.optString("fullurl").trim()
            if (title.isBlank() || extract.isBlank()) return@withContext null

            val safeSourceUrl = sourceUrl.takeIf {
                it.startsWith("https://bn.wikipedia.org/wiki/")
            } ?: "https://bn.wikipedia.org/wiki/" +
                URLEncoder.encode(title, "UTF-8").replace("+", "_")

            WikipediaSummary(title, extract, safeSourceUrl)
        } finally {
            connection.disconnect()
        }
    }
