package com.trttvoyage.mcqpathshala

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.weight
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.Card
import androidx.compose.material3.CardDefaults
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.NavigationBar
import androidx.compose.material3.NavigationBarItem
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.material3.lightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

private val BrandBlue = Color(0xFF1769D2)
private val BrandGreen = Color(0xFF159B65)
private val PageBackground = Color(0xFFF4F7FB)
private val Ink = Color(0xFF172235)

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)

        setContent {
            val colors = lightColorScheme(
                primary = BrandBlue,
                secondary = BrandGreen,
                background = PageBackground,
                surface = Color.White,
                onPrimary = Color.White,
                onBackground = Ink,
                onSurface = Ink
            )

            MaterialTheme(colorScheme = colors) {
                MCQPathshalaApp()
            }
        }
    }
}

@Composable
private fun MCQPathshalaApp() {
    var selectedTab by rememberSaveable { mutableIntStateOf(0) }

    val tabLabels = listOf("Home", "Question", "Exam", "Book")
    val tabSymbols = listOf("⌂", "▤", "◷", "▣")

    Scaffold(
        containerColor = PageBackground,
        bottomBar = {
            NavigationBar(containerColor = Color.White) {
                tabLabels.forEachIndexed { index, label ->
                    NavigationBarItem(
                        selected = selectedTab == index,
                        onClick = { selectedTab = index },
                        icon = { Text(text = tabSymbols[index], fontSize = 20.sp) },
                        label = { Text(text = label, fontSize = 12.sp) }
                    )
                }
            }
        }
    ) { innerPadding ->
        when (selectedTab) {
            0 -> HomeScreen(
                modifier = Modifier.padding(innerPadding),
                onOpenQuestions = { selectedTab = 1 },
                onOpenExam = { selectedTab = 2 },
                onOpenBooks = { selectedTab = 3 }
            )

            1 -> ComingSoonScreen(
                modifier = Modifier.padding(innerPadding),
                title = "Question Bank",
                description = "BCS, Bank ও Primary প্রশ্নের বিভাগ পরের ধাপে যোগ হবে।"
            )

            2 -> ComingSoonScreen(
                modifier = Modifier.padding(innerPadding),
                title = "MCQ Exam",
                description = "১০টি Demo প্রশ্ন, চারটি Option ও Timer পরের ধাপে তৈরি হবে।"
            )

            else -> ComingSoonScreen(
                modifier = Modifier.padding(innerPadding),
                title = "Book Store",
                description = "ছয়টি Demo বই, ছবি ও দাম পরের ধাপে যোগ হবে।"
            )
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
    var selectedAnswer by remember { mutableStateOf<Int?>(null) }
    val options = listOf("শাপলা", "গোলাপ", "বেলি", "জবা")

    Column(
        modifier = modifier
            .fillMaxSize()
            .verticalScroll(rememberScrollState())
            .padding(horizontal = 18.dp, vertical = 20.dp),
        verticalArrangement = Arrangement.spacedBy(16.dp)
    ) {
        Column(verticalArrangement = Arrangement.spacedBy(5.dp)) {
            Text(
                text = "MCQ PATHSHALA BD",
                color = BrandBlue,
                fontSize = 12.sp,
                fontWeight = FontWeight.Bold,
                letterSpacing = 1.5.sp
            )
            Text(
                text = "স্বাগতম!",
                color = Ink,
                fontSize = 30.sp,
                fontWeight = FontWeight.ExtraBold
            )
            Text(
                text = "প্রতিদিন একটু একটু করে প্রস্তুতিকে এগিয়ে নিন।",
                color = Color(0xFF5E6B7D),
                fontSize = 16.sp
            )
        }

        Card(
            modifier = Modifier.fillMaxWidth(),
            shape = RoundedCornerShape(22.dp),
            colors = CardDefaults.cardColors(containerColor = BrandBlue)
        ) {
            Column(
                modifier = Modifier.padding(20.dp),
                verticalArrangement = Arrangement.spacedBy(10.dp)
            ) {
                Text(
                    text = "আপনার প্রস্তুতি, আপনার গতিতে",
                    color = Color.White,
                    fontSize = 21.sp,
                    fontWeight = FontWeight.Bold
                )
                Text(
                    text = "BCS, Bank ও Primary পরীক্ষার জন্য অনুশীলন করুন।",
                    color = Color.White.copy(alpha = 0.9f),
                    fontSize = 15.sp
                )
                Button(
                    onClick = onOpenQuestions,
                    colors = ButtonDefaults.buttonColors(
                        containerColor = Color.White,
                        contentColor = BrandBlue
                    )
                ) {
                    Text("প্রশ্নব্যাংক দেখুন")
                }
            }
        }

        Card(
            modifier = Modifier.fillMaxWidth(),
            shape = RoundedCornerShape(20.dp),
            colors = CardDefaults.cardColors(containerColor = Color.White)
        ) {
            Column(
                modifier = Modifier.padding(18.dp),
                verticalArrangement = Arrangement.spacedBy(12.dp)
            ) {
                Text(
                    text = "আজকের ফ্রি MCQ",
                    color = BrandGreen,
                    fontSize = 14.sp,
                    fontWeight = FontWeight.Bold
                )
                Text(
                    text = "বাংলাদেশের জাতীয় ফুল কোনটি?",
                    color = Ink,
                    fontSize = 20.sp,
                    fontWeight = FontWeight.Bold
                )

                options.forEachIndexed { index, option ->
                    val isSelected = selectedAnswer == index
                    OutlinedButton(
                        onClick = { selectedAnswer = index },
                        modifier = Modifier.fillMaxWidth(),
                        shape = RoundedCornerShape(12.dp)
                    ) {
                        Row(
                            modifier = Modifier.fillMaxWidth(),
                            verticalAlignment = Alignment.CenterVertically
                        ) {
                            Text(
                                text = "${index + 1}.",
                                fontWeight = FontWeight.Bold
                            )
                            Spacer(modifier = Modifier.weight(1f))
                            Text(
                                text = option,
                                color = if (isSelected) BrandBlue else Ink,
                                fontWeight = if (isSelected) FontWeight.Bold else FontWeight.Normal
                            )
                        }
                    }
                }

                if (selectedAnswer != null) {
                    Text(
                        text = if (selectedAnswer == 0) {
                            "সঠিক উত্তর! বাংলাদেশের জাতীয় ফুল শাপলা।"
                        } else {
                            "আবার চেষ্টা করুন। সঠিক উত্তর: শাপলা।"
                        },
                        color = if (selectedAnswer == 0) BrandGreen else Color(0xFFB54708),
                        fontSize = 14.sp,
                        fontWeight = FontWeight.SemiBold
                    )
                }
            }
        }

        ActionCard(
            title = "Live Exam",
            description = "সময় ধরে MCQ পরীক্ষায় অংশ নিন।",
            buttonText = "পরীক্ষা শুরু করুন",
            buttonColor = BrandGreen,
            onClick = onOpenExam
        )

        ActionCard(
            title = "Book Store",
            description = "প্রস্তুতির জন্য দরকারি বই দেখুন।",
            buttonText = "বই দেখুন",
            buttonColor = BrandBlue,
            onClick = onOpenBooks
        )

        Text(
            text = "এটি Demo App। সব প্রশ্ন ও তথ্য নমুনা; কোনো Backend সংযুক্ত নেই।",
            color = Color(0xFF687588),
            fontSize = 12.sp,
            modifier = Modifier.padding(bottom = 8.dp)
        )
    }
}

@Composable
private fun ActionCard(
    title: String,
    description: String,
    buttonText: String,
    buttonColor: Color,
    onClick: () -> Unit
) {
    Card(
        modifier = Modifier.fillMaxWidth(),
        shape = RoundedCornerShape(18.dp),
        colors = CardDefaults.cardColors(containerColor = Color.White)
    ) {
        Row(
            modifier = Modifier
                .fillMaxWidth()
                .padding(17.dp),
            horizontalArrangement = Arrangement.SpaceBetween,
            verticalAlignment = Alignment.CenterVertically
        ) {
            Column(
                modifier = Modifier.weight(1f),
                verticalArrangement = Arrangement.spacedBy(5.dp)
            ) {
                Text(
                    text = title,
                    color = Ink,
                    fontSize = 20.sp,
                    fontWeight = FontWeight.Bold
                )
                Text(
                    text = description,
                    color = Color(0xFF687588),
                    fontSize = 14.sp
                )
                Button(
                    onClick = onClick,
                    colors = ButtonDefaults.buttonColors(containerColor = buttonColor)
                ) {
                    Text(buttonText)
                }
            }
        }
    }
}

@Composable
private fun ComingSoonScreen(
    modifier: Modifier = Modifier,
    title: String,
    description: String
) {
    Column(
        modifier = modifier
            .fillMaxSize()
            .padding(24.dp),
        verticalArrangement = Arrangement.Center,
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        Text(
            text = title,
            color = BrandBlue,
            fontSize = 26.sp,
            fontWeight = FontWeight.Bold
        )
        Spacer(modifier = Modifier.height(12.dp))
        Text(
            text = description,
            color = Color(0xFF5E6B7D),
            fontSize = 16.sp
        )
    }
}
