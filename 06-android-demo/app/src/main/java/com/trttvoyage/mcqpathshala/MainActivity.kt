package com.trttvoyage.mcqpathshala

import android.content.Intent
import android.content.Context
import android.net.Uri
import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.KeyboardActions
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.Card
import androidx.compose.material3.CardDefaults
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.NavigationBar
import androidx.compose.material3.NavigationBarItem
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.material3.lightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableLongStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.saveable.rememberSaveableStateHolder
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.ImeAction
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import kotlinx.coroutines.CancellationException
import kotlinx.coroutines.delay

private val BrandBlue = Color(0xFF1769D2)
private val BrandGreen = Color(0xFF159B65)
private val PageBackground = Color(0xFFF4F7FB)
private val Ink = Color(0xFF172235)

internal data class DemoQuestion(
    val id: Int,
    val category: String,
    val subject: String,
    val question: String,
    val options: List<String>,
    val answerIndex: Int,
    val explanation: String
)

private val questionCategories = listOf("BCS", "Bank", "Primary")

private data class DemoBook(
    val title: String,
    val category: String,
    val description: String,
    val demoPrice: String
)

private val demoBooks = listOf(
    DemoBook("সহজ বাংলা ব্যাকরণ", "বাংলা", "ব্যাকরণ, বানান ও ভাষার নিয়ম অনুশীলন।", "ডেমো মূল্য: ৳১৮০"),
    DemoBook("গণিত প্রস্তুতি", "গণিত", "মৌলিক গণিত ও দ্রুত সমাধানের অনুশীলন।", "ডেমো মূল্য: ৳২২০"),
    DemoBook("English Grammar Guide", "English", "Grammar rules, vocabulary and practice.", "ডেমো মূল্য: ৳২৫০"),
    DemoBook("বাংলাদেশ বিষয়াবলি", "সাধারণ জ্ঞান", "বাংলাদেশের ইতিহাস, ভূগোল ও সংস্কৃতি।", "ডেমো মূল্য: ৳২০০"),
    DemoBook("সাধারণ বিজ্ঞান", "বিজ্ঞান", "প্রাথমিক বিজ্ঞান ধারণা ও নির্বাচিত MCQ।", "ডেমো মূল্য: ৳১৯০"),
    DemoBook("BCS মডেল টেস্ট", "মডেল টেস্ট", "বিভিন্ন বিষয়ের নমুনা প্রশ্নের সংকলন।", "ডেমো মূল্য: ৳২৮০")
)

internal val demoQuestions = listOf(
    DemoQuestion(1, "BCS", "বাংলাদেশ বিষয়াবলি", "বাংলাদেশের জাতীয় ফুল কোনটি?",
        listOf("গোলাপ", "শাপলা", "বেলি", "জবা"), 1, "শাপলা বাংলাদেশের জাতীয় ফুল।"),
    DemoQuestion(2, "BCS", "বাংলা সাহিত্য", "‘বিষাদ-সিন্ধু’ গ্রন্থের রচয়িতা কে?",
        listOf("মীর মশাররফ হোসেন", "বঙ্কিমচন্দ্র চট্টোপাধ্যায়", "কাজী নজরুল ইসলাম", "শরৎচন্দ্র চট্টোপাধ্যায়"), 0,
        "‘বিষাদ-সিন্ধু’ মীর মশাররফ হোসেনের একটি বিখ্যাত উপন্যাস।"),
    DemoQuestion(3, "BCS", "সাধারণ বিজ্ঞান", "পানির রাসায়নিক সংকেত কী?",
        listOf("CO₂", "O₂", "H₂O", "NaCl"), 2, "পানির একটি অণুতে দুটি হাইড্রোজেন ও একটি অক্সিজেন পরমাণু থাকে।"),
    DemoQuestion(4, "Bank", "গণিত", "২০০-এর ১৫% কত?",
        listOf("১৫", "২০", "২৫", "৩০"), 3, "২০০ × ১৫ ÷ ১০০ = ৩০।"),
    DemoQuestion(5, "Bank", "English", "Choose the correct plural form of “child”.",
        listOf("Childs", "Childes", "Children", "Childrens"), 2, "The irregular plural of “child” is “children”."),
    DemoQuestion(6, "Bank", "কম্পিউটার", "CPU-এর পূর্ণরূপ কী?",
        listOf("Central Processing Unit", "Computer Personal Unit", "Central Program Utility", "Control Processing User"), 0,
        "CPU-এর পূর্ণরূপ Central Processing Unit।"),
    DemoQuestion(7, "Primary", "বাংলা", "বাংলা বর্ণমালায় স্বরবর্ণ কয়টি?",
        listOf("৭টি", "৯টি", "১১টি", "১২টি"), 2, "প্রচলিত বাংলা বর্ণমালায় স্বরবর্ণ ১১টি।"),
    DemoQuestion(8, "Primary", "গণিত", "৫ × ৬ = কত?",
        listOf("২৫", "৩০", "৩৫", "৪০"), 1, "৫-এর ৬ গুণফল ৩০।"),
    DemoQuestion(9, "Primary", "পরিবেশ", "গাছের খাদ্য তৈরির প্রক্রিয়ার নাম কী?",
        listOf("শ্বসন", "বাষ্পীভবন", "সালোকসংশ্লেষণ", "পরাগায়ন"), 2,
        "সূর্যালোকের সাহায্যে উদ্ভিদ খাদ্য তৈরি করে; এ প্রক্রিয়াকে সালোকসংশ্লেষণ বলে।")
)

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContent {
            MaterialTheme(colorScheme = lightColorScheme(
                primary = BrandBlue, secondary = BrandGreen, background = PageBackground,
                surface = Color.White, onPrimary = Color.White, onBackground = Ink, onSurface = Ink
            )) { MCQPathshalaApp() }
        }
    }
}

