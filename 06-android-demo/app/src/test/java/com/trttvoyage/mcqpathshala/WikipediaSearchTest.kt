package com.trttvoyage.mcqpathshala

import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test
import java.net.URLDecoder

class WikipediaSearchTest {
    @Test
    fun buildsOfficialBengaliWikipediaApiUrl() {
        val url = buildWikipediaSearchUrl("বাংলাদেশের ইতিহাস")
        assertTrue(url.startsWith("https://bn.wikipedia.org/w/api.php?"))
        assertTrue(url.contains("action=query"))
        assertTrue(url.contains("generator=search"))
        assertTrue(url.contains("prop=extracts%7Cinfo"))
    }

    @Test
    fun urlEncodesBengaliSearchQuery() {
        val url = buildWikipediaSearchUrl("বাংলাদেশের ইতিহাস")
        val encodedQuery = url.substringAfter("gsrsearch=").substringBefore("&")
        assertEquals("বাংলাদেশের ইতিহাস", URLDecoder.decode(encodedQuery, "UTF-8"))
    }

    @Test
    fun trimsWhitespaceBeforeEncodingQuery() {
        val url = buildWikipediaSearchUrl("  বাংলা ভাষা  ")
        val encodedQuery = url.substringAfter("gsrsearch=").substringBefore("&")
        assertEquals("বাংলা ভাষা", URLDecoder.decode(encodedQuery, "UTF-8"))
    }
}