@Composable
private fun MCQPathshalaApp() {
    var selectedTab by rememberSaveable { mutableIntStateOf(0) }
    val saveableStateHolder = rememberSaveableStateHolder()
    val tabLabels = listOf("Home", "Question", "Exam", "Book")
    val tabSymbols = listOf("⌂", "▤", "◷", "▣")
    Scaffold(
        containerColor = PageBackground,
        bottomBar = {
            NavigationBar(containerColor = Color.White) {
                tabLabels.forEachIndexed { index, label ->
                    NavigationBarItem(selected = selectedTab == index,
                        onClick = { selectedTab = index },
                        icon = { Text(tabSymbols[index], fontSize = 20.sp) },
                        label = { Text(label, fontSize = 12.sp) })
                }
            }
        }
    ) { innerPadding ->
        when (selectedTab) {
            0 -> saveableStateHolder.SaveableStateProvider("home") {
                HomeScreen(Modifier.padding(innerPadding),
                    onOpenQuestions = { selectedTab = 1 },
                    onOpenExam = { selectedTab = 2 },
                    onOpenBooks = { selectedTab = 3 })
            }
            1 -> saveableStateHolder.SaveableStateProvider("question") {
                QuestionBankScreen(Modifier.padding(innerPadding))
            }
            2 -> saveableStateHolder.SaveableStateProvider("exam") {
                MCQExamScreen(Modifier.padding(innerPadding))
            }
            else -> saveableStateHolder.SaveableStateProvider("book") {
                BookStoreScreen(Modifier.padding(innerPadding))
            }
        }
    }
}

@Composable
private fun HomeScreen(
    modifier: Modifier = Modifier,
    onOpenQuestions: () -> Unit,
    onOpenExam: () -> Unit,
    onOpenBooks: () -> Unit
) {
    var selectedAnswer by rememberSaveable { mutableStateOf<Int?>(null) }
    var searchQuery by rememberSaveable { mutableStateOf("") }
    val searchResults = remember(searchQuery) { searchDemoQuestions(searchQuery, demoQuestions) }
    val context = LocalContext.current
    val searchPreferences = remember(context) {
        context.getSharedPreferences("mcq_search_preferences", Context.MODE_PRIVATE)
    }
    var searchHistory by remember {
        mutableStateOf(
            searchPreferences.getString("search_history", null)
                .orEmpty().split("\\n").filter { it.isNotBlank() }.take(8)
        )
    }
    val suggestions = remember(searchQuery) {
        buildSearchSuggestions(searchQuery, demoQuestions)
    }
    fun recordSearch(value: String) {
        val updated = addSearchHistory(searchHistory, value)
        if (updated != searchHistory) {
            searchHistory = updated
            searchPreferences.edit().putString("search_history", updated.joinToString("\\n")).apply()
        }
    }
    var wikipediaLoading by remember { mutableStateOf(false) }
    var wikipediaSummary by remember { mutableStateOf<WikipediaSummary?>(null) }
    var wikipediaFailed by remember { mutableStateOf(false) }

    LaunchedEffect(searchQuery, searchResults.isEmpty()) {
        wikipediaSummary = null
        wikipediaFailed = false
        if (searchQuery.isBlank() || searchResults.isNotEmpty()) {
            wikipediaLoading = false
            return@LaunchedEffect
        }

        delay(450L)
        wikipediaLoading = true
        try {
            wikipediaSummary = fetchWikipediaSummary(searchQuery)
        } catch (cancelled: CancellationException) {
            throw cancelled
        } catch (_: Exception) {
            wikipediaFailed = true
        } finally {
            wikipediaLoading = false
        }
    }

    val options = listOf("শাপলা", "গোলাপ", "বেলি", "জবা")
    Column(modifier.fillMaxSize().verticalScroll(rememberScrollState()).padding(18.dp),
        verticalArrangement = Arrangement.spacedBy(16.dp)) {
        Column(verticalArrangement = Arrangement.spacedBy(5.dp)) {
            Text("MCQ PATHSHALA BD", color = BrandBlue, fontSize = 12.sp,
                fontWeight = FontWeight.Bold, letterSpacing = 1.5.sp)
            Text("স্বাগতম!", color = Ink, fontSize = 30.sp, fontWeight = FontWeight.ExtraBold)
            Text("প্রতিদিন একটু একটু করে প্রস্তুতিকে এগিয়ে নিন।",
                color = Color(0xFF5E6B7D), fontSize = 16.sp)
        }
        Text("কী জানতে চান? খুঁজে দেখুন", color = Ink, fontSize = 19.sp,
            fontWeight = FontWeight.Bold)
        OutlinedTextField(
            value = searchQuery,
            onValueChange = { searchQuery = it },
            modifier = Modifier.fillMaxWidth(),
            placeholder = { Text("যেমন: বাংলাদেশের জাতীয় ফুল") },
            leadingIcon = { Text("⌕", color = BrandBlue, fontSize = 26.sp) },
            singleLine = true,
            shape = RoundedCornerShape(16.dp),
            keyboardOptions = KeyboardOptions(imeAction = ImeAction.Search),
            keyboardActions = KeyboardActions(onSearch = { recordSearch(searchQuery) })
        )
        if (searchQuery.isBlank() && searchHistory.isNotEmpty()) {
            Row(
                modifier = Modifier.fillMaxWidth(),
                horizontalArrangement = Arrangement.SpaceBetween,
                verticalAlignment = Alignment.CenterVertically
            ) {
                Text("সাম্প্রতিক সার্চ", color = Ink, fontSize = 14.sp, fontWeight = FontWeight.Bold)
                Text("ইতিহাস মুছুন", color = BrandBlue, fontSize = 12.sp,
                    modifier = Modifier.clickable {
                        searchHistory = emptyList()
                        searchPreferences.edit().remove("search_history").apply()
                    })
            }
            searchHistory.forEach { item ->
                Text(
                    "↺  $item",
                    color = Color(0xFF5E6B7D),
                    fontSize = 14.sp,
                    modifier = Modifier.fillMaxWidth().clickable {
                        searchQuery = item
                        recordSearch(item)
                    }.padding(vertical = 5.dp)
                )
            }
        }
        if (searchQuery.isNotBlank()) {
            if (suggestions.isNotEmpty()) {
                Text("সার্চ সাজেশন", color = Ink, fontSize = 14.sp, fontWeight = FontWeight.Bold)
                suggestions.forEach { suggestion ->
                    Text(
                        "⌕  $suggestion",
                        color = BrandBlue,
                        fontSize = 14.sp,
                        modifier = Modifier.fillMaxWidth().clickable {
                            searchQuery = suggestion
                            recordSearch(suggestion)
                        }.padding(vertical = 4.dp)
                    )
                }
            }
            Text("প্রশ্নব্যাংকে " + searchResults.size + "টি ফলাফল",
                color = BrandBlue, fontSize = 14.sp, fontWeight = FontWeight.Bold)
            if (searchResults.isEmpty()) {
                when {
                    wikipediaLoading -> Card(
                        Modifier.fillMaxWidth(),
                        colors = CardDefaults.cardColors(containerColor = Color.White)
                    ) {
                        Text("বাংলা উইকিপিডিয়ায় খোঁজা হচ্ছে…",
                            modifier = Modifier.padding(16.dp), color = Color(0xFF5E6B7D), fontSize = 14.sp)
                    }
                    wikipediaSummary != null -> {
                        val summary = wikipediaSummary!!
                        Card(
                            Modifier.fillMaxWidth(),
                            colors = CardDefaults.cardColors(containerColor = Color.White)
                        ) {
                            Column(
                                Modifier.padding(16.dp),
                                verticalArrangement = Arrangement.spacedBy(9.dp)
                            ) {
                                Text("বাংলা উইকিপিডিয়া • ${summary.title}",
                                    color = BrandGreen, fontSize = 12.sp, fontWeight = FontWeight.Bold)
                                Text(summary.extract, color = Ink, fontSize = 14.sp)
                                Text(
                                    "উৎস: বাংলা উইকিপিডিয়া থেকে পড়ুন ↗",
                                    color = BrandBlue,
                                    fontSize = 13.sp,
                                    fontWeight = FontWeight.Bold,
                                    modifier = Modifier.clickable {
                                        context.startActivity(
                                            Intent(Intent.ACTION_VIEW, Uri.parse(summary.sourceUrl))
                                        )
                                    }
                                )
                            }
                        }
                    }
                    wikipediaFailed -> Card(
                        Modifier.fillMaxWidth(),
                        colors = CardDefaults.cardColors(containerColor = Color.White)
                    ) {
                        Text("উইকিপিডিয়ার সঙ্গে সংযোগ করা যায়নি। ইন্টারনেট সংযোগ পরীক্ষা করে আবার চেষ্টা করুন।",
                            modifier = Modifier.padding(16.dp), color = Color(0xFFB54708), fontSize = 14.sp)
                    }
                    else -> Card(
                        Modifier.fillMaxWidth(),
                        colors = CardDefaults.cardColors(containerColor = Color.White)
                    ) {
                        Text("Demo প্রশ্নব্যাংক বা বাংলা উইকিপিডিয়ায় কোনো ফল পাওয়া যায়নি। অন্য শব্দ দিয়ে খুঁজুন।",
                            modifier = Modifier.padding(16.dp), color = Color(0xFF5E6B7D), fontSize = 14.sp)
                    }
                }
            } else {
                searchResults.forEach { question -> SearchResultCard(question) }
            }
        }
        Card(Modifier.fillMaxWidth(), shape = RoundedCornerShape(22.dp),
            colors = CardDefaults.cardColors(containerColor = BrandBlue)) {
            Column(Modifier.padding(20.dp), verticalArrangement = Arrangement.spacedBy(10.dp)) {
                Text("আপনার প্রস্তুতি, আপনার গতিতে", color = Color.White,
                    fontSize = 21.sp, fontWeight = FontWeight.Bold)
                Text("BCS, Bank ও Primary পরীক্ষার জন্য অনুশীলন করুন।",
                    color = Color.White.copy(alpha = 0.9f), fontSize = 15.sp)
                Button(onClick = onOpenQuestions, colors = ButtonDefaults.buttonColors(
                    containerColor = Color.White, contentColor = BrandBlue)) { Text("প্রশ্নব্যাংক দেখুন") }
            }
        }
        Card(Modifier.fillMaxWidth(), shape = RoundedCornerShape(20.dp),
            colors = CardDefaults.cardColors(containerColor = Color.White)) {
            Column(Modifier.padding(18.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
                Text("আজকের ফ্রি MCQ", color = BrandGreen, fontSize = 14.sp, fontWeight = FontWeight.Bold)
                Text("বাংলাদেশের জাতীয় ফুল কোনটি?", color = Ink, fontSize = 20.sp, fontWeight = FontWeight.Bold)
                options.forEachIndexed { index, option ->
                    val isSelected = selectedAnswer == index
                    OutlinedButton(onClick = { selectedAnswer = index },
                        modifier = Modifier.fillMaxWidth(), shape = RoundedCornerShape(12.dp)) {
                        Row(Modifier.fillMaxWidth(), verticalAlignment = Alignment.CenterVertically) {
                            Text("${index + 1}.", fontWeight = FontWeight.Bold)
                            Spacer(Modifier.weight(1f))
                            Text(option, color = if (isSelected) BrandBlue else Ink,
                                fontWeight = if (isSelected) FontWeight.Bold else FontWeight.Normal)
                        }
                    }
                }
                if (selectedAnswer != null) Text(
                    if (selectedAnswer == 0) "সঠিক উত্তর! বাংলাদেশের জাতীয় ফুল শাপলা।"
                    else "আবার চেষ্টা করুন। সঠিক উত্তর: শাপলা।",
                    color = if (selectedAnswer == 0) BrandGreen else Color(0xFFB54708),
                    fontSize = 14.sp, fontWeight = FontWeight.SemiBold)
            }
        }
        ActionCard("Live Exam", "সময় ধরে MCQ পরীক্ষায় অংশ নিন।", "পরীক্ষা শুরু করুন", BrandGreen, onOpenExam)
        ActionCard("Book Store", "প্রস্তুতির জন্য দরকারি বই দেখুন।", "বই দেখুন", BrandBlue, onOpenBooks)
        Text("এটি Demo App। সব প্রশ্ন ও তথ্য নমুনা; কোনো Backend সংযুক্ত নেই।",
            color = Color(0xFF687588), fontSize = 12.sp, modifier = Modifier.padding(bottom = 8.dp))
    }
}

@Composable
private fun SearchResultCard(question: DemoQuestion) {
    Card(
        modifier = Modifier.fillMaxWidth(),
        shape = RoundedCornerShape(17.dp),
        colors = CardDefaults.cardColors(containerColor = Color.White)
    ) {
        Column(Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
            Text(question.category + " • " + question.subject, color = BrandGreen,
                fontSize = 12.sp, fontWeight = FontWeight.Bold)
            Text(question.question, color = Ink, fontSize = 17.sp, fontWeight = FontWeight.Bold)
            Text("সঠিক উত্তর: " + question.options[question.answerIndex],
                color = BrandGreen, fontSize = 14.sp, fontWeight = FontWeight.Bold)
            Text("ব্যাখ্যা: " + question.explanation, color = Color(0xFF5E6B7D), fontSize = 13.sp)
        }
    }
}

@Composable
private fun QuestionBankScreen(modifier: Modifier = Modifier) {
    var selectedCategory by rememberSaveable { mutableStateOf("BCS") }
    val visibleQuestions = remember(selectedCategory) {
        demoQuestions.filter { it.category == selectedCategory }
    }
    Column(modifier.fillMaxSize().verticalScroll(rememberScrollState()).padding(18.dp),
        verticalArrangement = Arrangement.spacedBy(16.dp)) {
        Column(verticalArrangement = Arrangement.spacedBy(5.dp)) {
            Text("QUESTION BANK", color = BrandBlue, fontSize = 12.sp,
                fontWeight = FontWeight.Bold, letterSpacing = 1.5.sp)
            Text("প্রশ্নব্যাংক", color = Ink, fontSize = 28.sp, fontWeight = FontWeight.ExtraBold)
            Text("আপনার পরীক্ষার বিভাগ বেছে নিয়ে অনুশীলন করুন।",
                color = Color(0xFF5E6B7D), fontSize = 15.sp)
        }
        Row(horizontalArrangement = Arrangement.spacedBy(8.dp), modifier = Modifier.fillMaxWidth()) {
            questionCategories.forEach { category ->
                val selected = selectedCategory == category
                if (selected) Button(onClick = { selectedCategory = category },
                    modifier = Modifier.weight(1f), contentPadding = androidx.compose.foundation.layout.PaddingValues(8.dp),
                    shape = RoundedCornerShape(12.dp)) { Text(category, fontSize = 13.sp) }
                else OutlinedButton(onClick = { selectedCategory = category },
                    modifier = Modifier.weight(1f), contentPadding = androidx.compose.foundation.layout.PaddingValues(8.dp),
                    shape = RoundedCornerShape(12.dp)) { Text(category, fontSize = 13.sp) }
            }
        }
        Card(Modifier.fillMaxWidth(), shape = RoundedCornerShape(16.dp),
            colors = CardDefaults.cardColors(containerColor = Color(0xFFEAF2FF))) {
            Row(Modifier.fillMaxWidth().padding(16.dp), horizontalArrangement = Arrangement.SpaceBetween,
                verticalAlignment = Alignment.CenterVertically) {
                Column(verticalArrangement = Arrangement.spacedBy(3.dp)) {
                    Text("$selectedCategory প্রস্তুতি", color = BrandBlue, fontSize = 17.sp, fontWeight = FontWeight.Bold)
                    Text("Demo অনুশীলনী প্রশ্ন", color = Color(0xFF5E6B7D), fontSize = 13.sp)
                }
                Text("${visibleQuestions.size}টি", color = BrandGreen, fontSize = 18.sp, fontWeight = FontWeight.Bold)
            }
        }
        visibleQuestions.forEachIndexed { index, question -> QuestionCard(index + 1, question) }
        Text("এই প্রশ্নগুলো অনুশীলনের জন্য Demo content; পরীক্ষার অফিসিয়াল প্রশ্ন নয়।",
            color = Color(0xFF687588), fontSize = 12.sp, modifier = Modifier.padding(bottom = 12.dp))
    }
}

@Composable
private fun QuestionCard(number: Int, question: DemoQuestion) {
    var answerVisible by rememberSaveable(question.id) { mutableStateOf(false) }
    Card(Modifier.fillMaxWidth(), shape = RoundedCornerShape(18.dp),
        colors = CardDefaults.cardColors(containerColor = Color.White)) {
        Column(Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(10.dp)) {
            Row(horizontalArrangement = Arrangement.SpaceBetween, modifier = Modifier.fillMaxWidth()) {
                Text("প্রশ্ন $number", color = BrandBlue, fontWeight = FontWeight.Bold, fontSize = 13.sp)
                Text(question.subject, color = BrandGreen, fontWeight = FontWeight.SemiBold, fontSize = 12.sp)
            }
            Text(question.question, color = Ink, fontSize = 17.sp, fontWeight = FontWeight.Bold)
            question.options.forEachIndexed { index, option ->
                Row(verticalAlignment = Alignment.CenterVertically, modifier = Modifier.fillMaxWidth()) {
                    Text("${'ক' + index}.", color = BrandBlue, fontWeight = FontWeight.Bold)
                    Text(option, color = Ink, modifier = Modifier.padding(start = 9.dp), fontSize = 14.sp)
                }
            }
            OutlinedButton(onClick = { answerVisible = !answerVisible },
                modifier = Modifier.fillMaxWidth(), shape = RoundedCornerShape(11.dp)) {
                Text(if (answerVisible) "উত্তর লুকান" else "উত্তর ও ব্যাখ্যা দেখুন")
            }
            if (answerVisible) Column(Modifier.fillMaxWidth().padding(10.dp),
                verticalArrangement = Arrangement.spacedBy(5.dp)) {
                Text("সঠিক উত্তর: ${question.options[question.answerIndex]}",
                    color = BrandGreen, fontWeight = FontWeight.Bold, fontSize = 14.sp)
                Text(question.explanation, color = Color(0xFF5E6B7D), fontSize = 13.sp)
            }
        }
    }
}


private val examQuestions = demoQuestions + DemoQuestion(
    10, "BCS", "ভূগোল", "পৃথিবীর বৃহত্তম মহাসাগর কোনটি?",
    listOf("আটলান্টিক", "ভারত", "প্রশান্ত", "আর্কটিক"), 2,
    "প্রশান্ত মহাসাগর পৃথিবীর বৃহত্তম মহাসাগর।"
)

@Composable
private fun MCQExamScreen(modifier: Modifier = Modifier) {
    var questionIndex by rememberSaveable { mutableIntStateOf(0) }
    var selectedOption by rememberSaveable { mutableIntStateOf(-1) }
    var remainingSeconds by rememberSaveable { mutableIntStateOf(600) }
    var isFinished by rememberSaveable { mutableStateOf(false) }
    var answers by rememberSaveable { mutableStateOf(List<Int?>(10) { null }) }
    // Persist an absolute deadline so the exam clock keeps its true elapsed time
    // while this tab is off-screen and after Activity recreation.
    var deadlineMillis by rememberSaveable {
        mutableLongStateOf(System.currentTimeMillis() + 600_000L)
    }

    LaunchedEffect(isFinished, deadlineMillis) {
        while (!isFinished) {
            val secondsLeft = ((deadlineMillis - System.currentTimeMillis() + 999L) / 1_000L)
                .coerceAtLeast(0L)
                .toInt()
            remainingSeconds = secondsLeft
            if (secondsLeft == 0) {
                isFinished = true
                break
            }
            delay(250L)
        }
    }

    val scoreSummary = calculateExamScore(answers, examQuestions.map { it.answerIndex })
    val score = scoreSummary.correctCount
    val answeredCount = scoreSummary.answeredCount
    val incorrectCount = scoreSummary.incorrectCount
    val unansweredCount = scoreSummary.unansweredCount
    val percentage = scoreSummary.percentage
    val elapsedSeconds = 600 - remainingSeconds
    val minutes = remainingSeconds / 60
    val seconds = remainingSeconds % 60

    if (isFinished) {
        ExamResultScreen(
            modifier = modifier,
            answers = answers,
            score = score,
            answeredCount = answeredCount,
            incorrectCount = incorrectCount,
            unansweredCount = unansweredCount,
            percentage = percentage,
            elapsedSeconds = elapsedSeconds,
            onRestart = {
                questionIndex = 0
                selectedOption = -1
                remainingSeconds = 600
                deadlineMillis = System.currentTimeMillis() + 600_000L
                answers = List(10) { null }
                isFinished = false
            }
        )
    } else {
        val question = examQuestions[questionIndex]
        Column(
            modifier = modifier.fillMaxSize().verticalScroll(rememberScrollState()).padding(18.dp),
            verticalArrangement = Arrangement.spacedBy(16.dp)
        ) {
            Column(verticalArrangement = Arrangement.spacedBy(5.dp)) {
                Text("MCQ EXAM", color = BrandBlue, fontSize = 12.sp,
                    fontWeight = FontWeight.Bold, letterSpacing = 1.5.sp)
                Text("মডেল পরীক্ষা", color = Ink, fontSize = 27.sp, fontWeight = FontWeight.ExtraBold)
                Text("১০টি প্রশ্ন • প্রতিটি প্রশ্নে একটি সঠিক উত্তর",
                    color = Color(0xFF5E6B7D), fontSize = 14.sp)
            }
            Card(
                modifier = Modifier.fillMaxWidth(),
                shape = RoundedCornerShape(15.dp),
                colors = CardDefaults.cardColors(containerColor = Color(0xFFEAF2FF))
            ) {
                Row(
                    modifier = Modifier.fillMaxWidth().padding(16.dp),
                    horizontalArrangement = Arrangement.SpaceBetween,
                    verticalAlignment = Alignment.CenterVertically
                ) {
                    Text("প্রশ্ন ${questionIndex + 1} / 10",
                        color = BrandBlue, fontWeight = FontWeight.Bold)
                    Text(
                        "সময় %02d:%02d".format(minutes, seconds),
                        color = if (remainingSeconds < 60) Color(0xFFB54708) else BrandGreen,
                        fontWeight = FontWeight.Bold
                    )
                }
            }
            Card(
                modifier = Modifier.fillMaxWidth(),
                shape = RoundedCornerShape(18.dp),
                colors = CardDefaults.cardColors(containerColor = Color.White)
            ) {
                Column(Modifier.padding(18.dp), verticalArrangement = Arrangement.spacedBy(13.dp)) {
                    Text(question.subject, color = BrandGreen, fontSize = 13.sp, fontWeight = FontWeight.Bold)
                    Text(question.question, color = Ink, fontSize = 19.sp, fontWeight = FontWeight.Bold)
                    question.options.forEachIndexed { index, option ->
                        val isSelected = selectedOption == index
                        OutlinedButton(
                            onClick = {
                                selectedOption = index
                                answers = answers.toMutableList().also { it[questionIndex] = index }
                            },
                            modifier = Modifier.fillMaxWidth(),
                            shape = RoundedCornerShape(12.dp),
                            colors = ButtonDefaults.outlinedButtonColors(
                                containerColor = if (isSelected) Color(0xFFEAF2FF) else Color.White,
                                contentColor = if (isSelected) BrandBlue else Ink
                            )
                        ) {
                            Row(Modifier.fillMaxWidth(), verticalAlignment = Alignment.CenterVertically) {
                                Text("${'ক' + index}.", fontWeight = FontWeight.Bold)
                                Spacer(Modifier.weight(1f))
                                Text(option, fontWeight = if (isSelected) FontWeight.Bold else FontWeight.Normal)
                            }
                        }
                    }
                }
            }
            Row(
                modifier = Modifier.fillMaxWidth(),
                horizontalArrangement = Arrangement.SpaceBetween,
                verticalAlignment = Alignment.CenterVertically
            ) {
                Text("${answers.count { it != null }}টি উত্তর দেওয়া হয়েছে",
                    color = Color(0xFF5E6B7D), fontSize = 12.sp)
                Button(
                    onClick = {
                        if (questionIndex == 9) {
                            isFinished = true
                        } else {
                            questionIndex += 1
                            selectedOption = answers[questionIndex] ?: -1
                        }
                    },
                    enabled = selectedOption >= 0,
                    colors = ButtonDefaults.buttonColors(containerColor = BrandBlue)
                ) {
                    Text(if (questionIndex == 9) "ফলাফল দেখুন" else "Next")
                }
            }
        }
    }
}

@Composable
private fun ExamResultScreen(
    modifier: Modifier = Modifier,
    answers: List<Int?>,
    score: Int,
    answeredCount: Int,
    incorrectCount: Int,
    unansweredCount: Int,
    percentage: Int,
    elapsedSeconds: Int,
    onRestart: () -> Unit
) {
    val usedMinutes = elapsedSeconds / 60
    val usedSeconds = elapsedSeconds % 60

    Column(
        modifier.fillMaxSize().verticalScroll(rememberScrollState()).padding(18.dp),
        verticalArrangement = Arrangement.spacedBy(14.dp)
    ) {
        Column(verticalArrangement = Arrangement.spacedBy(5.dp)) {
            Text("EXAM RESULT", color = BrandBlue, fontSize = 12.sp,
                fontWeight = FontWeight.Bold, letterSpacing = 1.5.sp)
            Text("পরীক্ষার ফলাফল", color = Ink, fontSize = 28.sp,
                fontWeight = FontWeight.ExtraBold)
            Text("আপনার অনুশীলনের সারসংক্ষেপ ও প্রতিটি উত্তরের ব্যাখ্যা দেখুন।",
                color = Color(0xFF5E6B7D), fontSize = 14.sp)
        }
        Card(
            modifier = Modifier.fillMaxWidth(),
            shape = RoundedCornerShape(20.dp),
            colors = CardDefaults.cardColors(containerColor = BrandBlue)
        ) {
            Column(
                modifier = Modifier.fillMaxWidth().padding(20.dp),
                horizontalAlignment = Alignment.CenterHorizontally,
                verticalArrangement = Arrangement.spacedBy(6.dp)
            ) {
                Text("আপনার স্কোর", color = Color.White.copy(alpha = 0.9f), fontSize = 15.sp)
                Text("$score / ${examQuestions.size}", color = Color.White,
                    fontSize = 42.sp, fontWeight = FontWeight.ExtraBold)
                Text("$percentage% সঠিক", color = Color.White,
                    fontSize = 18.sp, fontWeight = FontWeight.Bold)
                Text("সময় লেগেছে %02d:%02d".format(usedMinutes, usedSeconds),
                    color = Color.White.copy(alpha = 0.9f), fontSize = 13.sp)
            }
        }
        Row(horizontalArrangement = Arrangement.spacedBy(8.dp), modifier = Modifier.fillMaxWidth()) {
            ResultStatCard("সঠিক", score, BrandGreen, Modifier.weight(1f))
            ResultStatCard("ভুল", incorrectCount, Color(0xFFB54708), Modifier.weight(1f))
            ResultStatCard("বাকি", unansweredCount, Color(0xFF687588), Modifier.weight(1f))
        }
        Text("প্রশ্নভিত্তিক পর্যালোচনা", color = Ink, fontSize = 19.sp,
            fontWeight = FontWeight.Bold)
        examQuestions.forEachIndexed { index, question ->
            val selectedIndex = answers[index]
            val isCorrect = selectedIndex == question.answerIndex
            val status = when {
                selectedIndex == null -> "উত্তর দেওয়া হয়নি"
                isCorrect -> "সঠিক উত্তর"
                else -> "ভুল উত্তর"
            }
            val statusColor = when {
                selectedIndex == null -> Color(0xFF687588)
                isCorrect -> BrandGreen
                else -> Color(0xFFB54708)
            }
            Card(
                modifier = Modifier.fillMaxWidth(),
                shape = RoundedCornerShape(16.dp),
                colors = CardDefaults.cardColors(containerColor = Color.White)
            ) {
                Column(Modifier.padding(15.dp), verticalArrangement = Arrangement.spacedBy(7.dp)) {
                    Row(
                        modifier = Modifier.fillMaxWidth(),
                        horizontalArrangement = Arrangement.SpaceBetween
                    ) {
                        Text("প্রশ্ন ${index + 1}", color = BrandBlue,
                            fontSize = 12.sp, fontWeight = FontWeight.Bold)
                        Text(status, color = statusColor, fontSize = 12.sp,
                            fontWeight = FontWeight.Bold)
                    }
                    Text(question.question, color = Ink, fontSize = 15.sp,
                        fontWeight = FontWeight.Bold)
                    Text(
                        "আপনার উত্তর: ${selectedIndex?.let { question.options[it] } ?: "উত্তর নেই"}",
                        color = if (isCorrect) BrandGreen else Color(0xFFB54708),
                        fontSize = 13.sp
                    )
                    Text("সঠিক উত্তর: ${question.options[question.answerIndex]}",
                        color = BrandGreen, fontSize = 13.sp, fontWeight = FontWeight.SemiBold)
                    Text(question.explanation, color = Color(0xFF5E6B7D), fontSize = 13.sp)
                }
            }
        }
        Button(onClick = onRestart, modifier = Modifier.fillMaxWidth()) {
            Text("আবার পরীক্ষা দিন")
        }
        Text(
            "এটি Demo ফলাফল; কোনো সার্ভারে সংরক্ষণ করা হয়নি।",
            color = Color(0xFF687588), fontSize = 12.sp
        )
    }
}

@Composable
private fun ResultStatCard(
    label: String,
    value: Int,
    valueColor: Color,
    modifier: Modifier = Modifier
) {
    Card(
        modifier = modifier,
        shape = RoundedCornerShape(14.dp),
        colors = CardDefaults.cardColors(containerColor = Color.White)
    ) {
        Column(
            modifier = Modifier.fillMaxWidth().padding(vertical = 13.dp, horizontal = 5.dp),
            horizontalAlignment = Alignment.CenterHorizontally,
            verticalArrangement = Arrangement.spacedBy(4.dp)
        ) {
            Text(value.toString(), color = valueColor, fontSize = 22.sp,
                fontWeight = FontWeight.ExtraBold)
            Text(label, color = Color(0xFF5E6B7D), fontSize = 12.sp)
        }
    }
}

@Composable
private fun BookStoreScreen(modifier: Modifier = Modifier) {
    var purchaseNotice by rememberSaveable { mutableStateOf<String?>(null) }

    Column(
        modifier.fillMaxSize().verticalScroll(rememberScrollState()).padding(18.dp),
        verticalArrangement = Arrangement.spacedBy(14.dp)
    ) {
        Column(verticalArrangement = Arrangement.spacedBy(5.dp)) {
            Text("BOOK STORE", color = BrandBlue, fontSize = 12.sp,
                fontWeight = FontWeight.Bold, letterSpacing = 1.5.sp)
            Text("বইয়ের দোকান", color = Ink, fontSize = 28.sp, fontWeight = FontWeight.ExtraBold)
            Text("প্রস্তুতির জন্য নির্বাচিত নমুনা বই দেখুন।",
                color = Color(0xFF5E6B7D), fontSize = 15.sp)
        }
        Card(
            modifier = Modifier.fillMaxWidth(),
            shape = RoundedCornerShape(15.dp),
            colors = CardDefaults.cardColors(containerColor = Color(0xFFEAF2FF))
        ) {
            Text(
                "এটি শুধু UI Demo। বই কেনা, অর্ডার বা পেমেন্ট চালু নেই; মূল্যগুলো নমুনা।",
                modifier = Modifier.padding(15.dp),
                color = BrandBlue,
                fontSize = 13.sp,
                fontWeight = FontWeight.SemiBold
            )
        }
        demoBooks.forEach { book ->
            Card(
                modifier = Modifier.fillMaxWidth(),
                shape = RoundedCornerShape(17.dp),
                colors = CardDefaults.cardColors(containerColor = Color.White)
            ) {
                Row(
                    modifier = Modifier.fillMaxWidth().padding(15.dp),
                    horizontalArrangement = Arrangement.spacedBy(13.dp),
                    verticalAlignment = Alignment.CenterVertically
                ) {
                    Card(
                        shape = RoundedCornerShape(12.dp),
                        colors = CardDefaults.cardColors(containerColor = Color(0xFFEAF2FF))
                    ) {
                        Text(
                            "বই",
                            modifier = Modifier.padding(horizontal = 17.dp, vertical = 23.dp),
                            color = BrandBlue,
                            fontSize = 20.sp,
                            fontWeight = FontWeight.ExtraBold
                        )
                    }
                    Column(
                        modifier = Modifier.weight(1f),
                        verticalArrangement = Arrangement.spacedBy(5.dp)
                    ) {
                        Text(book.category, color = BrandGreen, fontSize = 12.sp,
                            fontWeight = FontWeight.Bold)
                        Text(book.title, color = Ink, fontSize = 17.sp,
                            fontWeight = FontWeight.Bold)
                        Text(book.description, color = Color(0xFF5E6B7D), fontSize = 13.sp)
                        Text(book.demoPrice, color = BrandBlue, fontSize = 13.sp,
                            fontWeight = FontWeight.Bold)
                        Button(
                            onClick = {
                                purchaseNotice = "${book.title}: এটি Demo App। এখনো অর্ডার বা পেমেন্ট চালু নেই।"
                            },
                            colors = ButtonDefaults.buttonColors(containerColor = BrandGreen)
                        ) {
                            Text("কিনুন")
                        }
                    }
                }
            }
        }
        purchaseNotice?.let { notice ->
            Card(
                modifier = Modifier.fillMaxWidth(),
                colors = CardDefaults.cardColors(containerColor = Color(0xFFE8F6EF))
            ) {
                Text(
                    notice,
                    modifier = Modifier.padding(14.dp),
                    color = BrandGreen,
                    fontSize = 13.sp,
                    fontWeight = FontWeight.SemiBold
                )
            }
        }
        Text(
            "সব বইয়ের নাম, বিবরণ ও মূল্য পরীক্ষামূলক ডেটা; এগুলো বাস্তব পণ্যের অফার নয়।",
            color = Color(0xFF687588), fontSize = 12.sp,
            modifier = Modifier.padding(bottom = 12.dp)
        )
    }
}

@Composable
private fun ActionCard(title: String, description: String, buttonText: String,
    buttonColor: Color, onClick: () -> Unit) {
    Card(Modifier.fillMaxWidth(), shape = RoundedCornerShape(18.dp),
        colors = CardDefaults.cardColors(containerColor = Color.White)) {
        Row(Modifier.fillMaxWidth().padding(17.dp), horizontalArrangement = Arrangement.SpaceBetween,
            verticalAlignment = Alignment.CenterVertically) {
            Column(Modifier.weight(1f), verticalArrangement = Arrangement.spacedBy(5.dp)) {
                Text(title, color = Ink, fontSize = 20.sp, fontWeight = FontWeight.Bold)
                Text(description, color = Color(0xFF687588), fontSize = 14.sp)
                Button(onClick = onClick, colors = ButtonDefaults.buttonColors(containerColor = buttonColor)) {
                    Text(buttonText)
                }
            }
        }
    }
}

@Composable
private fun ComingSoonScreen(modifier: Modifier = Modifier, title: String, description: String) {
    Column(modifier.fillMaxSize().padding(24.dp), verticalArrangement = Arrangement.Center,
        horizontalAlignment = Alignment.CenterHorizontally) {
        Text(title, color = BrandBlue, fontSize = 26.sp, fontWeight = FontWeight.Bold)
        Spacer(Modifier.height(12.dp))
        Text(description, color = Color(0xFF5E6B7D), fontSize = 16.sp)
    }
}
